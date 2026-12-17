"""JunyoungJung · 2026-12-16 · 창에 들어오는 정보와 빠지는 정보"""
WINDOW = 1200
OUTPUT = 200
BASE = 340
PAIR = 180


def remaining(rows, pairs):
    return WINDOW - OUTPUT - BASE - sum(rows) - PAIR * pairs


def checkpoint(order, events):
    return {"order": order, "last": events[-1], "pending": "도착일 확인"}


if __name__ == "__main__":
    for sizes, pairs in [([480, 240], 1), ([60, 60], 1), ([60, 60], 3)]:
        print("조회", sizes, "왕복", pairs, "남은 칸", remaining(sizes, pairs))
    events = ["수거", "집하", "대전 허브"]
    print("요약", checkpoint("A-7731", events))
    print("최근 두 줄", events[-2:])
