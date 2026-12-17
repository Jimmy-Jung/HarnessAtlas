"""JunyoungJung · 2026-12-16 · 같은 앞부분을 얼마나 다시 쓸 수 있을까"""
from itertools import takewhile


def common(old, new):
    matching = takewhile(lambda pair: pair[0] == pair[1], zip(old, new))
    return sum(size for (_, size), _ in matching)


if __name__ == "__main__":
    fixed = [("상담 규칙", 600), ("도구 설명", 300)]
    clock = [("09시", 10)]
    later = [("10시", 10)]
    for label, before, after in [
        ("시각 먼저", clock + fixed, later + fixed),
        ("시각 나중", fixed + clock, fixed + later),
        ("끝에 추가", fixed + clock, fixed + clock + later),
    ]:
        reused = common(before, after)
        total = sum(size for _, size in after)
        print(label, "전체", total, "공통", reused, "새 계산", total - reused)
