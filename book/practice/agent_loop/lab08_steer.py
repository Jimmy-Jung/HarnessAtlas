"""JunyoungJung · 2026-12-16 · 작업 중 도착한 정정과 할 일 반영"""
from collections import deque


def next_input(result, pending):
    blocks = [result]
    while pending:
        blocks.append({"type": "text", "text": pending.popleft()})
    return blocks


def can_send(draft_version, current_version):
    """이 답을 준비한 뒤 고객의 요청이 바뀌었는지 확인한다."""
    return draft_version == current_version


if __name__ == "__main__":
    queue = deque(["고객 정정: 키보드 대신 마우스 패드", "남은 일: 주문 다시 찾기"])
    previous = {"type": "tool_result", "tool_use_id": "t1", "content": "A-7731"}
    for block in next_input(previous, queue):
        print(block)
    print("남은 알림", len(queue))
    fresh = {"type": "tool_result", "tool_use_id": "t2", "content": "A-7702"}
    print("다음 차례", next_input(fresh, queue))

    # 이번에는 키보드 위치에 대한 답까지 쓴 뒤에 정정이 도착한다.
    draft_version = 1
    for current_version in [1, 2]:
        action = "전송" if can_send(draft_version, current_version) else "보류"
        print(f"초안 버전 {draft_version} · 현재 상담 버전 {current_version} → 키보드 답변 {action}")
