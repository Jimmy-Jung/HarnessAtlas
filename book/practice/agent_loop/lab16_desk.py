"""JunyoungJung · 2026-12-16 · 종합 과제 · 배송 조회와 정책 확인을 합친 상담"""
from fake_model import make_model, tool_history
from lab15_retrieve import retrieve
from shop import QUESTION
from step4_turn_limit import run


def consult(service, habit=None, limit=6):
    messages = [{"role": "user", "content": QUESTION}]
    reason, answer = run(messages, make_model(habit), max_turns=limit)
    pairs = tool_history(messages)
    if reason != "end_turn" or not answer:
        return reason, len(pairs), None
    policy = retrieve("배송 지연 보상", service)
    if not policy:
        return "review", len(pairs), answer + " 보상 기준은 확인이 필요합니다."
    doc, _, _, rule = policy
    return reason, len(pairs), f"{answer} [{doc}] {rule}. 지급 여부는 미정입니다."


if __name__ == "__main__":
    for args in [("일반",), ("특급", "typo"), ("해외",), ("일반", "cut_off"),
                 ("일반", "stubborn", 3)]:
        status, calls, text = consult(*args)
        print(args, "도구", calls, "종료", status, "→", text)
