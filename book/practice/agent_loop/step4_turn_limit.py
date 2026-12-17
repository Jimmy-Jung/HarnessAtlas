"""JunyoungJung · 2026-12-16 · 4단계: 모델 호출 횟수에 한도를 두어 끝나지 않는 반복을 멈춘다."""
import json

from shop import TOOL_DEFINITIONS, TOOLS
from show import print_messages, print_request_log, start_demo

MAX_TURNS = 6


def text_of(content):
    return "".join(block["text"] for block in content if block["type"] == "text")


def run_tool(block):
    """도구 요청 하나를 실행한다. 실패해도 예외를 밖으로 내보내지 않고 오류 결과를 만든다."""
    result = {"type": "tool_result", "tool_use_id": block["id"]}
    try:
        output = TOOLS[block["name"]](**block["input"])
        result["content"] = json.dumps(output, ensure_ascii=False)
    except Exception as error:
        result["content"] = f"{type(error).__name__}: {error}"
        result["is_error"] = True
    return result


def run_tools(content):
    return [run_tool(block) for block in content if block["type"] == "tool_use"]


def run(messages, call_model, max_turns=MAX_TURNS):
    """(끝난 이유, 고객에게 보낼 답)을 돌려준다. 완성된 답이 없으면 답은 None이다."""
    for _ in range(max_turns):
        response = call_model(messages, TOOL_DEFINITIONS)
        messages.append({"role": "assistant", "content": response["content"]})
        stop_reason = response["stop_reason"]
        if stop_reason == "tool_use":
            messages.append({"role": "user", "content": run_tools(response["content"])})
        elif stop_reason == "end_turn":
            return stop_reason, text_of(response["content"])
        else:
            return stop_reason, None
    # 모델이 멈춘 것이 아니라 하네스가 멈춘 것이므로, 모델의 종료 사유와 겹치지 않는 이름을 쓴다.
    return "turn_limit", None


if __name__ == "__main__":
    messages, call_model, log = start_demo()
    stop_reason, answer = run(messages, call_model)
    print_messages(messages)
    print(f"끝난 이유: {stop_reason}")
    print(f"고객에게 보낸 답: {answer}")
    print_request_log(log)
