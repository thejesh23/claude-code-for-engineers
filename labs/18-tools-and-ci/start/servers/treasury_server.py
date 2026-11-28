"""A tiny MCP server: the finance team's exchange rates, as a tool Claude can call.

It speaks the Model Context Protocol over stdin and stdout, one JSON message
per line, with nothing but the standard library. Real servers use an SDK;
this one is short enough to read in a minute.

    claude mcp add --scope project treasury -- uv run python servers/treasury_server.py
"""

from __future__ import annotations

import json
import sys

# Units of USD for one unit of each currency. In real life this would be a call to the treasury system.
RATES = {"EUR": "1.0931", "GBP": "1.2714", "INR": "0.01187"}
MONTH = "2026-11"

TOOL = {
    "name": "exchange_rate",
    "description": "The finance team's official exchange rate to USD for this month. Use it, don't guess a rate.",
    "inputSchema": {
        "type": "object",
        "properties": {"currency": {"type": "string", "description": "ISO 4217 code, like EUR"}},
        "required": ["currency"],
    },
}


def call_tool(arguments: dict) -> dict:
    code = str(arguments.get("currency", "")).upper()
    if code not in RATES:
        return {"content": [{"type": "text", "text": f"No treasury rate for {code!r}."}], "isError": True}
    return {"content": [{"type": "text", "text": f"1 {code} = {RATES[code]} USD (treasury rate for {MONTH})"}]}


def handle(message: dict) -> dict | None:
    method, params = message.get("method"), message.get("params") or {}
    if "id" not in message:
        return None  # a notification, such as notifications/initialized
    if method == "initialize":
        result = {
            "protocolVersion": params.get("protocolVersion", "2025-06-18"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "treasury", "version": "1.0.0"},
        }
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call" and params.get("name") == TOOL["name"]:
        result = call_tool(params.get("arguments") or {})
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc": "2.0", "id": message["id"], "error": {"code": -32601, "message": f"unknown method {method}"}}
    return {"jsonrpc": "2.0", "id": message["id"], "result": result}


def main() -> int:
    for line in sys.stdin:
        if not line.strip():
            continue
        reply = handle(json.loads(line))
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
