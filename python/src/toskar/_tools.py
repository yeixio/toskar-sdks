"""Your app's own functions, for the model to call during a chat (#1593)."""

from __future__ import annotations

import inspect
import typing
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

_TYPES: dict[Any, str] = {str: "string", int: "integer", float: "number", bool: "boolean", list: "array", dict: "object"}


@dataclass(frozen=True)
class Tool:
    """A function of your app the model can call during a chat. Make one
    with the ``tool`` decorator."""

    name: str
    description: str
    run: Callable[..., Any]
    parameters: dict[str, Any] = field(default_factory=dict)
    read_only: bool = False

    def definition(self) -> dict[str, Any]:
        """The tool as POST /api/v1/chat's client_tools takes it."""
        out: dict[str, Any] = {"name": self.name, "description": self.description, "parameters": self.parameters}
        if self.read_only:
            out["read_only"] = True
        return out


def _json_type(hint: Any) -> dict[str, Any]:
    origin = typing.get_origin(hint)
    if origin is typing.Union or str(origin) == "<class 'types.UnionType'>":
        args = [a for a in typing.get_args(hint) if a is not type(None)]
        return _json_type(args[0]) if len(args) == 1 else {}
    if origin is typing.Literal:
        return {"enum": list(typing.get_args(hint))}
    if origin in (list, tuple, set):
        items = typing.get_args(hint)
        return {"type": "array", **({"items": _json_type(items[0])} if items else {})}
    if origin is dict:
        return {"type": "object"}
    t = _TYPES.get(hint)
    return {"type": t} if t else {}


def _parameters(fn: Callable[..., Any]) -> dict[str, Any]:
    hints = typing.get_type_hints(fn)
    props: dict[str, Any] = {}
    required: list[str] = []
    for name, p in inspect.signature(fn).parameters.items():
        if p.kind in (p.VAR_POSITIONAL, p.VAR_KEYWORD):
            continue
        props[name] = _json_type(hints.get(name, Any))
        if p.default is p.empty:
            required.append(name)
    schema: dict[str, Any] = {"type": "object", "properties": props}
    if required:
        schema["required"] = required
    return schema


def tool(
    fn: Callable[..., Any] | None = None,
    *,
    name: str | None = None,
    description: str | None = None,
    read_only: bool = False,
    parameters: dict[str, Any] | None = None,
) -> Any:
    """Makes a function one the model can call during a chat. Its name,
    docstring, and typed arguments describe it to the model; what it
    returns (any JSON, or text) goes back to the model, and an exception
    tells the model it failed::

        @tool(read_only=True)
        def get_order(number: int) -> dict:
            \"\"\"An order's items and status, by its number.\"\"\"
            return orders[number]

        answer = toskar.chat("What's in order 42?", tools=[get_order])

    It can be async with AsyncToskar.
    """

    def make(f: Callable[..., Any]) -> Tool:
        about = description or inspect.getdoc(f) or ""
        if not about:
            raise ValueError(f"tool {f.__name__} needs a docstring or description: the model reads it to decide when to use it")
        return Tool(name=name or f.__name__, description=about, run=f, parameters=parameters or _parameters(f), read_only=read_only)

    return make(fn) if fn is not None else make


def run_sync(t: Tool | None, call_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if t is None:
        return {"error": f"This app has no tool {call_name}"}
    try:
        result = t.run(**arguments)
        if inspect.isawaitable(result):
            import asyncio

            result = asyncio.run(_wait(result))
        return {"result": result}
    except Exception as err:  # noqa: BLE001 - the model hears what failed
        return {"error": str(err) or type(err).__name__}


async def run_async(t: Tool | None, call_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if t is None:
        return {"error": f"This app has no tool {call_name}"}
    try:
        result = t.run(**arguments)
        if inspect.isawaitable(result):
            result = await result
        return {"result": result}
    except Exception as err:  # noqa: BLE001
        return {"error": str(err) or type(err).__name__}


async def _wait(a: Any) -> Any:
    return await a
