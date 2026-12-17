"""JunyoungJung · 2026-12-16 · 1장 본문이 말하는 실행 결과가 실습 코드의 실제 결과와 같은지 확인한다."""
import sys
import unittest
from pathlib import Path

PRACTICE = Path(__file__).resolve().parents[1] / "practice" / "agent_loop"
sys.path.insert(0, str(PRACTICE))

import make_expected  # noqa: E402
import step0_single_call  # noqa: E402
import step1_loop  # noqa: E402
import step2_stop_reason  # noqa: E402
import step3_tool_errors  # noqa: E402
import step4_turn_limit  # noqa: E402
from fake_model import make_model, reply, text, tool_use  # noqa: E402
from shop import QUESTION  # noqa: E402
from show import CALL_CAP, with_request_log  # noqa: E402

FULL_ANSWER = "기계식 키보드는 지금 대전 허브에 있고, 12월 17일에 도착할 예정입니다."


def question():
    return [{"role": "user", "content": QUESTION}]


def counted(call_model):
    """모델 호출 횟수를 calls 리스트의 길이로 셀 수 있게 감싼다."""
    calls = []

    def counting(messages, tools):
        calls.append(len(messages))
        return call_model(messages, tools)

    return counting, calls


def unanswered_tool_requests(messages):
    """결과를 받지 못한 도구 요청의 id를 모은다. 비어 있어야 다음 요청을 보낼 수 있다."""
    waiting = set()
    for message in messages:
        if isinstance(message["content"], str):
            continue
        for block in message["content"]:
            if block["type"] == "tool_use":
                waiting.add(block["id"])
            elif block["type"] == "tool_result":
                waiting.discard(block["tool_use_id"])
    return waiting


class ExpectedFilesTest(unittest.TestCase):
    """본문에 실은 실행 결과 파일이 지금 코드의 결과와 같은지 확인한다."""

    def test_expected_folder_is_what_make_expected_builds(self):
        built = make_expected.build()
        on_disk = {path.name: path.read_text(encoding="utf-8") for path in make_expected.EXPECTED.iterdir()}
        self.assertEqual(sorted(on_disk), sorted(built))
        for name, content in built.items():
            with self.subTest(name=name):
                self.assertEqual(on_disk[name], content)


class SingleCallTest(unittest.TestCase):
    def test_one_call_stops_at_the_tool_request(self):
        messages = question()
        self.assertEqual(step0_single_call.run(messages, make_model()), "tool_use")
        self.assertEqual(len(messages), 2)


class LoopTest(unittest.TestCase):
    def test_loop_answers_after_three_calls(self):
        messages = question()
        model, calls = counted(make_model())
        self.assertEqual(step1_loop.run(messages, model), FULL_ANSWER)
        self.assertEqual(calls, [1, 3, 5])
        self.assertEqual([message["role"] for message in messages], ["user", "assistant"] * 3)

    def test_results_of_one_response_go_into_one_user_message(self):
        def two_requests_at_once(messages, tools):
            if len(messages) == 1:
                return reply(
                    "tool_use",
                    tool_use(1, "find_orders", {"keyword": "키보드"}),
                    tool_use(2, "find_orders", {"keyword": "마우스"}),
                )
            return reply("end_turn", text("두 주문을 모두 찾았습니다."))

        messages = question()
        step1_loop.run(messages, two_requests_at_once)
        results = messages[2]["content"]
        self.assertEqual(len(messages), 4)
        self.assertEqual([block["tool_use_id"] for block in results], ["toolu_01", "toolu_02"])

    def test_without_tool_results_the_model_asks_for_the_same_tool_forever(self):
        """1절 확인 문제: run의 마지막 줄(도구 결과를 붙이는 줄)을 지웠을 때."""
        messages = question()
        model = make_model()
        for _ in range(5):
            response = model(messages, None)
            messages.append({"role": "assistant", "content": response["content"]})
        requested = [message["content"][-1]["name"] for message in messages[1:]]
        self.assertEqual(requested, ["find_orders"] * 5)

    def test_loop_hands_over_an_answer_whatever_the_reason_is(self):
        """1.2절 그림의 '그 밖의 값' 줄: 앞 절의 run은 모르는 사유도 답으로 전달한다."""
        def refusing(messages, tools):
            return reply("refusal", text("도와드릴 수 없습니다."))

        self.assertEqual(step1_loop.run(question(), refusing), "도와드릴 수 없습니다.")

    def test_loop_hands_over_a_cut_off_answer_as_if_it_were_complete(self):
        answer = step1_loop.run(question(), make_model("cut_off"))
        self.assertEqual(answer, "기계식 키보드는 지금 대전 허브에 있고, 도착 예정일은")


