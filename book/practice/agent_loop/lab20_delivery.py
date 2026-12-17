"""JunyoungJung · 2026-12-16 · 전송 재시도와 도구 실행을 분리하기"""
import json

from lab04_dispatch import dispatch


def delays(replies, attempts=3):
    waits = []
    for index, (code, after) in enumerate(replies[:attempts]):
        if code not in {429, 503} or index + 1 == attempts:
            return code, waits
        waits.append(after if after is not None else 2 ** index)
    raise ValueError("응답 기록 부족")


def assemble(chunks):
    parts = []
    for kind, data in chunks:
        if kind == "delta":
            parts.append(data)
        elif kind == "done":
            return json.loads("".join(parts))
    return None


def lookup(chunks):
    try:
        args = assemble(chunks)
    except json.JSONDecodeError:
        return "JSON 오류"
    if args is None:
        return "완료 대기"
    return dispatch("get_delivery", args)


if __name__ == "__main__":
    for replies in [[(429, 0), (503, None), (200, None)], [(400, None)], [(503, None)] * 3]:
        print("최종 상태와 대기 초", delays(replies))
    chunks = [("delta", '{"order_id":"A-'), ("delta", '7731"}')]
    done = [("done", "")]
    print("완료 전 →", lookup(chunks))
    print("완료 후 →", lookup(chunks + done))
    print("첫 조각만 받고 완료", lookup(chunks[:1] + done))
