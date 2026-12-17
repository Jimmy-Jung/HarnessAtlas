<!-- JunyoungJung · 2026-12-16 -->

# Harness Atlas

**[온라인 교재 읽기](https://jimmy-jung.github.io/HarnessAtlas/)** · [정식 릴리스](https://github.com/Jimmy-Jung/HarnessAtlas/releases/latest) · [실습 실행하기](#실습-실행하기)

“지난주에 주문한 키보드는 어디쯤인가요?” 이 질문을 처리하는 코드를 한 단계씩 만듭니다. 첫 프로그램은 주문을 찾아보겠다고 말하고 멈춥니다. 16장에서는 주문을 조회하고 배송 등급에 맞는 규정을 찾아, 확인한 사실과 아직 답할 수 없는 내용을 구분합니다.

[들어가며](book/intro.md)부터 읽거나 [종합 프로젝트](book/practice/agent_loop/lab16_desk.py)를 먼저 실행해 보세요. **5부 20장 37절**로 구성했습니다. 1장부터 16장까지는 상담 프로그램을 만들고, 부록 네 장에서 모델을 바꾸거나 작업이 겹치거나 통신이 끊기는 경우를 다룹니다.

실습에는 API 키가 필요 없습니다. 가상 모델과 가상 쇼핑몰, 고정된 응답 기록으로 같은 상황을 반복합니다. 요금과 배송 규정은 계산 예시이며 실제 주문을 변경하거나 보상금을 지급하지 않습니다.

## 전체 목차

### 1부 하네스의 뼈대

| 장 | 본문 | Python 실습 |
|---|---|---|
| 1. 에이전트 반복문 | [한 번 호출에서 반복으로](book/content/01-하네스의-뼈대/01-에이전트-반복문/01-한-번-호출에서-반복으로.md) · [종료 사유](book/content/01-하네스의-뼈대/01-에이전트-반복문/02-종료-사유.md) · [도구 오류 돌려주기](book/content/01-하네스의-뼈대/01-에이전트-반복문/03-도구-오류-돌려주기.md) · [실행 한도](book/content/01-하네스의-뼈대/01-에이전트-반복문/04-실행-한도.md) | [`step1_loop.py`](book/practice/agent_loop/step1_loop.py) · [`step2_stop_reason.py`](book/practice/agent_loop/step2_stop_reason.py) · [`step3_tool_errors.py`](book/practice/agent_loop/step3_tool_errors.py) · [`step4_turn_limit.py`](book/practice/agent_loop/step4_turn_limit.py) |
| 2. 대화와 메시지 | [모델이 받는 한 통의 요청](book/content/01-하네스의-뼈대/02-대화와-메시지/01-모델이-받는-한-통의-요청.md) · [그럼 언제 와요](book/content/01-하네스의-뼈대/02-대화와-메시지/02-그럼-언제-와요.md) | [`lab02_session.py`](book/practice/agent_loop/lab02_session.py) |
| 3. 모델의 판단 | [그럴듯한 위치와 실제 위치](book/content/01-하네스의-뼈대/03-모델의-판단/01-그럴듯한-위치와-실제-위치.md) · [모델이 배운 일과 지금 확인할 일](book/content/01-하네스의-뼈대/03-모델의-판단/02-모델이-배운-일과-지금-확인할-일.md) | [`lab03_prediction.py`](book/practice/agent_loop/lab03_prediction.py) |
| 4. 도구의 계약 | [도구 설명에서 함수 호출까지](book/content/01-하네스의-뼈대/04-도구의-계약/01-도구-설명에서-함수-호출까지.md) · [고객에게 되묻는 순간](book/content/01-하네스의-뼈대/04-도구의-계약/02-고객에게-되묻는-순간.md) | [`lab04_dispatch.py`](book/practice/agent_loop/lab04_dispatch.py) |
| 5. 프롬프트 캐시 | [매번 바뀌는 한 줄](book/content/01-하네스의-뼈대/05-프롬프트-캐시/01-매번-바뀌는-한-줄.md) · [호출 한 번의 비용을 읽는 법](book/content/01-하네스의-뼈대/05-프롬프트-캐시/02-호출-한-번의-비용을-읽는-법.md) | [`lab05_prefix.py`](book/practice/agent_loop/lab05_prefix.py) |

### 2부 길어지는 작업

| 장 | 본문 | Python 실습 |
|---|---|---|
| 6. 컨텍스트 예산 | [답변 자리를 먼저 비우기](book/content/02-길어지는-작업/06-컨텍스트-예산/01-답변-자리를-먼저-비우기.md) · [요약에서 사라지면 안 되는 것](book/content/02-길어지는-작업/06-컨텍스트-예산/02-요약에서-사라지면-안-되는-것.md) | [`lab06_budget.py`](book/practice/agent_loop/lab06_budget.py) |
| 7. 서브 에이전트 | [조사만 따로 맡기는 이유](book/content/02-길어지는-작업/07-서브-에이전트/01-조사만-따로-맡기는-이유.md) · [맞는 답을 다른 주문에 붙였을 때](book/content/02-길어지는-작업/07-서브-에이전트/02-맞는-답을-다른-주문에-붙였을-때.md) | [`lab07_delegate.py`](book/practice/agent_loop/lab07_delegate.py) |
| 8. 작업 중 방향 전환 | [실행 중에 고객이 말을 바꾸면](book/content/02-길어지는-작업/08-작업-중-방향-전환/01-실행-중에-고객이-말을-바꾸면.md) | [`lab08_steer.py`](book/practice/agent_loop/lab08_steer.py) |
| 9. 백그라운드 작업과 시간 | [시작됐다는 답과 끝났다는 답](book/content/02-길어지는-작업/09-백그라운드-작업과-시간/01-시작됐다는-답과-끝났다는-답.md) · [시계가 울려도 대화는 저절로 시작되지 않는다](book/content/02-길어지는-작업/09-백그라운드-작업과-시간/02-시계가-울려도-대화는-저절로-시작되지-않는다.md) | [`lab09_events.py`](book/practice/agent_loop/lab09_events.py) |

### 3부 도구 확장과 관찰

| 장 | 본문 | Python 실습 |
|---|---|---|
| 10. 프레임워크 읽기 | [프레임워크가 추가한 두 필드](book/content/03-도구-확장과-관찰/10-프레임워크-읽기/01-프레임워크가-추가한-두-필드.md) | [`lab10_adapter.py`](book/practice/agent_loop/lab10_adapter.py) |
| 11. 하네스 확장 | [도구가 백 개여도 지금 쓸 것은 두 개](book/content/03-도구-확장과-관찰/11-하네스-확장/01-도구가-백-개여도-지금-쓸-것은-두-개.md) · [필요할 때 읽는 절차와 반드시 거치는 검사](book/content/03-도구-확장과-관찰/11-하네스-확장/02-필요할-때-읽는-절차와-반드시-거치는-검사.md) | [`lab11_catalog.py`](book/practice/agent_loop/lab11_catalog.py) |
| 12. 기록과 재현 | [화면에 없는 한 건을 찾기](book/content/03-도구-확장과-관찰/12-기록과-재현/01-화면에-없는-한-건을-찾기.md) · [한 군데만 바꿔서 다시 돌리기](book/content/03-도구-확장과-관찰/12-기록과-재현/02-한-군데만-바꿔서-다시-돌리기.md) | [`lab12_replay.py`](book/practice/agent_loop/lab12_replay.py) |

### 4부 검증과 응용

| 장 | 본문 | Python 실습 |
|---|---|---|
| 13. 권한과 승인 | [조회 권한과 변경 권한 나누기](book/content/04-검증과-응용/13-권한과-승인/01-조회-권한과-변경-권한-나누기.md) · [고객이 승인한 바로 그 변경](book/content/04-검증과-응용/13-권한과-승인/02-고객이-승인한-바로-그-변경.md) | [`lab13_approval.py`](book/practice/agent_loop/lab13_approval.py) |
| 14. 코딩 에이전트 | [도착 한 단어를 고치는 일](book/content/04-검증과-응용/14-코딩-에이전트/01-도착-한-단어를-고치는-일.md) · [테스트가 다음 행동을 정한다](book/content/04-검증과-응용/14-코딩-에이전트/02-테스트가-다음-행동을-정한다.md) | [`lab14_patch.py`](book/practice/agent_loop/lab14_patch.py) |
| 15. 검색과 근거 | [배송표로 답할 수 없는 질문](book/content/04-검증과-응용/15-검색과-근거/01-배송표로-답할-수-없는-질문.md) · [가장 비슷한 문서가 어제 폐기됐다](book/content/04-검증과-응용/15-검색과-근거/02-가장-비슷한-문서가-어제-폐기됐다.md) | [`lab15_retrieve.py`](book/practice/agent_loop/lab15_retrieve.py) |
| 16. 종합 프로젝트 | [배송 상담을 하나로 합치기](book/content/04-검증과-응용/16-종합-프로젝트/01-배송-상담을-하나로-합치기.md) · [정상 주문 한 건으로는 부족하다](book/content/04-검증과-응용/16-종합-프로젝트/02-정상-주문-한-건으로는-부족하다.md) | [`lab16_desk.py`](book/practice/agent_loop/lab16_desk.py) |

### 5부 부록

| 장 | 본문 | Python 실습 |
|---|---|---|
| 17. A 모델 선택 | [하나의 상담에 여러 모델 쓰기](book/content/05-부록/17-A-모델-선택/01-하나의-상담에-여러-모델-쓰기.md) | [`lab17_routing.py`](book/practice/agent_loop/lab17_routing.py) |
| 18. B 작업 공간 격리 | [별도 대화가 같은 파일을 고친다](book/content/05-부록/18-B-작업-공간-격리/01-별도-대화가-같은-파일을-고친다.md) | [`lab18_isolation.py`](book/practice/agent_loop/lab18_isolation.py) |
| 19. C 계획 모드 | [계획을 읽는 동안 주문을 바꾸지 않기](book/content/05-부록/19-C-계획-모드/01-계획을-읽는-동안-주문을-바꾸지-않기.md) | [`lab19_plan.py`](book/practice/agent_loop/lab19_plan.py) |
| 20. D 전송 실패와 스트리밍 | [같은 요청을 어디서 다시 보낼까](book/content/05-부록/20-D-전송-실패와-스트리밍/01-같은-요청을-어디서-다시-보낼까.md) · [마지막 조각이 오기 전에는](book/content/05-부록/20-D-전송-실패와-스트리밍/02-마지막-조각이-오기-전에는.md) | [`lab20_delivery.py`](book/practice/agent_loop/lab20_delivery.py) |

## 내 컴퓨터에서 교재 읽기

[온라인 교재](https://jimmy-jung.github.io/HarnessAtlas/)는 설치 없이 읽을 수 있습니다. 오프라인에서 읽으려면 [정식 릴리스](https://github.com/Jimmy-Jung/HarnessAtlas/releases/latest)의 사이트 ZIP을 풀고 `index.html`이 있는 폴더에서 다음 명령을 실행하세요.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

브라우저에서 [로컬 교재](http://127.0.0.1:8000/)를 여세요. Python 실습을 직접 실행하려면 저장소의 소스 코드도 내려받으세요.

원고를 수정하면서 미리 보려면 아래 절차를 따르세요.

[Atlas](https://github.com/Jimmy-Jung/Atlas) 0.4.0의 기본 리더에 배송 문의 수업과 실습을 연결했습니다. uv가 `vendor/`에 포함된 로컬 패키지를 설치하고 `uv.lock`의 해시를 확인합니다.

1. [uv](https://docs.astral.sh/uv/getting-started/installation/)를 설치합니다.
2. 이 저장소 폴더에서 미리보기를 실행합니다.

   ```sh
   uv run atlas dev
   ```

3. 브라우저에서 [http://127.0.0.1:8000/](http://127.0.0.1:8000/)을 엽니다. 원고나 실습 코드를 저장하면 화면이 새로 고쳐집니다. 끝내려면 터미널에서 `Ctrl+C`를 누릅니다.

처음에는 **들어가며**가 열립니다. 첫 장을 누르면 네 절이 펼쳐집니다. 다음 방문부터 같은 브라우저와 주소에서 읽던 위치로 돌아갑니다. 들어가며는 진도에 포함하지 않습니다.

| 메뉴 | 할 수 있는 일 |
|---|---|
| 학습 | 교재 읽기, 실행 기록에서 근거 찾기, 입문 수업, 단계별 Python 프로젝트 |
| 탐색 | 시스템 지식맵의 네 관점과 폴더 구조, 기초 지식맵, 개념 사전, 아키텍처, 문제 해결, 참고 자료 |
| 실습 | Playground에서 조건 바꾸기, 확인 문제 풀기, 시뮬레이터에서 실습 실행 기록을 한 줄씩 재생하기 |
| 기록 | 읽은 절과 북마크 확인, 메모 편집, 절마다 마지막으로 선택한 실험 조건과 결과 보기 |

그림 아래 **실험하기**를 누르면 학습 도구가 열립니다. 선택한 조건은 본문과 Playground에도 반영됩니다. 브라우저에서는 미리 생성한 실행 기록을 사용합니다. 직접 실행하려면 아래 Python 명령을 사용하세요.

**학습 도구 → 기초 지식**에서 용어의 뜻을 먼저 읽고, 주제를 눌러 배송 상담 사례를 따라가 보세요. 예를 들어 ‘메시지 배열’에서는 고객 질문 한 건이 여섯 개의 메시지로 늘어나는 과정을 살펴봅니다. 조건을 바꾼 질문에 답해 본 다음 **풀이 보기**를 열어 이유를 확인할 수 있습니다.

**함께 읽기**에서 관련 개념을 더 살펴보거나 **기초 지식맵 전체 보기**에서 장별로 찾아볼 수 있습니다. 모달을 닫거나 `Esc`를 누르면 읽던 위치와 학습 도구가 유지됩니다. 전체 화면은 **탐색 → 기초 지식맵**에서 엽니다.

## 실습 실행하기

Python 3.11 이상만 있으면 됩니다. 추가로 설치할 패키지는 없습니다.

```sh
cd practice/agent_loop
python step1_loop.py
python step1_loop.py cut_off
python lab16_desk.py
```

`lab16_desk.py`는 일반 배송, 특급 배송 중 번호 오타, 해외 배송, 응답 잘림, 반복 한도 소진, 주문 없음까지 여섯 건을 보여 줍니다. 이어서 같은 일반 배송에 한 번만 오타를 낸 경우와 잘못된 번호를 반복한 경우의 요청과 결과를 비교합니다. [16장 실험](https://jimmy-jung.github.io/HarnessAtlas/#book/acceptance)에서 답변과 종료 사유를 비교하세요.

1장 `step` 파일 이름 뒤의 낱말은 가상 모델의 버릇입니다. 실제 모델에서 볼 수 있는 실수를 하나씩 켭니다.

| 버릇 | 가상 모델의 행동 |
|---|---|
| 없음 | 주문을 찾고, 배송을 조회하고, 답한다 |
| `cut_off` | 마지막 답이 길이 제한에 걸려 문장 중간에서 끊긴다 |
| `typo` | 주문 번호를 한 번 잘못 적고, 오류를 보면 고친다 |
| `stubborn` | 주문 번호를 잘못 적고, 오류를 봐도 같은 요청을 되풀이한다 |

## 원고와 실습을 연결하는 방법

서문은 `book/intro.md`, 절 원고는 `book/content/`, 실습 원본은 `book/practice/`에 있습니다. 기존 `content/`와 `practice/` 경로는 같은 폴더를 가리키는 상대 심볼릭 링크입니다.

교재 설정은 `book/atlas.yaml`에 둡니다. 루트에서 `uv run atlas dev`나 `uv run atlas build`를 실행하면 `pyproject.toml`에 등록한 `harness_atlas/book.py`가 Markdown을 컴파일하고 `web/`의 전용 화면을 결합합니다. 루트에 `atlas.yaml`을 추가하면 Atlas 기본 화면이 우선하므로 프로젝트 설정과 구분합니다.

절 하나는 Markdown 파일 하나입니다. 새 절은 설명만으로 출판할 수 있습니다. 첫 장에서는 실패한 실행 기록과 수정한 코드를 비교했습니다. 다른 장은 결과로 시작하거나, 그림 없이 사례를 따라가거나, 실험을 여러 번 넣어도 됩니다. 소제목과 블록의 순서, 확인 문제와 코드 개수는 자유입니다.

`web/reader-extension.js`는 메뉴와 검색, `web/lessons.js`는 배송 문의 실습과 첫 절의 반복 그림을 담당합니다. 1.1절의 메시지 순서도는 **첫 번째 호출의 메시지 순서**에서 펼쳐 봅니다. 기존 사례의 ‘배송 문의에 적용하기’ 소제목을 쓰면 용어 풀이를 함께 표시합니다.

실습이 있는 절은 [book/lessons.json](book/lessons.json)에 절 ID를 키로 등록합니다. `script`는 확장자를 뺀 Python 파일명, `logs`는 실행 결과 파일명 목록, `question`은 수업 질문, `basics`는 기초 지식 원고입니다. 여러 절이 한 실습을 공유할 수 있습니다. 이 목록은 입문 수업, 기초 지식 모달, 실전 프로젝트, 근거 찾기, 시뮬레이터에서 함께 사용합니다. [화면 코드 안내](web/NOTICE.txt)에서 라이선스를 확인할 수 있습니다.

기초 지식은 모달과 기초 지식맵, 입문 수업에 같은 원고를 사용합니다. `basics`에 아래 항목을 작성하세요. 문장 속 코드 이름은 백틱으로 감싸면 됩니다.

| 항목 | 작성할 내용 |
|---|---|
| `term`, `definition` | 기초 용어와 학습 도구에 먼저 보일 쉬운 정의 |
| `why` | 이 개념이 필요한 상황과 이유 |
| `example`, `steps` | 사례 제목과 실행 순서에 따른 설명 목록 |
| `caution` | 잘못 판단하기 쉬운 지점과 구별 기준 |
| `question`, `answer` | 조건을 바꾼 질문과 독자가 펼쳐 보는 풀이 |

본문의 코드와 실행 결과는 원고에 복사하지 않고 `practice/`의 파일에서 가져옵니다. 실습 코드를 고쳤다면 저장소 루트에서 실행 결과 파일을 다시 만들고 검사합니다.

```sh
python practice/agent_loop/make_expected.py
uv run python -m unittest discover -s tests
uv run atlas check
```

테스트는 저장한 실행 기록을 다시 만들고 종합 프로젝트의 배송 등급, 오타, 호출 한도를 바꿔 확인합니다. 실습이 없는 절과 실험이 여러 개인 절도 출판할 수 있는지 검사합니다.

미리보기 서버를 켜 둔 상태에서 [기초 지식 모달](tests/basics-dialog.js)과 [전체 절 탐색](tests/book-tour.js), [실험 해설과 기록](tests/experiment-feedback.js)을 브라우저에서 확인할 수 있습니다. 다음 명령에는 `playwright-cli`가 필요합니다.

```sh
playwright-cli -s=harness-book open http://127.0.0.1:8000/ --browser=chrome
playwright-cli -s=harness-book run-code --filename=tests/basics-dialog.js
playwright-cli -s=harness-book run-code --filename=tests/book-tour.js
playwright-cli -s=harness-book run-code --filename=tests/experiment-feedback.js
playwright-cli -s=harness-book close
```

## 참고한 자료

로컬 `HarnessEngeneeing101/한국어`의 본문 15장과 맺음말, 부록 A~D를 참고했습니다. 이 교재는 원서 4장의 반복문을 먼저 보여 주고, 2~4장에서 원서 1~3장의 메시지, 모델, 도구를 다시 살펴봅니다. 5~15장은 원서와 같은 주제 순서이고 16장은 맺음말을 배송 상담 과제로 풀었습니다. 17~20장은 부록 A~D에 대응합니다.

[원서 예제 코드](https://github.com/IsuruMaduranga/harness-engineering-101/tree/63a781107e7d5f90490b8583b72017aec91220c9/src/harness)를 함께 읽을 때는 2장의 `v1_chat.py`, 4장의 `v2_tools.py`, 1장의 `v3_agent.py`, 7장의 `v4_subagents.py` 순으로 비교하세요. 전체 실행은 `harness.py`, 전송 처리는 `appendix-d/harness.py`에 있습니다. 로컬 번역문은 개인 비영리 학습용 자료로, 이 프로젝트에 번역문을 싣지 않았습니다.

- Isuru Wijesiri, [Harness Engineering 101](https://isuruwijesiri.com/harness-engineering-101/). 하네스를 작은 코드에서 키워 가며 설명한다는 접근을 이 책에서 배웠습니다. 이 교재의 구성, 사례, 코드, 문장은 새로 썼습니다.
- [Claude 문서](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview). 응답과 도구 결과의 형식, 종료 사유는 이 문서를 따릅니다.
- [TutorAtlas](https://jimmy-jung.github.io/TutorAtlas/). 개념 설명은 이 교재의 해당 절로 연결합니다.

## 이용 조건

- 프로그램과 실습 예제 코드에는 [MIT 라이선스](LICENSE)를 적용합니다.
- 직접 작성한 교재 본문, 문제, 그림과 화면 캡처에는 [CC BY 4.0](LICENSE-CONTENT)을 적용합니다. 소스 파일에 포함된 학습 콘텐츠도 해당합니다. 재사용할 때는 저자 JunyoungJung과 [출처](https://github.com/Jimmy-Jung/HarnessAtlas), [라이선스](https://creativecommons.org/licenses/by/4.0/)를 표시하고 수정한 부분을 밝혀 주세요.
- Atlas와 TutorAtlas에서 가져온 화면 코드의 이용 조건은 [화면 코드 고지](web/NOTICE.txt)에 있습니다. 구문 강조 라이브러리의 고지는 정적 배포본의 `highlight.LICENSE.md`에 포함됩니다. 인용하거나 링크한 외부 자료에는 각 원저작자의 이용 조건이 적용됩니다.
