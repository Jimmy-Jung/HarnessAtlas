"""JunyoungJung · 2026-12-16 · 교재의 조건을 바꿔도 지켜야 할 실습 결과."""
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

PRACTICE = Path(__file__).resolve().parents[1] / "book/practice/agent_loop"
sys.path.insert(0, str(PRACTICE))

import lab04_dispatch
from lab05_prefix import common, savings
from lab06_budget import remaining
from lab07_delegate import accept, accept_complete, investigate
from lab08_steer import can_send as current_draft
from lab09_events import Inbox
from lab10_adapter import request, via_adapter
from lab11_catalog import can_send as matches_delivery
from lab12_replay import replay
from lab13_approval import Change, decide
from lab14_patch import BASE, edit, verify
from lab15_retrieve import rank, retrieve
from lab16_desk import consult
from lab19_plan import gate
from lab20_delivery import assemble, delays, lookup
from shop import ORDERS, QUESTION, get_delivery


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

    def test_cache_savings_change_sign_between_two_and_three_hits(self):
        self.assertEqual(savings(10, 2), -630)
        self.assertEqual(savings(10, 3), 180)

    def test_same_order_still_needs_complete_evidence(self):
        key = "A-7731"
        original = investigate(key)
        self.assertTrue(accept_complete(key, original))
        self.assertFalse(accept_complete(key, investigate("A-7702")))
        self.assertFalse(accept_complete(key, {"order": key, "location": "대전 허브"}))
        for change in ({"source": ""}, {"source": "  "}, {"location": None}, {"state": "확인 필요"}):
            with self.subTest(change=change):
                report = original | change
                self.assertTrue(accept(key, report))
                self.assertFalse(accept_complete(key, report))

    def test_customer_correction_invalidates_old_draft(self):
        self.assertTrue(current_draft(1, 1))
        self.assertFalse(current_draft(1, 2))

    def test_late_poll_keeps_each_owner_and_suppresses_duplicates(self):
        inbox = Inbox()
        for owner in ("A", "B", "A"):
            inbox.schedule(5, owner, "사진")
        self.assertEqual(list(inbox.poll(4)), [])
        self.assertEqual(list(inbox.poll(7)), [(5, "A", "사진"), (5, "B", "사진")])
        self.assertEqual(list(inbox.poll(9)), [])

    def test_adapter_only_adds_missing_fields(self):
        original = request(QUESTION)
        for defaults in ({"system": "항상 짧게 답하기"}, {"max_tokens": 80}):
            body = via_adapter(QUESTION, defaults | {"messages": []})
            self.assertEqual(body, original | defaults)

    def test_delivery_text_agrees_with_status_and_date(self):
        moving, delivered = get_delivery("A-7731"), get_delivery("A-7702")
        self.assertTrue(matches_delivery(moving, "12월 17일 도착 예정"))
        self.assertFalse(matches_delivery(moving, "12월 16일 도착 예정"))
        self.assertFalse(matches_delivery(moving, "배송 완료"))
        self.assertTrue(matches_delivery(delivered, "배송 완료"))
        self.assertFalse(matches_delivery(delivered, "12월 17일 도착 예정"))

    def test_replay_cli_checks_supplied_record_only_once(self):
        events = json.loads((PRACTICE / "expected/step1-first-turn.json").read_text(encoding="utf-8"))
        events[1]["content"].clear()
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(PRACTICE / "lab12_replay.py"), "--stdin"],
            input=json.dumps(events), capture_output=True, encoding="utf-8", check=True,
        )
        self.assertEqual(result.stdout.splitlines(), ["불일치 ['toolu_01'] / []"])
        self.assertEqual(result.stderr, "")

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
        self.assertEqual(decide(approved, {approved.order}, 3, None), "승인 요청")
        self.assertEqual(gate("apply", approved, approved, latest=4), "다시 조회")

    def test_edit_requires_exactly_one_start_even_when_matches_overlap(self):
        for old in ("", "aa", "z"):
            with self.subTest(old=old), self.assertRaises(ValueError):
                edit("aaa", old, "X")
        self.assertFalse(verify(BASE))
        self.assertFalse(verify(BASE.replace("도착", "도착 예정")))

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

    def test_ranking_counts_exact_words_and_keeps_rejected_candidate_distinct(self):
        for query, score in [("배송 지연 보상", 2), ("택배가 늦었어요", 0), ("배송 보상", 1),
                             ("배송 지연", 2), ("배송 지연 보상은", 3)]:
            with self.subTest(query=query):
                actual, candidate = rank(query, "일반")
                self.assertEqual((actual, candidate[0]), (score, "D2"))
                self.assertEqual(retrieve(query, "일반"), candidate if score >= 2 else None)
        self.assertEqual(rank("배송 지연 보상", "해외"), (0, None))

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

    def test_no_order_asks_for_account_before_looking_up_policy(self):
        with patch.dict(ORDERS, clear=True), patch("lab16_desk.retrieve") as search:
            status, calls, answer = consult("일반")
            self.assertEqual((status, calls), ("review", 1))
            self.assertIn("계정", answer)
            self.assertNotIn("보상", answer)
            search.assert_not_called()

    def test_traces_distinguish_recovered_and_repeated_typos_at_same_limit(self):
        for habit, last_id, failed in [("typo", "A-7731", False), ("stubborn", "A-7713", True)]:
            with self.subTest(habit=habit):
                trace = []
                self.assertEqual(consult("일반", habit, 3, trace=trace), ("turn_limit", 3, None))
                self.assertEqual(len(trace), 3)
                for request_block, result in trace:
                    self.assertEqual(request_block["id"], result["tool_use_id"])
                last, result = trace[-1]
                self.assertEqual(last["input"]["order_id"], last_id)
                self.assertEqual(result.get("is_error", False), failed)

    def test_last_tool_call_still_needs_a_final_model_call(self):
        self.assertEqual(consult("일반", "typo", 3), ("turn_limit", 3, None))
        self.assertEqual(consult("일반", "typo", 4), consult("일반", "typo", 6))
        self.assertEqual(consult("일반", "cut_off"), ("max_tokens", 2, None))
        self.assertEqual(consult("일반", "stubborn", 3), ("turn_limit", 3, None))

    def test_incomplete_or_invalid_stream_never_starts_lookup(self):
        first = [("delta", '{"order_id":"A-')]
        complete = first + [("delta", '7731"}')]
        done = [("done", "")]
        with patch("lab20_delivery.dispatch") as dispatch:
            self.assertEqual(lookup(complete), "완료 대기")
            self.assertEqual(lookup(first + done), "JSON 오류")
            dispatch.assert_not_called()
            lookup(complete + done)
            dispatch.assert_called_once_with("get_delivery", {"order_id": "A-7731"})
        self.assertEqual(lookup(complete + done), "대전 허브")

    def test_retry_after_zero_and_partial_json(self):
        self.assertEqual(delays([(429, 0), (503, None), (200, None)]), (200, [0, 2]))
        self.assertEqual(delays([(503, None)] * 4), (503, [1, 2]))
        parts = [("delta", '{"order_id":"A-'), ("delta", '7731"}')]
        self.assertIsNone(assemble(parts))
        self.assertEqual(assemble(parts + [("done", "")]), {"order_id": "A-7731"})
