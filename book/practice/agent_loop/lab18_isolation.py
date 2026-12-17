"""JunyoungJung · 2026-12-16 · 작업 복사본과 공유 상태의 차이 관찰"""
from copy import deepcopy


if __name__ == "__main__":
    base = {"labels": {"배송": "도착"}, "queue": []}
    left, right = deepcopy(base), deepcopy(base)
    left["labels"]["배송"] = "도착 예정"
    print("왼쪽", left["labels"], "오른쪽", right["labels"])
    print("복사 직후 같은 큐인가?", left["queue"] is right["queue"])
    left["queue"] = right["queue"] = base["queue"]
    print("연결 직후 같은 큐인가?", left["queue"] is right["queue"])
    left["queue"].append("A-7731")
    print("공유 큐", right["queue"])
    right["queue"] = []
    print("분리 직후 같은 큐인가?", left["queue"] is right["queue"])
    left["queue"].append("A-7702")
    print("분리된 오른쪽 큐", right["queue"], "공유 큐", base["queue"])
