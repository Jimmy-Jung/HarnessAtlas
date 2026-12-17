"""JunyoungJung · 2026-12-16 · 0단계: 모델을 한 번만 호출한다."""
from shop import TOOL_DEFINITIONS
from show import print_messages, start_demo


def run(messages, call_model):
    response = call_model(messages, TOOL_DEFINITIONS)
    messages.append({"role": "assistant", "content": response["content"]})
    return response["stop_reason"]


if __name__ == "__main__":
    messages, call_model, log = start_demo()
    stop_reason = run(messages, call_model)
    print_messages(messages)
    print(f"끝난 이유: {stop_reason}")
