package toskar

import (
	"context"
	"encoding/json"
	"fmt"

	"github.com/yeixio/toskar-sdks/go/api"
)

// Tool is a function of your app the model can call during a chat (#1593):
// pass it to Chat or ChatStream. Description is what the model reads to
// decide when to use it, and Parameters is the JSON Schema of its
// arguments. What Run returns (anything that marshals to JSON, or text)
// goes back to the model; an error tells the model it failed.
//
//	getOrder := toskar.Tool{
//		Name:        "get_order",
//		Description: "An order's items and status, by its number.",
//		Parameters: map[string]any{"type": "object",
//			"properties": map[string]any{"number": map[string]any{"type": "integer"}},
//			"required":   []string{"number"}},
//		ReadOnly: true,
//		Run: func(ctx context.Context, args map[string]any) (any, error) {
//			return orders.Get(int(args["number"].(float64)))
//		},
//	}
//	answer, err := c.Chat(ctx, toskar.ChatJSONRequestBody{Message: "What's in order 42?"}, getOrder)
type Tool struct {
	Name        string
	Description string
	Parameters  map[string]any
	// ReadOnly says it only reads; otherwise its call counts as a change.
	ReadOnly bool
	Run      func(ctx context.Context, args map[string]any) (any, error)
}

func (t Tool) definition() api.ClientTool {
	out := api.ClientTool{Name: t.Name, Description: t.Description}
	if t.Parameters != nil {
		p := t.Parameters
		out.Parameters = &p
	}
	if t.ReadOnly {
		out.ReadOnly = ptr(true)
	}
	return out
}

// withTools is req with tools as its client_tools.
func withTools(req api.ChatJSONRequestBody, tools []Tool) api.ChatJSONRequestBody {
	if len(tools) == 0 {
		return req
	}
	defs := make([]api.ClientTool, len(tools))
	for i, t := range tools {
		defs[i] = t.definition()
	}
	req.ClientTools = &defs
	return req
}

// clientToolResult answers a tool_call.
type clientToolResult struct {
	CallID string `json:"call_id"`
	Result any    `json:"result,omitempty"`
	Error  string `json:"error,omitempty"`
}

// runTool runs the call's tool and sends its result back to the turn.
func (c *Client) runTool(ctx context.Context, data string, tools []Tool) (ChatStreamEvent, error) {
	var call api.ClientToolCall
	if err := json.Unmarshal([]byte(data), &call); err != nil {
		return ChatStreamEvent{}, err
	}
	res := clientToolResult{CallID: call.CallId}
	found := false
	for _, t := range tools {
		if t.Name == call.Name && t.Run != nil {
			found = true
			v, err := t.Run(ctx, call.Arguments)
			if err != nil {
				res.Error = err.Error()
			} else {
				if v == nil {
					v = map[string]any{}
				}
				res.Result = v
			}
			break
		}
	}
	if !found {
		res.Error = fmt.Sprintf("This app has no tool %s", call.Name)
	}
	resp, err := c.post(ctx, "/api/v1/chat/tool-results", res, "application/json")
	if err != nil {
		return ChatStreamEvent{}, err
	}
	resp.Body.Close()
	return ChatStreamEvent{Type: "tool_call", ToolName: call.Name, Arguments: call.Arguments, Result: res.Result, Error: res.Error}, nil
}
