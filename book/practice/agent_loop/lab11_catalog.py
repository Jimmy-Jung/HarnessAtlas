"""JunyoungJung · 2026-12-16 · 필요한 도구만 고르고 실행 전후에 기록 남기기"""
from lab04_dispatch import dispatch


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


if __name__ == "__main__":
    for topic in CATALOG:
        print("결과", invoke(topic, "A-7731"))
