"""JunyoungJung · 2026-12-16 · 같은 후속 질문에 두 가지 대화 기록 보내기"""
import json

from shop import QUESTION, find_orders, get_delivery


def follow_up(history):
    for message in reversed(history):
        if message["role"] == "assistant" and "order_id" in message:
            return get_delivery(message["order_id"])["expected"]
    return "어느 주문인가요?"


if __name__ == "__main__":
    order = find_orders("키보드")[0]
    history = [{"role": "user", "content": QUESTION},
               {"role": "assistant", "content": "대전 허브입니다.", "order_id": order["order_id"]}]
    saved = json.dumps(history, ensure_ascii=False)
    print("저장한 세션", saved)
    question = {"role": "user", "content": "그럼 언제 와요?"}
    for label, past in [("새 대화", []), ("이어 읽기", json.loads(saved))]:
        print(label, len(past) + 1, "개 메시지 →", follow_up(past + [question]))
