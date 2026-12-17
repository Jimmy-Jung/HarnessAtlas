"""JunyoungJung · 2026-12-16 · 직접 호출과 어댑터 경유 호출의 입력 비교"""
from copy import deepcopy

from shop import QUESTION, TOOL_DEFINITIONS


def request(question):
    return {"messages": [{"role": "user", "content": question}],
            "tools": deepcopy(TOOL_DEFINITIONS)}


def via_adapter(question, defaults):
    body = request(question)
    for key, value in defaults.items():
        body.setdefault(key, value)
    return body


if __name__ == "__main__":
    original = request(QUESTION)
    instruction = {"system": "항상 짧게 답하기"}
    limit = {"max_tokens": 80}
    for defaults in [{}, instruction, limit, instruction | limit]:
        wrapped = via_adapter(QUESTION, defaults)
        added = {key: value for key, value in wrapped.items() if key not in original}
        print("같은 입력", wrapped == original, "추가된 필드", added)
