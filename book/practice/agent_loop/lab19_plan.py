"""JunyoungJung · 2026-12-16 · 모드 전환 뒤 남은 승인 범위 확인"""
from lab13_approval import Change, decide


def gate(mode, proposal, consent):
    if mode != "apply":
        return "조회만 허용"
    return decide(proposal, {"A-7731"}, 3, consent)


if __name__ == "__main__":
    plan = Change("A-7731", "보관함", 3)
    changed = Change("A-7731", "경비실", 3)
    for mode, action in [("plan", plan), ("apply", plan), ("apply", changed)]:
        print(mode, action.destination, "→", gate(mode, action, plan))
