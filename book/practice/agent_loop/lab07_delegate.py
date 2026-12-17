"""JunyoungJung · 2026-12-16 · 조사 기록과 부모에게 돌려줄 보고서 분리"""
from shop import DELIVERIES


def investigate(key):
    private = [("조회", key)]
    row = DELIVERIES.get(key)
    if row is None:
        return {"order": key, "state": "확인 필요"}
    private.extend(row.items())
    return {"order": key, "location": row["location"], "source": "배송표"}


def accept(key, report):
    return report["order"] == key and "location" in report and "source" in report


if __name__ == "__main__":
    parent = ["A-7731 위치 조사"]
    for key in ["A-7702", "A-7713", "A-7731"]:
        report = investigate(key)
        ok = accept("A-7731", report)
        print("보고", report, "채택", ok)
        if ok:
            parent.append(report)
    print("부모 기록", len(parent), "개")
