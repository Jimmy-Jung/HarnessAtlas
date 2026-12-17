"""JunyoungJung · 2026-12-16 · 새 절의 서술 방식과 실습 연결은 독립적이다."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from harness_atlas.book import build_site

ROOT = Path(__file__).resolve().parents[1]


class SectionFormatTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for folder in ("book", "web"):
            shutil.copytree(ROOT / folder, self.root / folder)
        for name in ("LICENSE", "LICENSE-CONTENT"):
            shutil.copyfile(ROOT / name, self.root / name)
        chapter = next((self.root / "book/content").rglob("01-*.md")).parent
        self.extra = chapter / "05-extra.md"

    def publish(self, body):
        self.extra.write_text(body, encoding="utf-8")
        site = build_site(self.root)
        data = json.loads(site["book-data.js"].decode().removeprefix("export const book = "))
        self.assertNotIn("extra", data["lessons"])
        return next(s["html"] for s in data["sections"] if s["id"] == "extra")

    def test_prose_without_activity(self):
        html = self.publish("호출을 마쳤다.\n\n## 재시도 비용\n\n기록을 읽는다.")
        self.assertIn("<h2>재시도 비용</h2>", html)
        self.assertNotIn("atlas-quiz", html)
        self.assertNotIn("atlas-experiment", html)

    def test_preserves_order_and_repeated_blocks(self):
        experiment = ":::experiment\ntitle: 기록 비교\nitems: [[처음, 하나], [다음, 둘]]\n:::\n\n"
        html = self.publish(experiment + "```python\nprint(1)\n```\n\n" * 5 + experiment + "끝.")
        self.assertEqual(html.count("<pre>"), 5)
        self.assertLess(html.index("기록 비교"), html.index("<pre>"))
        self.assertGreater(html.rindex("기록 비교"), html.rindex("<pre>"))
        self.assertTrue(html.rstrip().endswith("<p>끝.</p>"))

    def test_incomplete_foundation_points_to_lesson_and_field(self):
        path = self.root / "book/lessons.json"
        catalog = json.loads(path.read_text(encoding="utf-8"))
        entry = catalog["lessons"]["agent-loop"]["basics"]
        for field, bad in [("answer", "  "), ("steps", []), ("definition", "닫히지 않은 `코드")]:
            with self.subTest(field=field):
                original = entry[field]
                entry[field] = bad
                path.write_text(json.dumps(catalog, ensure_ascii=False), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, rf"agent-loop: basics\.{field}"):
                    build_site(self.root)
                entry[field] = original

    def test_missing_targets_are_still_rejected(self):
        for body in ("[없는 절](#book/missing)", ":::code\nfile: practice/missing.py\n:::"):
            with self.subTest(body=body), self.assertRaisesRegex(ValueError, "missing"):
                self.publish(body)
