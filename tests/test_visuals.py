"""JunyoungJung · 2026-12-16 · 그림 블록과 본문에 적은 숫자가 실습 코드의 실행 결과와 같은지 확인한다."""
import re
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
EXPECTED = ROOT / "practice" / "agent_loop" / "expected"
sys.path.insert(0, str(ROOT / "practice" / "agent_loop"))

import step4_turn_limit  # noqa: E402
from lab15_retrieve import rank, retrieve  # noqa: E402


def section(filename):
    return next(CONTENT.rglob(filename)).read_text(encoding="utf-8")


def request_log(name):
    """실행 결과 파일에서 호출마다 보낸 (메시지 수, 글자 수)를 읽는다."""
    text = (EXPECTED / name).read_text(encoding="utf-8")
    return [(int(count), int(size)) for count, size in re.findall(r"호출 \d+: 메시지 (\d+)개 · (\d+)자", text)]


def chart_items(text, title):
    """제목이 title인 chart 블록의 [이름, 숫자] 항목을 읽는다."""
    block = text.split(f":::chart\ntitle: {title}\n")[1].split("\n:::")[0]
    return [(label, int(value)) for label, value in re.findall(r'- \["([^"]+)", (\d+)\]', block)]


class VisualTest(unittest.TestCase):
    def test_loop_chart_shows_what_each_call_sent(self):
        text = section("01-한-번-호출에서-반복으로.md")
        log = request_log("step1.txt")
        expected = [(f"호출 {number} · 메시지 {count}개", size) for number, (count, size) in enumerate(log, 1)]
        self.assertEqual(chart_items(text, "호출할 때마다 보내는 배열은 얼마나 커질까?"), expected)

    def test_loop_experiment_matches_the_delivery_question(self):
        text = section("01-한-번-호출에서-반복으로.md")
        log = request_log("step1.txt")
        # 배송 문의는 도구를 두 번 쓴다.
        self.assertIn(
            f'["2번", "모델을 {len(log)}번 호출한다. 배송 문의가 이 경우다. 마지막 호출에는 메시지 {log[-1][0]}개를 보낸다."]',
            text,
        )

    def test_error_comparison_shows_the_cost_of_one_mistake(self):
        text = section("03-도구-오류-돌려주기.md")
        for label, name in [("실수가 없을 때", "step1.txt"), ("번호를 한 번 틀렸을 때", "step3-typo.txt")]:
            log = request_log(name)
            self.assertIn(f'["{label}", "모델 호출 {len(log)}번 · 마지막 호출 {log[-1][1]}자"]', text)

    def test_limit_chart_shows_every_call_of_the_endless_run(self):
        text = section("04-실행-한도.md")
        log = request_log("step3-stubborn.txt")
        expected = [(f"호출 {number}", size) for number, (_, size) in enumerate(log, 1)]
        self.assertEqual(chart_items(text, "한도가 없으면 배열은 어디까지 자랄까?"), expected)

        growth = {later[1] - earlier[1] for earlier, later in zip(log[1:], log[2:])}
        self.assertEqual(len(growth), 1)
        self.assertIn(f"메시지가 2개, 배열이 {growth.pop()}자씩 커졌다", text)

    def test_ranking_feedback_matches_the_search_program(self):
        text = section("02-가장-비슷한-문서가-어제-폐기됐다.md")
        block = text.split(":::experiment\n", 1)[1].split("\n:::", 1)[0]
        choices = yaml.safe_load(block)["items"]
        self.assertIn("배송 보상", [query for query, _ in choices])
        for query, answer in choices:
            with self.subTest(query=query):
                score, _ = rank(query, "일반")
                selected = retrieve(query, "일반")
                self.assertEqual(re.findall(r"(\d+)점", answer), [str(score)])
                self.assertIn(selected[0] if selected else "None", answer)

    def test_limit_section_states_the_default_limit(self):
        text = section("04-실행-한도.md")
        self.assertIn(f"기본 한도는 {step4_turn_limit.MAX_TURNS}이다", text)
        self.assertEqual(len(request_log("step4-stubborn.txt")), step4_turn_limit.MAX_TURNS)


if __name__ == "__main__":
    unittest.main()
