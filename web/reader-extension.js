// JunyoungJung · 2026-12-16 · 배송 문의 실습과 교재별 탐색 화면
import {book} from './book-data.js'
import {esc} from './html.js'
import {icon as I} from './icons.js'
import {lessonPage, decorateArticle, help, basicsMenu, showBasics} from './lessons.js'

const {sections, lessons} = book
const bookPath = (id, action) => '#book/' + encodeURIComponent(id) + (action ? '/' + action : '')
const groups = [
 {title: '학습', icon: 'book', pages: [['book', '교재 읽기'], ['evidence', '근거 찾기'], ['learn', '입문 수업'], ['project', '실전 프로젝트']]},
 {title: '탐색', icon: 'map', pages: [
  ['map', '지식맵'], ['foundations', '기초 지식맵'], ['concept', '개념 사전'],
  ['arch', '아키텍처'], ['issue', '문제 해결'], ['refs', '참고 자료']
 ]},
 {title: '실습', icon: 'lab', pages: [
  ['lab', 'Playground'],
  ['sim', '시뮬레이터']
 ]},
 {title: '기록', icon: 'save', pages: [
  ['mine', '나의 학습'], ['runs', '실험 기록']
 ]}
]

function records({resume, read, bookmarks, notes, readCount}) {
 const records = []
 const rows = sections.map(section => {
  const {id, label, title} = section
  const row = (action, note = '') => `<a class="record-row" href="${bookPath(id, note ? 'memo' : '')}">
   <span class="tag">${esc(label)}</span><div class="grow"><b>${esc(title)}</b>${note ? `<p>${esc(note)}</p>` : ''}</div>
   <small>${action}</small>${I('chev',14)}</a>`
  if (bookmarks.has(id)) records.push(row('북마크 읽기'))
  if (notes.has(id)) records.push(row('메모 편집', notes.get(id)))
  return row(read.has(id) ? '읽음' : '읽기')
 })
 return `<h1 tabindex="-1">나의 학습</h1>
  <p class="lead">이 브라우저에 저장한 학습 진도와 메모를 확인하고 이어서 읽을 수 있습니다.</p>
  <a class="guide-resume" href="${bookPath(resume.id)}">${I('book',22)}
   <span><b>교재 ${resume.id === 'intro' ? '읽기' : '이어서 읽기'}</b>　${esc([resume.label, resume.title].filter(Boolean).join(' '))}</span><small>${readCount}</small>${I('arrow')}</a>
  <a class="guide-resume" href="#learn">${I('cap',22)}<span><b>입문 수업</b>　배송 문의에 답하는 하네스</span>${I('arrow')}</a>
  <a class="guide-resume" href="#concept">${I('library',22)}<span><b>개념 사전</b>　${sections.length}개 개념</span>${I('arrow')}</a>
  <div class="grid2 record-columns">
   <section><h2>북마크와 메모 <small>${records.length}</small></h2>
    ${records.join('') || '<p>교재에서 북마크를 누르거나 메모를 남기면 여기에 표시됩니다.</p>'}</section>
   <section><h2>교재 진도</h2>${rows.join('')}</section>
  </div>`
}

const pages = {}
for (const name of ['map', 'learn', 'foundations', 'sim', 'project', 'evidence', 'arch', 'issue', 'refs', 'lab', 'runs']) {
 pages[name] = (root, selected, choice) => lessonPage(root, name, selected, choice)
}
export const extension = {
 groups, pages, aliases: {search: 'concept', quiz: 'lab'},
 tools: [['experiment','lab','실험'], ['basics','book','기초 지식'], ['words','blocks','관련 개념'], ['memo','pen','메모']],
 decorateArticle, help, basics: basicsMenu, showBasics, records,
 search({id, title}, add) {
  const lesson = lessons[id]
  if (!lesson) return
  const {term, definition, why, example, steps, caution, question, answer} = lesson.basics
  const text = [definition, why, example, ...steps, caution, question, answer].join(' ').replaceAll('`', '')
  add('#foundations/' + id, '기초 지식', term, text)
  add('#learn/' + id, '입문 수업', lesson.question, title)
  add('#project/' + id, '실전 프로젝트', lesson.file, title + ' ' + lesson.code)
 }
}
