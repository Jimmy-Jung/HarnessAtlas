"""JunyoungJung · 2026-12-16 · Atlas 원고에 들어가며와 배송 문의 실습을 연결한다."""
import json
import re
from pathlib import Path

from atlas import compile_book, reader_files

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
