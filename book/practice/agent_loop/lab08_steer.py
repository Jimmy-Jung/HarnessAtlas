"""JunyoungJung · 2026-12-16 · 작업 중 도착한 정정과 할 일 반영"""
from collections import deque


def next_input(result, pending):
    blocks = [result]
    while pending:
        blocks.append({"type": "text", "text": pending.popleft()})
    return blocks


if __name__ == "__main__":
    queue = deque(["고객 정정: 키보드 대신 마우스 패드", "남은 일: 주문 다시 찾기"])
    previous = {"type": "tool_result", "tool_use_id": "t1", "content": "A-7731"}
    for block in next_input(previous, queue):
        print(block)
    print("남은 알림", len(queue))
    fresh = {"type": "tool_result", "tool_use_id": "t2", "content": "A-7702"}
    print("다음 차례", next_input(fresh, queue))
