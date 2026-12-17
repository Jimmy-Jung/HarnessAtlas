// JunyoungJung · 2026-12-17 · 교재를 열고 playwright-cli run-code --filename=tests/basics-dialog.js
async page => {
 const url = page.url().split('#')[0] + '#book/stop-reason'
 const errors = []
 for (const width of [1360, 390]) {
  const reader = await page.context().browser().newPage({viewport: {width, height: 844}})
  reader.setDefaultTimeout(6000)
  reader.on('pageerror', error => errors.push(error.message))
  const check = (ok, what) => { if (!ok) throw Error(width + 'px · ' + what) }
  const tools = reader.locator('#book-tools')
  const modal = reader.getByRole('dialog')
  const tab = tools.locator('[data-tab="basics"]')
  const topic = tools.getByRole('link', {name: '응답과 종료 사유'})
  const all = tools.getByRole('link', {name: '기초 지식맵 전체 보기'})
  const previous = tools.locator('a[href="#book/agent-loop"]')
  try {
   await reader.goto(url)
   const article = reader.locator('article[data-book-id="stop-reason"]')
   await article.waitFor()
   await reader.evaluate(() => scrollBy(0, 180))
   await reader.locator('#open-tools').click()
   await tab.click()
   const y = (await article.boundingBox()).y
   async function close(trigger, escape) {
    check(reader.url() === url, '교재 주소 유지')
    check(await modal.evaluate(el => el.scrollWidth <= el.clientWidth), '모달 너비')
    if (escape) await reader.keyboard.press('Escape')
    else await modal.getByRole('button', {name: '닫기'}).click()
    await modal.waitFor({state: 'hidden'})
    check(await trigger.evaluate(el => el === document.activeElement), '링크로 초점 복귀')
    check(await tab.isVisible() && await tab.getAttribute('aria-pressed') === 'true', '학습 도구 유지')
    check(Math.abs((await article.boundingBox()).y - y) < 2, '읽던 위치 유지')
   }
   await topic.press('Enter')
   await modal.getByRole('heading', {name: '응답과 종료 사유'}).waitFor()
   await reader.keyboard.press('Shift+Tab')
   check(await modal.evaluate(el => el.contains(document.activeElement)), '모달 안에서 키보드 이동')
   const answer = modal.locator('.foundation-check details p')
   check(await answer.isHidden(), '풀이를 먼저 노출하지 않음')
   await modal.locator('.foundation-check summary').click()
   await answer.waitFor()
   check((await answer.innerText()).includes('max_tokens'), '종료 사유 풀이')
   await modal.locator('.foundation-next a[href="#foundations/agent-loop"]').click()
   await modal.getByRole('heading', {name: '메시지 배열'}).waitFor()
   check(await modal.locator('.basics-content').evaluate(el => !el.scrollTop), '관련 주제 처음부터 읽기')
   await modal.getByRole('link', {name: '기초 지식맵 전체 보기'}).click()
   await modal.getByRole('link', {name: '반복 횟수'}).click()
   await modal.getByRole('heading', {name: '반복 횟수'}).waitFor()
   await close(topic, true)
   await all.click()
   await modal.getByRole('heading', {name: '기초 지식맵'}).waitFor()
   const topics = await modal.locator('.foundation-index a').evaluateAll(links =>
    links.map(link => ({url: link.href, title: link.textContent.trim()})))
   check(topics.length === 37 && new Set(topics.map(t => t.url)).size === topics.length, '장별 주제 목록')
   await close(all, false)
   await previous.click()
   await modal.getByRole('heading', {name: /한 번 호출에서 반복으로/}).waitFor()
   await modal.locator('.basics-content').evaluate(el => { el.scrollTop = 300 })
   await close(previous, true)
   const lesson = reader.locator('main .foundation-lesson')
   for (const item of topics) {
    await reader.goto(item.url)
    await lesson.getByRole('heading', {name: item.title, exact: true}).waitFor()
    check(await lesson.locator('.foundation-example li').count() >= 2, item.title + ' 단계별 예시')
    await lesson.locator('summary').click()
    await lesson.locator('details p').waitFor()
    check(await reader.evaluate(() => document.body.scrollWidth <= innerWidth), item.title + ' 화면 너비')
   }
   await reader.goto(url.split('#')[0] + '#learn/agent-loop')
   await lesson.getByRole('heading', {name: '메시지 배열'}).waitFor()
   const phrase = await lesson.locator('.foundation-example h3').innerText()
   await reader.keyboard.press('Control+k')
   await reader.locator('#q').fill(phrase)
   await reader.locator('a.result[href="#foundations/agent-loop"]').click()
   await reader.locator('.foundation-index [aria-current="page"][href="#foundations/agent-loop"]').waitFor()
   check(!errors.length, errors.join(', '))
  } finally {
   await reader.close()
  }
 }
 return '37개 기초 주제·풀이·이어 읽기·검색·본문 복귀 통과 (1360px, 390px)'
}
