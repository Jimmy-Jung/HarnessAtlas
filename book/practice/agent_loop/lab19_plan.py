"""JunyoungJung · 2026-12-16 · 모드 전환 뒤 남은 승인 범위 확인"""
from lab13_approval import Change, decide


def gate(mode, proposal, consent, latest=3):
    if mode != "apply":
        return "조회만 허용"
    return decide(proposal, {"A-7731"}, latest, consent)


if __name__ == "__main__":
    plan = Change("A-7731", "보관함", 3)
    changed = Change("A-7731", "경비실", 3)
    for mode, action, latest in [
        ("plan", plan, 3),
        ("apply", plan, 3),
        ("apply", changed, 3),
        ("apply", plan, 4),
    ]:
        print(mode, action.destination, "현재 버전", latest, "→", gate(mode, action, plan, latest))
