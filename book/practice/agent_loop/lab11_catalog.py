"""JunyoungJung · 2026-12-16 · 필요한 도구만 고르고 실행 전후에 기록 남기기"""
from lab04_dispatch import dispatch
from shop import get_delivery


CATALOG = {
    "배송": ("shop.get_delivery", "예정일에는 반드시 ‘예정’ 표시"),
    "반품": ("returns.lookup", "접수일과 처리일 구분"),
}


def invoke(topic, order):
    name, instruction = CATALOG[topic]
    print("선택", name, "지침", instruction)
    if name != "shop.get_delivery":
        return "현재 연결된 도구가 없습니다"
    print("실행 전", name)
    value = dispatch("get_delivery", {"order_id": order})
    print("실행 후", name, "출력 길이", len(value))
    return value


def can_send(delivery, message):
    """배송표와 상담 창의 정해진 표시 문구를 대조한다."""
    if delivery["status"] == "배송 중":
        return message == f"{delivery['expected']} 도착 예정"
    return delivery["status"] == "배송 완료" and message == "배송 완료"


if __name__ == "__main__":
    for topic in CATALOG:
        print("결과", invoke(topic, "A-7731"))

    for order in ["A-7731", "A-7702"]:
        row = get_delivery(order)
        print(order, row["status"], "예정일", row["expected"])
        for message in ["12월 17일 도착 예정", "배송 완료"]:
            print(message, "→", "전송" if can_send(row, message) else "보류")
