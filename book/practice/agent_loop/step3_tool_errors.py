"""JunyoungJung · 2026-12-16 · 3단계: 도구가 실패하면 멈추지 않고 실패 내용을 모델에게 돌려준다."""
import json

from shop import TOOL_DEFINITIONS, TOOLS
from show import print_messages, print_request_log, start_demo


def text_of(content):
    return "".join(block["text"] for block in content if block["type"] == "text")


def run_tool(block):
    """도구 요청 하나를 실행한다. 실패해도 예외를 밖으로 내보내지 않고 오류 결과를 만든다."""
    result = {"type": "tool_result", "tool_use_id": block["id"]}
    try:
        output = TOOLS[block["name"]](**block["input"])
        result["content"] = json.dumps(output, ensure_ascii=False)
    except Exception as error:
        # 없는 도구 이름, 잘못된 입력, 도구 안의 오류가 모두 여기로 온다. 무엇이든 모델이 읽을 글로 바꾼다.
        result["content"] = f"{type(error).__name__}: {error}"
        result["is_error"] = True
    return result


def run_tools(content):
    return [run_tool(block) for block in content if block["type"] == "tool_use"]


def run(messages, call_model):
    """(끝난 이유, 고객에게 보낼 답)을 돌려준다. 완성된 답이 없으면 답은 None이다."""
    while True:
        response = call_model(messages, TOOL_DEFINITIONS)
        messages.append({"role": "assistant", "content": response["content"]})
        stop_reason = response["stop_reason"]
        if stop_reason == "tool_use":
            messages.append({"role": "user", "content": run_tools(response["content"])})
        elif stop_reason == "end_turn":
            return stop_reason, text_of(response["content"])
        else:
            return stop_reason, None


if __name__ == "__main__":
    messages, call_model, log = start_demo()
    stop_reason, answer = run(messages, call_model)
    print_messages(messages)
    print(f"끝난 이유: {stop_reason}")
    print(f"고객에게 보낸 답: {answer}")
    print_request_log(log)
