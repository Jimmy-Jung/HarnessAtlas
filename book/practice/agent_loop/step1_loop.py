"""JunyoungJung · 2026-12-16 · 1단계: 모델이 도구를 요청하는 동안 실행하고 다시 묻는다."""
import json

from shop import TOOL_DEFINITIONS, TOOLS
from show import print_messages, print_request_log, start_demo


def text_of(content):
    return "".join(block["text"] for block in content if block["type"] == "text")


def run_tools(content):
    """응답에 든 도구 요청을 모두 실행해, 요청마다 결과 블록을 하나씩 만든다."""
    results = []
    for block in content:
        if block["type"] != "tool_use":
            continue
        output = TOOLS[block["name"]](**block["input"])
        results.append(
            {
                "type": "tool_result",
                "tool_use_id": block["id"],  # 어느 요청의 결과인지 모델이 알 수 있게 짝을 맞춘다.
                "content": json.dumps(output, ensure_ascii=False),
            }
        )
    return results


def run(messages, call_model):
    """고객에게 보낼 답을 돌려준다."""
    while True:
        response = call_model(messages, TOOL_DEFINITIONS)
        messages.append({"role": "assistant", "content": response["content"]})
        if response["stop_reason"] != "tool_use":
            return text_of(response["content"])
        messages.append({"role": "user", "content": run_tools(response["content"])})


if __name__ == "__main__":
    messages, call_model, log = start_demo()
    answer = run(messages, call_model)
    print_messages(messages)
    print(f"고객에게 보낸 답: {answer}")
    print_request_log(log)
