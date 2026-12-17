"""JunyoungJung · 2026-12-16 · 중복 문구를 정확히 한 곳에서만 고치기"""
BASE = "이동: 도착\n완료: 도착"


def edit(text, old, new):
    if not old or text.count(old) != 1:
        raise ValueError("일치 위치가 하나여야 합니다")
    return text.replace(old, new)


def verify(text):
    return text.splitlines() == ["이동: 도착 예정", "완료: 도착"]


if __name__ == "__main__":
    print("전체 변경 검사", verify(BASE.replace("도착", "도착 예정")))
    for old in ["도착", "이동: 도착", "지연: 도착"]:
        try:
            result = edit(BASE, old, "이동: 도착 예정")
            print(old, "→", result.splitlines(), "검사", verify(result))
        except ValueError as error:
            print(old, "→", error)
