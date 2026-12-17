"""JunyoungJung · 2026-12-16 · 도구 입력 검사와 후보가 여러 개인 주문"""
import re

from shop import TOOLS, find_orders


def dispatch(name, args):
    if name != "get_delivery":
        return "허용되지 않은 도구"
    if not isinstance(args, dict) or set(args) != {"order_id"}:
        return "order_id 하나가 필요합니다"
    key = args["order_id"]
    if not isinstance(key, str) or not re.fullmatch(r"A-[0-9]{4}", key):
        return "주문 번호 형식 오류"
    try:
        return TOOLS[name](order_id=key)["location"]
    except KeyError:
        return "일치하는 주문이 없습니다"


def resolve(rows):
    if len(rows) != 1:
        return "주문일을 골라 주세요" if rows else "상품 이름을 확인해 주세요"
    return dispatch("get_delivery", {"order_id": rows[0]["order_id"]})


if __name__ == "__main__":
    for args in [{"id": 7731}, {"order_id": "7731"}, {"order_id": "A-7713"}]:
        print(args, "→", dispatch("get_delivery", args))
    for word in ["이어폰", "키보드", ""]:
        rows = find_orders(word)
        print(len(rows), "건 →", resolve(rows))
