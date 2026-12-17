"""JunyoungJung · 2026-12-16 · 중복 문구를 정확히 한 곳에서만 고치기"""
BASE = "이동: 도착\n완료: 도착"


def edit(text, old, new):
    first = text.find(old)
    if not old or first == -1 or first != text.rfind(old):
        raise ValueError("일치 위치가 하나여야 합니다")
    return text.replace(old, new)


def verify(text):
    return text.splitlines() == ["이동: 도착 예정", "완료: 도착"]


if __name__ == "__main__":
    all_rows = BASE.replace("도착", "도착 예정")
    target = edit(BASE, "이동: 도착", "이동: 도착 예정")
    for label, value in [("원본", BASE), ("전체 변경", all_rows), ("이동만 변경", target)]:
        print(label, "검사", verify(value), value.splitlines())

    for source, old in [(BASE, "도착"), (BASE, "지연: 도착"), ("aaa", "aa")]:
        try:
            edit(source, old, "X")
        except ValueError as error:
            print(old, "→", error)
