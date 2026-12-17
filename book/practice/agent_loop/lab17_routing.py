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
