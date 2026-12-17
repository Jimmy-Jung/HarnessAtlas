"""JunyoungJung · 2026-12-16 · Atlas 원고에 들어가며와 배송 문의 실습을 연결한다."""
import json
import re
from pathlib import Path

from atlas import compile_book, reader_files


def _check_basics(key, basics):
    def valid_text(value):
        return isinstance(value, str) and value.strip() and value.count("`") % 2 == 0

    if not isinstance(basics, dict):
        raise ValueError(f"{key}: 기초 지식을 항목별로 작성해 주세요.")
    for field in ("term", "definition", "why", "example", "caution", "question", "answer"):
        if not valid_text(basics.get(field)):
            raise ValueError(f"{key}: basics.{field} 내용과 백틱 짝을 확인해 주세요.")
    steps = basics.get("steps")
    if not isinstance(steps, list) or not steps or not all(map(valid_text, steps)):
        raise ValueError(f"{key}: basics.steps에 사례의 진행 순서를 문장 목록으로 적어 주세요.")


def build_site(root: Path) -> dict[str, bytes]:
    source = root / "book"
    book, assets = compile_book(source)
    catalog = json.loads((source / "lessons.json").read_text(encoding="utf-8"))["lessons"]
    ids = {section["id"] for section in book["sections"]}
    if missing := catalog.keys() - ids:
        raise ValueError(f"실습을 연결할 절이 없습니다. {sorted(missing)}")
    practice = source / "practice/agent_loop"
    lessons = {}
    for key, lesson in catalog.items():
        _check_basics(key, lesson.get("basics"))
        script, logs = lesson["script"], lesson["logs"]
        for name in [script, *logs]:
            if not re.fullmatch(r"[a-zA-Z0-9_-]+", name):
                raise ValueError(f"{key}: 잘못된 실습 파일명 {name!r}")
        lessons[key] = {
            "file": script + ".py", "question": lesson["question"],
            "basics": lesson["basics"],
            "code": (practice / f"{script}.py").read_text(encoding="utf-8"),
            "logs": {name: (practice / f"expected/{name}.txt").read_text(encoding="utf-8") for name in logs},
        }
    book["lessons"] = lessons
    web = root / "web"
    public = {name: (web / name).read_text(encoding="utf-8")
              for name in ("reader-extension.js", "lessons.js", "reader-extension.css", "NOTICE.txt")}
    site = reader_files(book, extensions=public) | assets
    for name in ("LICENSE", "LICENSE-CONTENT"):
        site[f"{name}.txt"] = (root / name).read_bytes()
    return site
