"""JunyoungJung · 2026-12-16 · 지원 기능과 판단 비용을 보고 모델 고르기"""
PROFILES = {"small": {"text"}, "large": {"text", "image", "tools"}}


def select(required, high_impact=False):
    for model, features in PROFILES.items():
        if high_impact and model == "small":
            continue
        if required <= features:
            return model
    return "사람에게 전달"


if __name__ == "__main__":
    for feature, impact in [("text", False), ("text", True), ("image", False), ("audio", False)]:
        print(feature, "중요", impact, "→", select({feature}, impact))

    # 같은 문장 정리 열 건을 두 경로에 맡겼을 때의 가상 비용이다.
    total = 10
    print(f"처음부터 큰 모델 {total * 4}점")
    for retries in (7, 8):
        print(f"작은 모델부터 시작해 {retries}건 재처리 {total + retries * 4}점")
