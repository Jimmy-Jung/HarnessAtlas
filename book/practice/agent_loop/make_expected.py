"""JunyoungJung · 2026-12-16 · 본문에 싣는 실행 결과 파일(expected/)을 다시 만든다.

실습 코드를 고친 뒤 실행한다: python make_expected.py
테스트는 이 파일의 build() 결과와 expected/ 폴더가 같은지 확인한다.
"""
import json
import subprocess
import sys
from pathlib import Path

import step1_loop
import step3_tool_errors
from lab12_replay import demo as replay_demo
from fake_model import make_model
from shop import QUESTION

HERE = Path(__file__).resolve().parent
EXPECTED = HERE / "expected"

# (실행할 파일, 가상 모델의 버릇, 저장할 이름)
PRINTED = [
    ("step0_single_call.py", None, "step0.txt"),
    ("step1_loop.py", None, "step1.txt"),
    ("step1_loop.py", "cut_off", "step1-cut_off.txt"),
    ("step2_stop_reason.py", "cut_off", "step2-cut_off.txt"),
    ("step3_tool_errors.py", "typo", "step3-typo.txt"),
    ("step3_tool_errors.py", "stubborn", "step3-stubborn.txt"),
    ("step4_turn_limit.py", "stubborn", "step4-stubborn.txt"),
]


def printed_by(script, habit):
    """독자가 터미널에서 실행했을 때 보는 출력을 그대로 받는다."""
    # -B: 실습 폴더에 __pycache__를 남기지 않는다. -X utf8: 운영체제와 관계없이 한글을 같은 방식으로 받는다.
    command = [sys.executable, "-B", "-X", "utf8", str(HERE / script)] + ([habit] if habit else [])
    process = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
    # 1.4절의 비교군은 도우미가 의도적으로 중단한다.
    stopped = (script, habit) == ("step3_tool_errors.py", "stubborn")
    if process.returncode != int(stopped) or (stopped and "실험을 멈췄습니다" not in process.stdout):
        raise RuntimeError(f"{script} {habit}: {process.stderr}")
    return process.stdout


def one_block_per_line(messages):
    """메시지 배열을 블록 하나가 한 줄이 되도록 JSON으로 적는다.

    요청 블록의 id와 결과 블록의 tool_use_id가 위아래로 놓여 짝을 견줘 보기 쉽다.
    """
    rows = []
    for message in messages:
        blocks = ",\n".join("    " + json.dumps(block, ensure_ascii=False) for block in message["content"])
        rows.append(f'  {{"role": "{message["role"]}", "content": [\n{blocks}\n  ]}}')
    return "[\n" + ",\n".join(rows) + "\n]\n"


def question():
    return [{"role": "user", "content": QUESTION}]


def build():
    """{파일 이름: 내용}을 만든다."""
    files = {name: printed_by(script, habit) for script, habit, name in PRINTED}

    # 첫 번째 왕복: 모델의 도구 요청과 하네스가 붙인 결과
    messages = question()
    step1_loop.run(messages, make_model())
    files["step1-first-turn.json"] = one_block_per_line(messages[1:3])

    # 틀린 주문 번호로 보낸 요청과 그 오류 결과
    messages = question()
    step3_tool_errors.run(messages, make_model("typo"))
    files["step3-error-result.json"] = one_block_per_line(messages[3:5])
    # 재생 실습은 위에서 만든 첫 왕복 기록을 읽는다. 빌드 서버에서는 스크립트를 실행하지 않는다.
    for script in sorted(HERE.glob("lab[0-9][0-9]_*.py")):
        if script.name == "lab12_replay.py":
            events = json.loads(files["step1-first-turn.json"])
            files[script.stem + ".txt"] = replay_demo(events) + "\n"
        else:
            files[script.stem + ".txt"] = printed_by(script.name, None)
    return files


if __name__ == "__main__":
    EXPECTED.mkdir(exist_ok=True)
    for name, content in build().items():
        (EXPECTED / name).write_text(content, encoding="utf-8")
        print(f"expected/{name}")
