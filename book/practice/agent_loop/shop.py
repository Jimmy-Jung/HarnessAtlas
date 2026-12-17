"""JunyoungJung · 2026-12-16 · 실습용 가상 쇼핑몰. 주문 데이터와 모델에 제공할 도구 두 개."""

ORDERS = {
    "A-7731": {"item": "기계식 키보드", "ordered": "12월 8일"},
    "A-7702": {"item": "마우스 패드", "ordered": "12월 1일"},
}
DELIVERIES = {
    "A-7731": {"status": "배송 중", "location": "대전 허브", "expected": "12월 17일"},
    "A-7702": {"status": "배송 완료", "location": "문 앞", "expected": "12월 3일"},
}

QUESTION = "지난주에 주문한 키보드가 아직 안 왔어요. 지금 어디쯤인가요?"


def find_orders(keyword):
    """로그인한 고객의 주문 중 상품 이름에 keyword가 들어간 주문을 찾는다."""
    return [
        {"order_id": order_id, **order}
        for order_id, order in ORDERS.items()
        if keyword in order["item"]
    ]


def get_delivery(order_id):
    """주문 번호로 배송 상태를 조회한다. 없는 번호를 받으면 KeyError가 난다."""
    return DELIVERIES[order_id]


TOOLS = {"find_orders": find_orders, "get_delivery": get_delivery}

# 모델에 보내는 도구 설명. 실습의 가상 모델은 이 인자를 받되 미리 정한 규칙으로 도구를 고른다.
TOOL_DEFINITIONS = [
    {
        "name": "find_orders",
        "description": "고객의 주문 내역에서 상품 이름으로 주문을 찾는다. 주문 번호를 모를 때 먼저 호출한다.",
        "input_schema": {
            "type": "object",
            "properties": {"keyword": {"type": "string", "description": "상품 이름의 일부"}},
            "required": ["keyword"],
        },
    },
    {
        "name": "get_delivery",
        "description": "주문 번호로 현재 배송 상태와 도착 예정일을 조회한다.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "A-7731 같은 주문 번호"}},
            "required": ["order_id"],
        },
    },
]
