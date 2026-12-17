// JunyoungJung · 2026-12-17 · 본문에서 바꾼 실험 조건과 해설이 다른 화면에도 남는지 확인한다.
async page => {
 const base = page.url().split('#')[0]
 const reader = await page.context().browser().newPage()
 reader.setDefaultTimeout(5000)
 const cases = [
  ['turn-limit', '3', '번호를 고쳐 배송 결과까지'],
  ['clarify', '빈 문자열', '배송 조회는 하지 않는다'],
  ['ranking', '배송 보상', '1점'],
  ['acceptance', '3회', '네 번째 호출']
 ]
 const go = hash => reader.goto(base + '#' + hash)
 const feedback = figure => figure.locator('[data-atlas-feedback]:visible').innerText()
 const selected = figure => figure.locator('[data-atlas-choice][aria-pressed="true"]').innerText()
 const check = (ok, message) => { if (!ok) throw Error(reader.url() + ' · ' + message) }
 try {
  for (const [id, label, expected] of cases) {
   await go('book/' + id)
   const figure = reader.locator('article[data-book-id="' + id + '"] .atlas-experiment')
   await figure.getByRole('button', {name: label, exact: true}).click()
   const answer = await feedback(figure)
   check(answer.includes(expected), id + ' 본문 해설 ' + answer)
   await go('lab')
   const lab = reader.locator('main [data-lesson="' + id + '"] .atlas-experiment')
   check(await selected(lab) === label && await feedback(lab) === answer, id + ' Playground')
   await go('runs')
   const entry = reader.locator('main section').filter({has: reader.locator('a[href="#book/' + id + '/experiment"]')})
   check((await entry.locator('h2').innerText()).endsWith(' · ' + label) && await entry.locator('p').innerText() === answer, id + ' 실험 기록')
  }
  return cases.map(([id]) => id)
 } finally {
  await reader.close()
 }
}
