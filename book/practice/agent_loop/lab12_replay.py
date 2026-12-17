"""JunyoungJung · 2026-12-16 · 저장한 한 턴에서 사라진 결과 찾기"""
import json
import sys
from pathlib import Path

from fake_model import make_model
from shop import QUESTION, TOOL_DEFINITIONS


def replay(events):
    request, result = events
    expected = [b["id"] for b in request["content"] if b["type"] == "tool_use"]
    received = [b["tool_use_id"] for b in result["content"] if b["type"] == "tool_result"]
    if sorted(expected) != sorted(received):
        return f"불일치 {expected} / {received}"
    history = [{"role": "user", "content": QUESTION}, request, result]
    reply = make_model()(history, TOOL_DEFINITIONS)
    return reply["content"][-1]["name"]


if __name__ == "__main__":
    path = Path(__file__).parent / "expected/step1-first-turn.json"
    events = json.load(sys.stdin) if "--stdin" in sys.argv else json.loads(path.read_text(encoding="utf-8"))
    print("원본", replay(events))
    events[1]["content"][0]["tool_use_id"] = "t9"
    print("다른 번호", replay(events))
    events[1]["content"].clear()
    print("누락", replay(events))
