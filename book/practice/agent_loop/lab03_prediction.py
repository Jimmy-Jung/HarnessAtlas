"""JunyoungJung · 2026-12-16 · 문장 후보의 점수와 주문별 근거 비교"""
from collections import Counter

from shop import get_delivery


def choose(samples):
    counts = Counter(samples)
    return counts.most_common(1)[0]


if __name__ == "__main__":
    samples = ["문 앞"] * 7 + ["대전 허브"] * 3
    guess, votes = choose(samples)
    print("예시 빈도", guess, votes, "/", len(samples))
    for key in ["A-7702", "A-7731", "A-7713"]:
        try:
            actual = get_delivery(key)["location"]
            print(key, "조회", actual, "후보 일치", guess == actual)
        except KeyError:
            print(key, "주문 번호 재확인")
