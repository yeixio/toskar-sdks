import json

import httpx
import pytest
import respx

from toskar import CONTRACT_VERSION, AsyncToskar, Done, ErrorCodes, Replace, Token, ToolCall, Toskar, ToskarError, models, read_events, tool

BASE = "http://127.0.0.1:7331"


def sse(*events: str) -> httpx.Response:
    return httpx.Response(200, headers={"Content-Type": "text/event-stream"}, content="".join(events).encode())


@respx.mock
def test_reaches_this_computer_says_its_contract_and_sends_a_key():
    route = respx.get(f"{BASE}/api/v1/version").respond(json={"version": "1.11.0", "commit": "abc", "build_date": "2026-10-23", "product": "Toskar Core", "license": "AGPL-3.0", "source": "https://github.com/yeixio/toskar-core", "contract": {"version": "1.56", "major": 1}})
    v = Toskar(api_key="tk_test").version()
    assert v.version == "1.11.0"
    request = route.calls.last.request
    assert request.headers["Toskar-Client-Contract"] == CONTRACT_VERSION
    assert request.headers["Authorization"] == "Bearer tk_test"


@respx.mock
def test_reads_the_url_and_key_from_the_environment(monkeypatch):
    monkeypatch.setenv("TOSKAR_URL", "http://studio.local:7331/")
    monkeypatch.setenv("TOSKAR_API_KEY", "tk_env")
    route = respx.get("http://studio.local:7331/api/v1/models").respond(json=[])
    assert Toskar().api.list_models() == []
    assert route.calls.last.request.headers["Authorization"] == "Bearer tk_env"


@respx.mock
def test_chats_waiting_for_the_whole_answer():
    route = respx.post(f"{BASE}/api/v1/chat").respond(json={"content": "Hello!", "metrics": {"prompt_tokens": 3, "completion_tokens": 2, "total_tokens": 5, "ttft_ms": 1, "prompt_ms": 1, "eval_ms": 1, "total_ms": 2, "prompt_tok_per_sec": 1, "eval_tok_per_sec": 1}})
    answer = Toskar().chat("Hi", profile_id="default", conversation_id=None)
    assert answer.content == "Hello!" and answer.metrics.prompt_tokens == 3
    assert json.loads(route.calls.last.request.content) == {"message": "Hi", "profile_id": "default", "stream": False}


@respx.mock
def test_streams_an_answer_as_it_is_written():
    respx.post(f"{BASE}/api/v1/chat").mock(return_value=sse('event: token\ndata: {"content":"Hel"}\n\n', ": ping\n\n", 'event: token\ndata: {"content":"lo"}\n\n', "event: done\ndata: {}\n\n"))
    assert list(Toskar().chat_stream("Hi")) == [Token("Hel"), Token("lo"), Done()]


@respx.mock
def test_passes_on_what_replaces_a_live_answer():
    respx.post(f"{BASE}/api/v1/chat").mock(return_value=sse('event: token\ndata: {"content":"Let me"}\n\n', 'event: replace\ndata: {"content":""}\n\n', 'event: token\ndata: {"content":"Clean"}\n\n', 'event: replace\ndata: {"content":"All clean"}\n\n', "event: done\ndata: {}\n\n"))
    assert list(Toskar().chat_stream("Hi", live=True)) == [Token("Let me"), Replace(""), Token("Clean"), Replace("All clean"), Done()]


@respx.mock
def test_raises_a_streamed_failure_with_its_code():
    respx.post(f"{BASE}/api/v1/chat").mock(return_value=sse('event: token\ndata: {"content":"Hi"}\n\n', 'event: error_code\ndata: {"code":"MODEL_NOT_INSTALLED","message":"model x is not installed","details":{"model_id":"x"}}\n\n', "event: error\ndata: model x is not installed\n\n"))
    with pytest.raises(ToskarError) as err:
        list(Toskar().chat_stream("Hi"))
    assert err.value.code == ErrorCodes.MODEL_NOT_INSTALLED and err.value.details == {"model_id": "x"}


@respx.mock
def test_says_when_a_stream_was_cut_off():
    respx.post(f"{BASE}/api/v1/chat").mock(return_value=sse('event: token\ndata: {"content":"Hi"}\n\n'))
    with pytest.raises(ToskarError) as err:
        list(Toskar().chat_stream("Hi"))
    assert err.value.code == "CONNECTION_LOST"


@respx.mock
def test_turns_an_error_answer_into_a_toskar_error():
    respx.post(f"{BASE}/api/v1/chat").respond(401, json={"error": {"code": "API_KEY_REQUIRED", "message": "an API key is required"}})
    with pytest.raises(ToskarError) as err:
        Toskar().chat("Hi")
    assert (err.value.status, err.value.code, str(err.value)) == (401, "API_KEY_REQUIRED", "an API key is required")