class StopReasonTest(unittest.TestCase):
    def test_complete_answer_is_returned_with_end_turn(self):
        self.assertEqual(step2_stop_reason.run(question(), make_model()), ("end_turn", FULL_ANSWER))

    def test_natural_end_can_have_no_text(self):
        result = step2_stop_reason.run(question(), lambda messages, tools: reply("end_turn"))
        self.assertEqual(result, ("end_turn", ""))

    def test_cut_off_answer_is_not_sent(self):
        self.assertEqual(step2_stop_reason.run(question(), make_model("cut_off")), ("max_tokens", None))

    def test_unknown_reason_is_not_treated_as_complete(self):
        def refusing(messages, tools):
            return reply("refusal", text("도와드릴 수 없습니다."))

        self.assertEqual(step2_stop_reason.run(question(), refusing), ("refusal", None))

    def test_tool_failure_still_crashes_the_harness(self):
        with self.assertRaises(KeyError):
            step2_stop_reason.run(question(), make_model("typo"))


class ToolErrorTest(unittest.TestCase):
    def test_model_recovers_from_a_wrong_order_id_with_one_more_call(self):
        messages = question()
        model, calls = counted(make_model("typo"))
        self.assertEqual(step3_tool_errors.run(messages, model), ("end_turn", FULL_ANSWER))
        self.assertEqual(len(calls), 4)
        self.assertEqual(
            messages[4]["content"],
            [{"type": "tool_result", "tool_use_id": "toolu_02", "content": "KeyError: 'A-7713'", "is_error": True}],
        )

    def test_successful_result_has_no_error_mark(self):
        result = step3_tool_errors.run_tool(tool_use(1, "get_delivery", {"order_id": "A-7702"}))
        self.assertNotIn("is_error", result)

    def test_failed_request_still_gets_its_own_result_block(self):
        """3절 확인 문제: 한 응답의 요청 둘 중 하나만 실패했을 때."""
        content = [
            tool_use(1, "get_delivery", {"order_id": "A-0000"}),
            tool_use(2, "get_delivery", {"order_id": "A-7702"}),
        ]
        first, second = step3_tool_errors.run_tools(content)
        self.assertEqual((first["tool_use_id"], first.get("is_error")), ("toolu_01", True))
        self.assertEqual((second["tool_use_id"], second.get("is_error")), ("toolu_02", None))

    def test_unknown_tool_and_wrong_input_become_error_results(self):
        unknown = step3_tool_errors.run_tool(tool_use(1, "cancel_order", {"order_id": "A-7731"}))
        wrong_input = step3_tool_errors.run_tool(tool_use(2, "get_delivery", {"order": "A-7731"}))
        self.assertEqual(unknown["content"], "KeyError: 'cancel_order'")
        self.assertTrue(unknown["is_error"])
        self.assertTrue(wrong_input["content"].startswith("TypeError: "))
        self.assertTrue(wrong_input["is_error"])


class TurnLimitTest(unittest.TestCase):
    def test_default_limit_stops_a_model_that_repeats_the_same_request(self):
        messages = question()
        model, calls = counted(make_model("stubborn"))
        self.assertEqual(step4_turn_limit.run(messages, model), ("turn_limit", None))
        self.assertEqual(len(calls), step4_turn_limit.MAX_TURNS)
        self.assertEqual(unanswered_tool_requests(messages), set())

    def test_each_repeated_request_adds_the_same_amount_to_the_array(self):
        """4절 실패 재현: 두 번째 호출부터 호출마다 메시지 2개, 267자가 늘어난다."""
        log = []
        model = with_request_log(make_model("stubborn"), log)
        step4_turn_limit.run(question(), model, max_turns=CALL_CAP)
        growth = {(count - before_count, size - before_size) for (before_count, before_size), (count, size) in zip(log[1:], log[2:])}
        self.assertEqual(growth, {(2, 267)})

    def test_limit_choices_described_in_the_experiment(self):
        cases = [
            (None, 2, "turn_limit"),
            (None, 3, "end_turn"),
            ("typo", 3, "turn_limit"),
            ("typo", 4, "end_turn"),
            (None, 6, "end_turn"),
            ("typo", 6, "end_turn"),
            ("stubborn", 6, "turn_limit"),
            ("stubborn", 20, "turn_limit"),
        ]
        for habit, max_turns, expected in cases:
            with self.subTest(habit=habit, max_turns=max_turns):
                stop_reason, _ = step4_turn_limit.run(question(), make_model(habit), max_turns=max_turns)
                self.assertEqual(stop_reason, expected)


if __name__ == "__main__":
    unittest.main()
