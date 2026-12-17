"""JunyoungJung · 2026-12-16 · API 키 없이 반복문을 실험하는 가상 모델.

실제 모델처럼 메시지 배열 전체를 받고, Messages API 응답과 같은 모양의 dict를 돌려준다.
규칙은 단순하다. 배열에 들어 있는 도구 결과를 읽고 다음 행동을 정한다.
그래서 하네스가 결과를 배열에 넣어 주지 않으면 이 모델도 다음 단계로 가지 못한다.
"""
import json

WRONG_ORDER_ID = "A-7713"


def text(value):
    return {"type": "text", "text": value}


def tool_use(number, name, tool_input):
    return {"type": "tool_use", "id": f"toolu_{number:02}", "name": name, "input": tool_input}


def reply(stop_reason, *blocks):
    return {"role": "assistant", "content": list(blocks), "stop_reason": stop_reason}


def tool_history(messages):
    """배열에서 (도구 요청, 그 결과) 쌍을 순서대로 모은다."""
    requests = {}
    history = []
    for message in messages:
        if isinstance(message["content"], str):
            continue
        for block in message["content"]:
            if block["type"] == "tool_use":
                requests[block["id"]] = block
            elif block["type"] == "tool_result":
                history.append((requests[block["tool_use_id"]], block))
    return history


def make_model(habit=None):
    """가상 모델을 만든다. habit으로 실제 모델에서 볼 수 있는 실수를 하나 켠다.

    - "typo": 배송 조회에서 주문 번호를 한 번 잘못 적는다. 오류를 보면 고친다.
    - "stubborn": 주문 번호를 잘못 적고, 오류를 봐도 같은 요청을 되풀이한다.
    - "cut_off": 마지막 답변이 길이 제한에 걸려 문장 중간에서 끊긴다.
    """

    def call_model(messages, tools):
        history = tool_history(messages)
        next_number = len(history) + 1
        if not history:
            return reply(
                "tool_use",
                text("주문 내역부터 찾아보겠습니다."),
                tool_use(next_number, "find_orders", {"keyword": "키보드"}),
            )

        orders = json.loads(history[0][1]["content"])
        if not orders:
            return reply("end_turn", text("키보드 주문을 찾지 못했습니다. 주문하신 계정이 맞는지 확인해 주세요."))
        order = orders[0]

        last_request, last_result = history[-1]
        if last_result.get("is_error"):
            if habit == "stubborn":
                return reply("tool_use", tool_use(next_number, last_request["name"], last_request["input"]))
            return reply(
                "tool_use",
                text("주문 번호를 잘못 적었습니다. 다시 조회하겠습니다."),
                tool_use(next_number, "get_delivery", {"order_id": order["order_id"]}),
            )

        if last_request["name"] == "find_orders":
            order_id = WRONG_ORDER_ID if habit in ("typo", "stubborn") else order["order_id"]
            return reply("tool_use", tool_use(next_number, "get_delivery", {"order_id": order_id}))

        delivery = json.loads(last_result["content"])
        if habit == "cut_off":
            return reply("max_tokens", text(f"{order['item']}는 지금 {delivery['location']}에 있고, 도착 예정일은"))
        return reply(
            "end_turn",
            text(f"{order['item']}는 지금 {delivery['location']}에 있고, {delivery['expected']}에 도착할 예정입니다."),
        )

    return call_model
