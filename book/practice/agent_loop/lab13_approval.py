"""JunyoungJung · 2026-12-16 · 승인한 변경과 실제 적용할 변경 대조"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Change:
    order: str
    destination: str
    version: int


def decide(change, owned, latest, approved):
    if change.order not in owned:
        return "거부"
    if change.version != latest:
        return "다시 조회"
    if change != approved:
        return "승인 요청"
    return "실행 가능"


if __name__ == "__main__":
    consent = Change("A-7731", "보관함", 3)
    for proposal in [Change("A-7702", "문 앞", 3), Change("A-7731", "보관함", 2),
                     Change("A-7731", "경비실", 3), consent]:
        print(proposal, decide(proposal, {"A-7731"}, 3, consent))
