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
    for defaults in [{}, {"system": "항상 짧게 답하기", "max_tokens": 80}]:
        wrapped = via_adapter(QUESTION, defaults)
        print("같은 입력", wrapped == original)
        print("차이", [key for key in wrapped if wrapped[key] != original.get(key)])
