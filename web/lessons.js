// JunyoungJung · 2026-12-16 · 교재와 실습 화면은 같은 원고와 실행 기록을 사용한다.
import {book} from './book-data.js'
import {codeBlock} from './code-block.js'
import {esc} from './html.js'
import {icon as I} from './icons.js'

const {sections, lessons} = book
const byId = new Map(sections.map(item => [item.id, item]))
const path = (page, item) => '#' + page + '/' + encodeURIComponent(item.id)
const title = item => esc(item.label + ' ' + item.title)
const readLink = item => `<a class="textlink" href="${path('book', item)}">${title(item)} ${I('arrow', 15)}</a>`
const topic = item => lessons[item.id]?.basics
const term = item => topic(item)?.term ?? item.title
const chapters = new Map()
const projects = new Map()
for (const item of sections) {
 const number = item.label.split('.')[0]
 if (!chapters.has(number)) chapters.set(number, [])
 chapters.get(number).push(item)
 const file = lessons[item.id]?.file
 if (file && !projects.has(file)) projects.set(file, item)
}
function options(selected) {
 return [...chapters].map(([number, group]) =>
  `<optgroup label="${esc(number)}장 · ${esc(group[0].chapter)}">${group.map(s =>
   `<option value="${esc(s.id)}"${s === selected ? ' selected' : ''}>${title(s)}</option>`).join('')}</optgroup>`).join('')
}
// 설명은 일반 텍스트로 저장한다. 백틱 안의 식별자만 코드로 표시한다.
const inline = value => esc(value).replace(/`([^`]+)`/g, '<code>$1</code>')

function foundations(item) {
 const basic = topic(item)
 return `<b>${esc(term(item))}</b><p>${inline(basic?.definition ?? item.summary)}</p>
  <a class="textlink" href="${path('foundations', item)}">기초 지식맵에서 보기 ${I('arrow', 15)}</a>`
}

function foundationLesson(item, inDialog = false) {
 const basic = topic(item)
 if (!basic) return `<h2>${esc(item.title)}</h2><p>${esc(item.summary)}</p>`
 const heading = inDialog ? 'h1' : 'h2'
 const related = [...new Set([...item.prerequisites, ...item.related])]
  .map(id => byId.get(id)).filter(other => other && topic(other))
 return `<div class="foundation-lesson">
  ${inDialog ? `<div class="eyebrow">${title(item)}</div>` : ''}
  <${heading} class="foundation-title">${esc(basic.term)}</${heading}>
  <p class="foundation-definition">${inline(basic.definition)}</p>
  <p>${inline(basic.why)}</p>
  <div class="foundation-example">
   <h3>${inline(basic.example)}</h3>
   <ol>${basic.steps.map(step => `<li>${inline(step)}</li>`).join('')}</ol>
  </div>
  <div class="foundation-caution"><b>헷갈리기 쉬운 점</b><p>${inline(basic.caution)}</p></div>
  <div class="foundation-check">
   <b>직접 생각해 보기</b>
   <p>${inline(basic.question)}</p>
   <details><summary>풀이 보기</summary><p>${inline(basic.answer)}</p></details>
  </div>
  ${related.length ? `<nav class="foundation-next" aria-label="이어 읽을 기초 지식">
   <b>함께 읽기</b>${related.map(other =>
    `<a class="chip" href="${path('foundations', other)}">${esc(term(other))} ${I('chev',14)}</a>`).join('')}
  </nav>` : ''}
 </div>`
}

function foundationIndex(selected) {
 return `<nav class="foundation-index" aria-label="기초 주제">${[...chapters].map(([number, items]) =>
  `<div><h3>${esc(number)}장 · ${esc(items[0].chapter)}</h3>
   <div class="basics-list">${items.map(item =>
    `<a href="${path('foundations',item)}"${item === selected ? ' aria-current="page"' : ''}>${esc(term(item))} ${I('chev',16)}</a>`).join('')}
   </div></div>`).join('')}</nav>`
}

export function basicsMenu(item) {
 const basic = topic(item)
 return `<nav class="basics-list" aria-label="기초 주제"><b>기초 주제</b>
  <a href="${path('foundations',item)}">${esc(term(item))} ${I('chev',16)}</a>
  ${basic ? `<p class="foundation-preview">${inline(basic.definition)}</p>` : ''}
  <a href="#foundations">기초 지식맵 전체 보기 ${I('chev',16)}</a></nav>`
}

export function showBasics(content, link) {
 const id = link.hash.split('/')[1]
 const item = id && byId.get(decodeURIComponent(id))
 if (!item) {
  content.innerHTML = `<div class="guide"><h1>기초 지식맵</h1>${foundationIndex()}</div>`
  return
 }
 content.innerHTML = `<article class="guide" aria-label="${esc(term(item))}">
  ${foundationLesson(item, true)}
  <a class="textlink" href="#foundations">기초 지식맵 전체 보기 ${I('arrow',16)}</a></article>`
}

export function activity(item, selector) {
 const template = document.createElement('template')
 template.innerHTML = item.html
 return [...template.content.querySelectorAll(selector)].map(node => node.outerHTML).join('')
}

// 첫 절은 도구 요청 여부만 검사한다. 종료 사유와 실행 한도는 뒤의 절에서 추가한다.
function cycle(heading) {
 return `<figure class="visual book-diagram"><h3>${esc(heading)}</h3>
  <div class="cycle">
   <div class="cycle-row entry">
    <div class="cycle-node"><b>하네스</b><span>메시지 배열을 보낸다</span></div>
    <div class="exit-arrow incoming">첫 호출</div>
    <div class="cycle-node"><b>배송 문의</b><span>고객의 질문</span></div>
   </div>
   <div class="down-link">모델 호출</div>
   <div class="cycle-row decision">
    <div class="cycle-node model"><b>모델</b><span>도구가 더 필요한가?</span></div>
    <div class="exit-arrow">요청 없음</div>
    <div class="cycle-node done"><b>응답 전달</b><span>반복 종료</span></div>
   </div>
   <div class="down-link">도구 요청</div>
   <div class="cycle-row calculation">
    <div class="cycle-node"><b>하네스가 도구 실행</b><span>주문 조회 · 배송 조회</span></div>
    <div class="cycle-note">하네스가 결과에 요청 번호를 붙여 배열에 추가한다. 모델은 다음 호출에서 그 결과를 읽는다.</div>
   </div>
  </div>
  <figcaption>첫 호출에서 주문 번호를 찾고 두 번째 호출에서 배송을 조회한다. 세 번째 호출에서 모델이 배송 상태를 답한다.</figcaption>
 </figure>`
}

export function decorateArticle(article, item) {
 article.querySelector('h1 + p')?.classList.add('opening')
 const figure = article.querySelector('.atlas-figure:not(.atlas-experiment)')
 if (figure) {
  figure.classList.add('book-diagram')
  if (item.id === 'agent-loop' && figure.matches('.atlas-sequence')) {
   figure.insertAdjacentHTML('beforebegin', cycle(figure.querySelector('h3').textContent))
   // 기존 메시지 순서도는 펼쳐서 한 줄씩 추적할 수 있다.
   const trace = document.createElement('details')
   trace.className = 'extra'
   trace.innerHTML = '<summary>첫 번째 호출의 메시지 순서</summary>'
   figure.before(trace)
   trace.append(figure)
  }
  if (article.querySelector('.atlas-experiment')) {
   article.querySelector('.book-diagram').insertAdjacentHTML('afterend',
    `<button class="book-practice" aria-controls="book-tools">${I('lab', 16)} 실험하기 ${I('arrow', 15)}</button>`)
  }
 }
 const apply = [...article.querySelectorAll('h2')].find(h => h.textContent === '배송 문의에 적용하기')
 const lesson = lessons[item.id]
 if (apply && lesson && topic(item)) {
  apply.insertAdjacentHTML('beforebegin', `<div class="word-list"><b>${I('book',16)} 용어 풀이</b>
   <a class="term-tip" href="${path('foundations', item)}">${esc(term(item))}</a>
   <a class="term-tip" href="${path('map', item)}">${esc(item.subtitle)}</a></div>`)
 }
 if (lesson) {
  article.querySelector('.atlas-experiment')?.insertAdjacentHTML('beforebegin',
   `<p class="book-apply"><b>직접 해 보기</b>　${esc(lesson.question)} <a href="${path('project',item)}">실습 코드 보기</a></p>`)
 }
 const quiz = article.querySelector('.atlas-quiz')
 if (quiz && !quiz.previousElementSibling?.matches('h2,h3')) {
  quiz.insertAdjacentHTML('beforebegin', '<h2>이해 확인</h2>')
 }
 // 본문 중간의 참고 링크는 제자리에 두고, 맨 끝에 이어진 참고 자료만 접는다.
 const end = article.querySelector('.atlas-section-actions, .book-mark, .atlas-article-nav, footer')
 let ref = end?.previousElementSibling
 const refs = []
 while (ref?.matches('.atlas-reference')) {
  refs.unshift(ref)
  ref = ref.previousElementSibling
 }
 if (refs.length) {
  const more = document.createElement('details')
  more.className = 'extra'
  more.innerHTML = '<summary>참고 자료와 실습</summary>'
  refs[0].before(more)
  more.append(...refs)
  if (end.matches('.atlas-section-actions')) more.append(end)
 }
}

export function help(dialog, trigger, cycleTab) {
 dialog.className = 'guide'
 dialog.setAttribute('aria-labelledby', 'help-label')
 dialog.innerHTML = `<header class="row spread"><h2 id="help-label">사용 방법</h2>
  <button class="icon" aria-label="닫기">${I('close',19)}</button></header>
  <p>목차에서 장을 선택하면 그 장의 절이 펼쳐집니다. 본문을 계속 내리면 다음 절로 이어집니다.</p>
  <h3>학습 도구</h3><p>그림 아래의 실험하기를 누르면 본문 옆에서 조건을 바꿀 수 있습니다. 기초 지식과 관련 개념을 확인하거나 절마다 메모를 남겨 보세요.</p>
  <h3>검색과 기록</h3><p>⌘ K 또는 Ctrl K로 교재를 검색합니다. 읽던 위치, 읽음 표시, 북마크, 메모와 실험 선택은 이 브라우저에 저장됩니다.</p>`
 dialog.onkeydown = event => cycleTab(event, dialog)
 dialog.onclose = () => trigger.focus({preventScroll:true})
 dialog.querySelector('button').onclick = () => dialog.close()
 dialog.showModal()
}

function steps(page, selected) {
 const current = chapters.get(selected.label.split('.')[0])
 return `<nav class="row wrap evidence-steps" aria-label="학습 단계">
  <select aria-label="학습할 절" data-lesson-route="${page}">${options(selected)}</select>
  ${current.length > 1 ? current.map(item =>
   `<a href="${path(page,item)}"${item === selected ? ' aria-current="step"' : ''}>${title(item)}</a>`).join('') : ''}</nav>`
}
document.addEventListener('change', event => {
 const page = event.target.dataset.lessonRoute
 if (page) location.hash = path(page, byId.get(event.target.value))
})
function frame(label, heading, body) {
 return `<div class="guide harness-guide"><div class="eyebrow">배송 문의 · ${label}</div>
  <h1 tabindex="-1">${heading}</h1>${body}</div>`
}
const traces = {
 step0: '한 번만 호출', step1: '도구 실행 후 재호출', 'step1-cut_off': '끊긴 답 전달',
 'step2-cut_off': '종료 사유 확인', 'step3-typo': '번호 수정', 'step3-stubborn': '실습 도우미가 중단',
 'step4-stubborn': '하네스가 중단'
}
function practice(page, item) {
 const lesson = lessons[item.id]
 if (!lesson) return frame('교재 읽기', title(item), steps(page,item) + readLink(item))
 const logs = Object.entries(lesson.logs)
 const project = page === 'project'
 const command = 'python ' + lesson.file + (logs.at(-1)[0].includes('-') ? ' ' + logs.at(-1)[0].split('-')[1] : '')
 const results = logs.map(([name,log]) =>
  `<h3>${esc(traces[name] ?? item.chapter + " 실행 결과")}</h3><pre><code>${esc(log.trim())}</code></pre>`).join('')
 const source = `<h2>${esc(lesson.file)}</h2><p>practice/agent_loop 폴더에서 실행하세요.</p>
  ${codeBlock(command, 'bash')}${codeBlock(lesson.code, 'python')}`
 return frame(project ? '실전 프로젝트' : '근거 찾기', esc(lesson.question),
  steps(page,item) + (project ? source : '') + results + `<p>${esc(item.summary)}</p>
   <div class="guide-footer">${readLink(item)}
   <a class="btn" href="${path(project ? 'evidence' : 'project',item)}">${project ? '근거 찾기' : '실전 프로젝트'}</a></div>`)
}

function layers(selected) {
 const nearby = [...new Set([selected.id, ...selected.prerequisites, ...selected.related])].map(id => byId.get(id))
 const exchange = `<div class="exchange"><svg viewBox="0 0 24 24" width="24" height="24" stroke="currentColor" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="요청과 응답"><path d="M7 4v16m-4-4 4 4 4-4M17 20V4m-4 4 4-4 4 4"/></svg></div>`
 return `<div class="layer-scroll"><div class="layer-board" style="--scale:1" role="group" aria-label="배송 문의 하네스 계층도">
  <div class="layer sky"><strong>Application Layer</strong><div class="sub">쇼핑몰 상담 창</div>
   <a class="term" href="${path('learn',selected)}">고객의 배송 문의 · 답변 표시</a></div>
  ${exchange}
  <div class="layer violet"><strong>Agent Harness / Runtime</strong><div class="sub">모델 호출과 도구 실행 제어</div>
   <div class="runtime-grid">${nearby.map(s => `<a class="term" href="${path('map',s)}"${s===selected?' aria-current="true"':''}>${esc(s.title)}</a>`).join('')}</div></div>
  ${exchange}
  <div class="twins">
   <a class="layer" href="#project/tool-errors"><strong>Tools</strong><span class="sub">주문 조회 · 배송 조회</span>shop.py</a>
   <a class="layer" href="#sim/agent-loop"><strong>Model</strong><span class="sub">가상 모델</span>fake_model.py</a>
  </div>
 </div></div>`
}
function knowledgeMap(root, selected) {
 root.innerHTML = `<div class="atlas-space">
  <div class="atlas-head"><h1 tabindex="-1">시스템 지식맵</h1>
   <div class="row wrap"><a class="textlink" href="${path('learn',selected)}">입문 수업</a>
    <div class="toggle"><button class="sel" aria-pressed="true">${I('layers',15)}계층도</button>
    <button aria-pressed="false">${I('folder',16)}폴더 구조</button></div></div></div>
  <div id="concept-map">
  <div class="map-choice"><select aria-label="탐색할 개념">${options(selected)}</select>
   <a class="textlink" href="${path('book', selected)}">선택한 절 읽기</a></div>
  <div class="map-switch" role="group" aria-label="지식맵 관점">${['전체 구조','요청 흐름','선수 지식','구현 흐름'].map(view =>
   `<button>${view}</button>`).join('')}</div><section class="map-context"></section>
  <div id="canvas">${layers(selected)}</div></div>
  <div class="panel" id="folders" hidden>
   <h2>${I('folder')} practice/agent_loop</h2>
   ${[...projects.values()].map(s =>
    `<a class="record-row" href="${path('project',s)}">${I('file')}<b>${esc(lessons[s.id].file)}</b><small>${title(s)}</small>${I('chev',14)}</a>`).join('')}
   <a class="record-row" href="${path('evidence',selected)}">${I('folder')}<b>expected</b><small>실행 기록</small>${I('chev',14)}</a>
  </div>
  <div class="map-bottom"><span>계층과 개념을 선택하면 관련 학습 자료가 열립니다.</span>
   <a class="textlink" href="${path('project',selected)}">실전 프로젝트 ${I('arrow',16)}</a></div></div>`
 const modes = root.querySelectorAll('.toggle button')
 modes.forEach((mode, index) => mode.onclick = () => {
  modes.forEach(button => {
   button.classList.toggle('sel', mode===button)
   button.setAttribute('aria-pressed', String(mode===button))
  })
  root.querySelector('#concept-map').hidden = index === 1
  root.querySelector('#folders').hidden = index === 0
 })
 root.querySelector('select').onchange = event => { location.hash = path('map', byId.get(event.target.value)) }
 const buttons = root.querySelectorAll('.map-switch button')
 const links = ids => ids.map(id => `<a class="chip" href="${path('book',byId.get(id))}">${esc(byId.get(id).title)}</a>`).join('')
 function show(i) {
  buttons.forEach((node,index) => node.setAttribute('aria-pressed', String(i===index)))
  root.querySelector('#canvas').hidden = i !== 0
  const views = [
   `<b>${esc(selected.chapter)} · ${esc(selected.title)}</b><p>${esc(selected.summary)}</p>`,
   selected.id === 'agent-loop' ? cycle('배송 문의 한 건의 요청 흐름') : activity(selected, '.atlas-figure:not(.atlas-experiment)') || foundations(selected),
   foundations(selected) + `<div class="row wrap">${links(selected.prerequisites)}</div>`,
   `<b>${esc(lessons[selected.id]?.file ?? selected.title)}</b><p>${esc(selected.summary)}</p>
   <a class="primary" href="${path('project',selected)}">실전 프로젝트</a>`
  ]
  root.querySelector('.map-context').innerHTML = views[i] + (selected.related.length ?
   `<div class="row wrap"><small>관련 개념</small>${links(selected.related)}</div>` : '')
 }
 buttons.forEach((button,i) => button.onclick = () => show(i))
 show(0)
}

function simulator(root, item) {
 if (!lessons[item.id]) {
  root.innerHTML = frame('시뮬레이터', title(item), steps('sim', item) + readLink(item))
  return
 }
 const logs = Object.entries(lessons[item.id].logs)
 root.innerHTML = frame('시뮬레이터', '실행 기록 따라가기', steps('sim', item) +
  `<p class="lead">실습 프로그램의 실행 기록을 한 줄씩 재생합니다.</p>
   <div class="row wrap variants">${logs.map(([name])=>`<button class="btn">${esc(traces[name] ?? item.chapter + " 실행 결과")}</button>`).join('')}</div>
   <ol class="lab-events" aria-live="polite"></ol><div class="row spread">
   <button class="btn" data-reset>처음부터</button><button class="primary" data-next>다음 단계</button></div>`)
 const buttons = root.querySelectorAll('.variants button')
 const list = root.querySelector('ol')
 const next = root.querySelector('[data-next]')
 function start(index) {
  buttons.forEach((button,i) => button.setAttribute('aria-pressed', String(index === i)))
  const lines = logs[index][1].trim().split('\n')
  list.replaceChildren()
  next.onclick = () => {
   const row = document.createElement('li')
   row.textContent = lines.shift()
   list.append(row)
   next.disabled = !lines.length
   next.textContent = next.disabled ? '재생 완료' : '다음 단계'
  }
  root.querySelector('[data-reset]').onclick = () => start(index)
  next.onclick()
 }
 buttons.forEach((button,i) => button.onclick = () => start(i))
 start(0)
}

export function lessonPage(root, page, item, choice) {
 const group = (render, items = sections) => items.map(s => `<section><h2>${title(s)}</h2>${render(s)}</section>`).join('')
 switch (page) {
  case 'map': return knowledgeMap(root, item)
  case 'sim': return simulator(root, item)
  case 'project':
  case 'evidence': root.innerHTML = practice(page, item); break
  case 'learn':
   root.innerHTML = frame('입문 수업', title(item), steps(page,item) +
    `<div class="student"><span>${esc(item.chapter)}</span><strong>${esc(lessons[item.id]?.question ?? item.title)}</strong></div>
     <p>${esc(item.summary)}</p>${foundationLesson(item)}
     ${activity(item,'.atlas-quiz')}<div class="guide-footer">${readLink(item)}
     <a class="btn" href="${path('project',item)}">실전 프로젝트</a></div>`)
   break
  case 'foundations':
   root.innerHTML = frame('기초 지식맵', '하네스를 읽기 위한 기초', steps(page,item) +
    foundationLesson(item) + readLink(item) + '<h2>장별 기초 지식</h2>' + foundationIndex(item))
   break
  case 'arch':
   root.innerHTML = frame('아키텍처', '모델과 도구를 잇는 하네스', cycle('배송 문의 한 건이 끝나기까지') +
    group(s => `<p>${esc(s.summary)}</p>${readLink(s)}`))
   break
  case 'issue':
   root.innerHTML = frame('문제 해결', '어디에서 멈췄을까?', group(s =>
    `<details><summary>${esc(lessons[s.id]?.question ?? s.title)}</summary><p>${esc(s.summary)}</p>
     <a class="textlink" href="${path('evidence',s)}">실행 기록에서 확인하기 ${I('arrow',15)}</a></details>`))
   break
  case 'refs':
   root.innerHTML = frame('참고 자료', '문서와 관련 개념', group(s => activity(s,'.atlas-reference') + readLink(s)))
   break
  case 'lab':
   root.innerHTML = frame('Playground', '조건을 바꿔 결과 비교하기', '<a class="textlink" href="#quiz">이해 확인 문제 보기 →</a>' + group(s =>
    `<div data-lesson="${esc(s.id)}">${activity(s,'.atlas-experiment')}</div>${readLink(s)}`, sections.filter(s => activity(s,'.atlas-experiment'))))
   break
  case 'runs': {
   const rows = sections.flatMap(s => {
    const template = document.createElement('template')
    template.innerHTML = s.html
    return [...template.content.querySelectorAll('.atlas-experiment')].map((figure, number) => {
     const index = choice(s.id, number)
     if (!Number.isInteger(index)) return ''
     const button = figure.querySelectorAll('[data-atlas-choice]')[index]
     const feedback = figure.querySelectorAll('[data-atlas-feedback]')[index]
     if (!button || !feedback) return ''
     return `<section><h2>${title(s)} · ${esc(button.textContent)}</h2>
      <b>${esc(figure.querySelector('h3').textContent)}</b>
      <p>${esc(feedback.textContent)}</p><a class="textlink" href="${path('book',s)}/experiment${number ? '/' + number : ''}">다시 실험하기</a></section>`
    })
   }).join('')
   root.innerHTML = frame('기록', '실험 기록', '<p>이 브라우저에서 실험마다 마지막으로 선택한 조건과 결과입니다.</p>' +
    (rows || '<a class="primary" href="#lab">첫 실험 시작하기</a>'))
   break
  }
 }
}
