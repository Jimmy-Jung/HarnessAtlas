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


def demo(events):
    request, result = events
    original = result["content"][0]
    wrong = {**result, "content": [{**original, "tool_use_id": "t9"}]}
    missing = {**result, "content": []}
    duplicate = {**result, "content": [original, original]}
    lines = []
    for label, sample in [("원본", result), ("다른 번호", wrong), ("누락", missing), ("중복", duplicate)]:
        lines.append(f"{label} {replay([request, sample])}")
    return "\n".join(lines)


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        # 이미 변형한 입력은 그대로 한 번만 검사한다.
        print(replay(json.load(sys.stdin)))
    else:
        path = Path(__file__).parent / "expected/step1-first-turn.json"
        print(demo(json.loads(path.read_text(encoding="utf-8"))))
