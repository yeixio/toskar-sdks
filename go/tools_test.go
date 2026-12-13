package toskar_test

import (
	"context"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"reflect"
	"sync"
	"testing"

	toskar "github.com/yeixio/toskar-sdks/go"
	"github.com/yeixio/toskar-sdks/go/api"
)

// The model calls your tools during the answer: each runs, and what it
// returned or its error goes back to the turn (#1593).
func TestToolsRunWhenTheModelCallsThem(t *testing.T) {
	var mu sync.Mutex
	var sent map[string]any
	var results []map[string]any
	c := core(t, func(w http.ResponseWriter, r *http.Request) {
		var body map[string]any
		_ = json.NewDecoder(r.Body).Decode(&body)
		mu.Lock()
		defer mu.Unlock()
		if r.URL.Path == "/api/v1/chat/tool-results" {
			results = append(results, body)
			w.Header().Set("Content-Type", "application/json")
			_, _ = io.WriteString(w, `{"received":true}`)
			return
		}
		sent = body
		sse(w, "event: tool_call\ndata: {\"call_id\":\"call_1\",\"name\":\"get_order\",\"arguments\":{\"number\":42}}\n\n",
			"event: tool_call\ndata: {\"call_id\":\"call_2\",\"name\":\"broken\",\"arguments\":{}}\n\n",
			"event: tool_call\ndata: {\"call_id\":\"call_3\",\"name\":\"nope\",\"arguments\":{}}\n\n",
			"event: token\ndata: {\"content\":\"Tea.\"}\n\n", "event: done\ndata: {}\n\n")
	})
	getOrder := toskar.Tool{Name: "get_order", Description: "An order's items.", ReadOnly: true,
		Parameters: map[string]any{"type": "object", "properties": map[string]any{"number": map[string]any{"type": "integer"}}},
		Run: func(_ context.Context, args map[string]any) (any, error) {
			return map[string]any{"number": args["number"], "items": []string{"tea"}}, nil
		}}
	broken := toskar.Tool{Name: "broken", Description: "Fails.", Run: func(context.Context, map[string]any) (any, error) {
		return nil, errors.New("no such order")
	}}
	var events []toskar.ChatStreamEvent
	for e, err := range c.ChatStream(context.Background(), api.ChatJSONRequestBody{Message: "What's in order 42?"}, getOrder, broken) {
		if err != nil {
			t.Fatal(err)
		}
		events = append(events, e)
	}
	defs, _ := sent["client_tools"].([]any)
	if len(defs) != 2 || defs[0].(map[string]any)["read_only"] != true || sent["stream"] != true {
		t.Errorf("sent %v", sent)
	}
	want := []map[string]any{
		{"call_id": "call_1", "result": map[string]any{"number": float64(42), "items": []any{"tea"}}},
		{"call_id": "call_2", "error": "no such order"},
		{"call_id": "call_3", "error": "This app has no tool nope"},
	}
	if !reflect.DeepEqual(results, want) {
		t.Errorf("results %v", results)
	}
	if len(events) != 5 || events[0].Type != "tool_call" || events[0].ToolName != "get_order" || events[1].Error != "no such order" || events[4].Type != "done" {
		t.Errorf("events %+v", events)
	}
	answer, err := c.Chat(context.Background(), api.ChatJSONRequestBody{Message: "x"}, getOrder)
	if err != nil || answer.Content != "Tea." {
		t.Errorf("chat: %+v %v", answer, err)
	}
}
