"""JunyoungJung · 2026-12-16 · 종합 과제 · 배송 조회와 정책 확인을 합친 상담"""
from fake_model import make_model, tool_history
from lab15_retrieve import retrieve
from shop import ORDERS, QUESTION
from step4_turn_limit import run


def consult(service, habit=None, limit=6, *, trace=None):
    messages = [{"role": "user", "content": QUESTION}]
    reason, answer = run(messages, make_model(habit), max_turns=limit)
    pairs = tool_history(messages)
    if trace is not None:
        trace.extend(pairs)
    if reason != "end_turn" or not answer:
        return reason, len(pairs), None
    located = any(request["name"] == "get_delivery" and not result.get("is_error")
                  for request, result in pairs)
    if not located:
        return "review", len(pairs), answer
    policy = retrieve("배송 지연 보상", service)
    if not policy:
        return "review", len(pairs), answer + " 보상 기준은 확인이 필요합니다."
    doc, _, _, rule = policy
    return reason, len(pairs), f"{answer} [{doc}] {rule}. 지급 여부는 미정입니다."


def show_trace(pairs):
    for request, result in pairs:
        print(request["id"], request["name"], request["input"])
        label = "오류" if result.get("is_error") else "결과"
        print(" ", result["tool_use_id"], label, result["content"])


if __name__ == "__main__":
    from unittest.mock import patch

    for args in [("일반",), ("특급", "typo"), ("해외",), ("일반", "cut_off"),
                 ("일반", "stubborn", 3)]:
        status, calls, text = consult(*args)
        print(args, "도구", calls, "종료", status, "→", text)
    with patch.dict(ORDERS, clear=True):
        status, calls, text = consult("일반")
        print("주문 없음", "도구", calls, "종료", status, "→", text)

    print("일반 배송 · 한 번 오타")
    for limit in (3, 4, 6):
        trace = []
        status, calls, text = consult("일반", "typo", limit, trace=trace)
        print("한도", limit, "도구", calls, "종료", status, "→", text)
        if limit == 3:
            show_trace(trace)

    print("일반 배송 · 반복 오류")
    trace = []
    consult("일반", "stubborn", 3, trace=trace)
    show_trace(trace)
