"""JunyoungJung · 2026-12-16 · 실습 결과를 눈으로 따라가기 위한 출력 도우미."""
import json
import sys

from fake_model import make_model
from shop import QUESTION

# 끝나지 않는 반복문을 실험할 때 터미널이 멈추지 않도록, 모델 호출이 이 횟수에 닿으면 실험을 멈춘다.
CALL_CAP = 8


def as_json(value):
    return json.dumps(value, ensure_ascii=False)


def print_messages(messages):
    """메시지 배열을 한 줄에 한 블록씩 출력한다."""
    for message in messages:
        if isinstance(message["content"], str):
            print(f"[사용자] {message['content']}")
            continue
        for block in message["content"]:
            if block["type"] == "text":
                print(f"[모델] {block['text']}")
            elif block["type"] == "tool_use":
                print(f"[모델 → 도구] {block['name']} {as_json(block['input'])}")
            elif block["type"] == "tool_result":
                label = "도구 오류 → 모델" if block.get("is_error") else "도구 → 모델"
                print(f"[{label}] {block['content']}")


def print_request_log(log):
    for number, (count, size) in enumerate(log, 1):
        print(f"호출 {number}: 메시지 {count}개 · {size}자")


def with_request_log(call_model, log):
    """모델을 호출할 때마다 보낸 배열의 메시지 수와 글자 수를 log에 적는다."""

    def logged(messages, tools):
        if len(log) == CALL_CAP:
            print_request_log(log)
            print(f"모델을 {CALL_CAP}번 호출해도 끝나지 않아 실험을 멈췄습니다.")
            raise SystemExit(1)
        log.append((len(messages), len(as_json(messages))))
        return call_model(messages, tools)

    return logged


def start_demo():
    """실습 한 번에 필요한 세 가지를 만든다: 질문이 든 배열, 가상 모델, 호출 기록.

    명령줄 첫 인자로 가상 모델의 버릇을 고른다. 예: python step1_loop.py cut_off
    """
    habit = sys.argv[1] if len(sys.argv) > 1 else None
    messages = [{"role": "user", "content": QUESTION}]
    log = []
    return messages, with_request_log(make_model(habit), log), log