@respx.mock
def test_retries_a_safe_request_but_never_a_chat(monkeypatch):
    monkeypatch.setattr("toskar._client._Options.backoff", staticmethod(lambda attempt: 0))
    models_route = respx.get(f"{BASE}/api/v1/models").mock(side_effect=[httpx.Response(503), httpx.Response(503), httpx.Response(200, json=[])])
    assert Toskar().api.list_models() == []
    assert models_route.call_count == 3
    chat = respx.post(f"{BASE}/api/v1/chat").respond(503)
    with pytest.raises(ToskarError):
        Toskar().chat("Hi")
    assert chat.call_count == 1


@respx.mock
def test_every_route_is_typed():
    respx.post(f"{BASE}/api/v1/conversations").respond(201, json={"id": "c1", "title": "Trip", "memory_off": False, "compact_off": False, "created_at": "2026-10-23T00:00:00Z", "updated_at": "2026-10-23T00:00:00Z", "a_newer_field": 1})
    conv = Toskar().api.create_conversation(body={"title": "Trip"})
    assert isinstance(conv, models.Conversation) and conv.id == "c1"
    respx.get(f"{BASE}/api/v1/conversations/c1/messages").respond(json=[])
    assert Toskar().api.list_conversation_messages("c1") == []


@respx.mock
def test_reads_the_events_stream():
    respx.get(f"{BASE}/api/v1/events").mock(return_value=sse('event: model.unloaded\ndata: {"id":"e1","type":"model.unloaded","timestamp":"2026-10-23T00:00:00Z","contract":"1.56","data":{"model_id":"m"}}\n\n'))
    assert [e.type for e in Toskar().events()] == ["model.unloaded"]


@pytest.mark.asyncio
@respx.mock
async def test_async_streams_too():
    respx.post(f"{BASE}/api/v1/chat").mock(return_value=sse('event: token\ndata: {"content":"Hi"}\n\n', "event: done\ndata: {}\n\n"))
    async with AsyncToskar() as toskar:
        assert [e async for e in toskar.chat_stream("Hi")] == [Token("Hi"), Done()]


def test_read_events_reads_names_data_on_several_lines_and_skips_comments():
    lines = ["event: a", "data: 1", "data: 2", "", ": ping", "", "data: plain"]
    assert [(e.event, e.data) for e in read_events(lines)] == [("a", "1\n2"), ("message", "plain")]


TOOL_STREAM = (
    'event: tool_call\ndata: {"call_id":"call_1","name":"get_order","arguments":{"number":42}}\n\n',
    'event: tool_call\ndata: {"call_id":"call_2","name":"broken","arguments":{}}\n\n',
    'event: tool_call\ndata: {"call_id":"call_3","name":"nope","arguments":{}}\n\n',
    'event: token\ndata: {"content":"Tea."}\n\n',
    "event: done\ndata: {}\n\n",
)


@tool(read_only=True)
def get_order(number: int, gift: bool = False) -> dict:
    """An order's items, by its number."""
    return {"number": number, "items": ["tea"]}


@tool
def broken() -> str:
    """Fails."""
    raise ValueError("no such order")


def test_a_tool_is_described_from_its_function():
    assert get_order.definition() == {
        "name": "get_order", "description": "An order's items, by its number.", "read_only": True,
        "parameters": {"type": "object", "properties": {"number": {"type": "integer"}, "gift": {"type": "boolean"}}, "required": ["number"]},
    }
    with pytest.raises(ValueError):
        tool(lambda: None)


@respx.mock
def test_runs_your_tools_when_the_model_calls_them():
    chat = respx.post(f"{BASE}/api/v1/chat").mock(return_value=sse(*TOOL_STREAM))
    results = respx.post(f"{BASE}/api/v1/chat/tool-results").respond(json={"received": True})
    events = list(Toskar().chat_stream("What's in order 42?", tools=[get_order, broken]))
    sent = json.loads(chat.calls.last.request.content)
    assert "tools" not in sent and [t["name"] for t in sent["client_tools"]] == ["get_order", "broken"] and sent["stream"] is True
    assert [json.loads(c.request.content) for c in results.calls] == [
        {"call_id": "call_1", "result": {"number": 42, "items": ["tea"]}},
        {"call_id": "call_2", "error": "no such order"},
        {"call_id": "call_3", "error": "This app has no tool nope"},
    ]
    assert events[0] == ToolCall(name="get_order", arguments={"number": 42}, result={"number": 42, "items": ["tea"]})
    assert events[-2:] == [Token("Tea."), Done()]
    assert Toskar().chat("x", tools=[get_order]).content == "Tea."


@pytest.mark.asyncio
@respx.mock
async def test_runs_async_tools_too():
    respx.post(f"{BASE}/api/v1/chat").mock(return_value=sse(*TOOL_STREAM))
    results = respx.post(f"{BASE}/api/v1/chat/tool-results").respond(json={"received": True})

    @tool
    async def get_order(number: int) -> str:
        """An order."""
        return f"order {number}"

    answer = await AsyncToskar().chat("x", tools=[get_order])
    assert answer.content == "Tea." and json.loads(results.calls[0].request.content) == {"call_id": "call_1", "result": "order 42"}
