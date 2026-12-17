"""JunyoungJung · 2026-12-16 · 기본 미리보기와 정적 빌드가 같은 교재를 내보내는지 확인한다."""
import json
import re
import unittest
from pathlib import Path

from atlas import build_site
from atlas.cli import source_snapshot

ROOT = Path(__file__).resolve().parents[1]


class PublisherTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = build_site(ROOT)
        data = cls.site["book-data.js"].decode().removeprefix("export const book = ")
        cls.book = json.loads(data)

    def test_intro_is_outside_numbered_sections(self):
        self.assertTrue(self.book["intro"]["html"].startswith("<blockquote>"))
        self.assertNotIn("JunyoungJung", self.book["intro"]["html"])
        self.assertEqual(self.book["id"], "harness-atlas")
        sections = self.book["sections"]
        self.assertNotIn("intro", [section["id"] for section in sections])
        self.assertEqual((sections[0]["id"], sections[0]["label"]), ("agent-loop", "1.1"))

    def test_lessons_use_the_same_sources_as_the_reader(self):
        practice = ROOT / "practice/agent_loop"
        for section in self.book["sections"]:
            if section["id"] not in self.book["lessons"]:
                continue
            with self.subTest(section=section["id"]):
                lesson = self.book["lessons"][section["id"]]
                self.assertEqual(lesson["code"], (practice / lesson["file"]).read_text(encoding="utf-8"))
                self.assertTrue(lesson["logs"])
                for key, log in lesson["logs"].items():
                    expected = practice / "expected" / f"{key}.txt"
                    self.assertEqual(log, expected.read_text(encoding="utf-8"))

    def test_foundations_preserve_the_worked_examples_and_answers(self):
        source = json.loads((ROOT / "book/lessons.json").read_text(encoding="utf-8"))["lessons"]
        for key, lesson in self.book["lessons"].items():
            with self.subTest(lesson=key):
                basic = lesson["basics"]
                self.assertEqual(basic, source[key]["basics"])
                self.assertGreaterEqual(len(basic["steps"]), 2)
                self.assertNotEqual(basic["question"], lesson["question"])
                self.assertNotEqual(basic["answer"], basic["definition"])

    def test_page_and_module_dependencies_are_in_the_build(self):
        index = self.site["index.html"].decode()
        self.assertNotIn("{{", index)
        self.assertIn("reader.js?v=", index)
        self.assertIn("lessons.js?v=", self.site["reader-extension.js"].decode())
        for name, data in self.site.items():
            if name.endswith((".html", ".js", ".css")) and name != "book-data.js":
                for link in re.findall(r"""(?:src="|href="|from '\./|@import '\./)([\w.-]+\.(?:js|css|svg))""", data.decode()):
                    self.assertIn(link, self.site, name)

    def test_site_includes_software_and_content_licenses(self):
        for name in ("LICENSE", "LICENSE-CONTENT"):
            self.assertEqual(self.site[f"{name}.txt"], (ROOT / name).read_bytes())
        self.assertIn("CC BY 4.0", self.site["NOTICE.txt"].decode())

    def test_dev_server_watches_sources(self):
        watched = source_snapshot(ROOT)
        for path in ("book/intro.md", "book/atlas.yaml", "book/practice/agent_loop/step1_loop.py",
                     "web/reader-extension.css", "web/lessons.js", "web/reader-extension.js"):
            self.assertIn(ROOT / path, watched)
