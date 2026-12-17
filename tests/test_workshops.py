"""JunyoungJung · 2026-12-16 · 교재의 조건을 바꿔도 지켜야 할 실습 결과."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

PRACTICE = Path(__file__).resolve().parents[1] / "book/practice/agent_loop"
sys.path.insert(0, str(PRACTICE))

import lab04_dispatch
from lab05_prefix import common
from lab06_budget import remaining
from lab09_events import Inbox
from lab12_replay import replay
from lab13_approval import Change, decide
from lab14_patch import BASE, edit, verify
from lab15_retrieve import retrieve
from lab16_desk import consult
from lab19_plan import gate
from lab20_delivery import assemble, delays


class WorkshopTest(unittest.TestCase):
    def test_ambiguous_orders_do_not_start_delivery_lookup(self):
        with patch.object(lab04_dispatch, "dispatch") as dispatch:
            self.assertIn("확인", lab04_dispatch.resolve([]))
            self.assertEqual(lab04_dispatch.resolve([{}, {}]), "주문일을 골라 주세요")
            dispatch.assert_not_called()

    def test_prefix_and_window_are_separate(self):
        fixed = [("규칙", 600), ("도구", 300)]
        self.assertEqual(common(fixed + [("A", 10)], fixed + [("B", 10)]), 900)
        self.assertEqual(common([("A", 10)] + fixed, [("B", 10)] + fixed), 0)
        self.assertEqual(remaining([480, 240], 1), -240)
        self.assertEqual(remaining([60, 60], 3), 0)

    def test_late_poll_keeps_each_owner_and_suppresses_duplicates(self):
        inbox = Inbox()
        for owner in ("A", "B", "A"):
            inbox.schedule(5, owner, "사진")
        self.assertEqual(list(inbox.poll(4)), [])
        self.assertEqual(list(inbox.poll(7)), [(5, "A", "사진"), (5, "B", "사진")])
        self.assertEqual(list(inbox.poll(9)), [])

    def test_replay_rejects_duplicate_results_even_with_identical_ids(self):
        events = json.loads((PRACTICE / "expected/step1-first-turn.json").read_text(encoding="utf-8"))
        self.assertEqual(replay(events), "get_delivery")
        events[1]["content"] *= 2
        self.assertIn("불일치", replay(events))

    def test_consent_is_limited_to_the_exact_change(self):
        approved = Change("A-7731", "보관함", 3)
        self.assertEqual(gate("plan", approved, approved), "조회만 허용")
        self.assertEqual(gate("apply", approved, approved), "실행 가능")
        self.assertEqual(gate("apply", Change("A-7731", "문 앞", 3), approved), "승인 요청")
        self.assertEqual(decide(approved, set(), 3, approved), "거부")
        self.assertEqual(decide(approved, {approved.order}, 4, approved), "다시 조회")

    def test_unique_match_does_not_make_an_edit_safe_to_repeat(self):
        args = ("이동: 도착", "이동: 도착 예정")
        once = edit(BASE, *args)
        self.assertTrue(verify(once))
        self.assertFalse(verify(edit(once, *args)))

    def test_policy_must_be_current_applicable_and_relevant(self):
        self.assertEqual(retrieve("배송 지연 보상", "일반")[0], "D2")
        self.assertEqual(retrieve("배송 지연", "일반")[0], "D2")
        self.assertIsNone(retrieve("배송 보상", "일반"))
        self.assertIsNone(retrieve("택배가 늦었어요", "일반"))
        self.assertIsNone(retrieve("배송", "일반"))
        self.assertIsNone(retrieve("배송 지연 보상", "해외"))

    def test_service_changes_policy_while_typo_changes_call_count(self):
        for service, source in [("일반", "D2"), ("특급", "D3")]:
            for habit, calls in [(None, 2), ("typo", 3)]:
                with self.subTest(service=service, habit=habit):
                    reason, count, reply = consult(service, habit)
                    self.assertEqual((reason, count), ("end_turn", calls))
                    self.assertIn("대전 허브", reply)
                    self.assertIn(f"[{source}]", reply)

    def test_no_policy_preserves_location_without_a_made_up_reference(self):
        reason, calls, reply = consult("해외")
        self.assertEqual((reason, calls), ("review", 2))
        self.assertIn("대전 허브", reply)
        self.assertNotIn("[D", reply)

    def test_last_tool_call_still_needs_a_final_model_call(self):
        self.assertEqual(consult("일반", "typo", 3), ("turn_limit", 3, None))
        self.assertEqual(consult("일반", "typo", 4), consult("일반", "typo", 6))
        self.assertEqual(consult("일반", "cut_off"), ("max_tokens", 2, None))
        self.assertEqual(consult("일반", "stubborn", 3), ("turn_limit", 3, None))

    def test_retry_after_zero_and_partial_json(self):
        self.assertEqual(delays([(429, 0), (503, None), (200, None)]), (200, [0, 2]))
        self.assertEqual(delays([(503, None)] * 4), (503, [1, 2]))
        parts = [("delta", '{"order_id":"A-'), ("delta", '7731"}')]
        self.assertIsNone(assemble(parts))
        self.assertEqual(assemble(parts + [("done", "")]), {"order_id": "A-7731"})
