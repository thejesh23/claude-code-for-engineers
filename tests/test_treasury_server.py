"""The Lab 18 MCP server answers the three calls a client makes."""

import json
import subprocess
import sys
from pathlib import Path

SERVER = Path(__file__).resolve().parent.parent / "labs/18-tools-and-ci/start/servers/treasury_server.py"


def talk(*messages: dict) -> list[dict]:
    text = "".join(json.dumps({"jsonrpc": "2.0", **m}) + "\n" for m in messages)
    done = subprocess.run([sys.executable, str(SERVER)], input=text, capture_output=True, text=True, timeout=30)
    return [json.loads(line) for line in done.stdout.splitlines()]


def test_initialize_list_and_call():
    hello, tools, rate, missing = talk(
        {"id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
        {"method": "notifications/initialized"},
        {"id": 2, "method": "tools/list"},
        {"id": 3, "method": "tools/call", "params": {"name": "exchange_rate", "arguments": {"currency": "eur"}}},
        {"id": 4, "method": "tools/call", "params": {"name": "exchange_rate", "arguments": {"currency": "XXX"}}},
    )
    assert hello["result"]["protocolVersion"] == "2025-06-18"
    assert [tool["name"] for tool in tools["result"]["tools"]] == ["exchange_rate"]
    assert "1 EUR = 1.0931 USD" in rate["result"]["content"][0]["text"]
    assert missing["result"]["isError"] is True


def test_unknown_method_is_an_error():
    (reply,) = talk({"id": 9, "method": "resources/list"})
    assert reply["error"]["code"] == -32601
