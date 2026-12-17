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


def accept_complete(key, report):
    if not accept(key, report) or report.get("state") == "확인 필요":
        return False
    values = (report["location"], report["source"])
    return all(isinstance(value, str) and value.strip() for value in values)


if __name__ == "__main__":
    parent = ["A-7731 위치 조사"]
    for key in ["A-7702", "A-7713", "A-7731"]:
        report = investigate(key)
        ok = accept("A-7731", report)
        print("보고", report, "채택", ok)
        if ok:
            parent.append(report)
    print("부모 기록", len(parent), "개")

    # 같은 주문에서 한 가지씩만 바꿔 검사 범위를 확인한다.
    original = investigate("A-7731")
    missing = original.copy()
    del missing["source"]
    for label, variant in [
        ("원본", original),
        ("출처 누락", missing),
        ("빈 출처", dict(original, source="")),
        ("확인 필요 상태 추가", dict(original, state="확인 필요")),
    ]:
        print(label, "→ 기본", accept("A-7731", variant), "보강", accept_complete("A-7731", variant))
