// JunyoungJung · 2026-12-16 · 교재를 열고 playwright-cli run-code --filename=tests/basics-dialog.js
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
   await modal.getByRole('link', {name: '기초 지식맵 전체 보기'}).click()
   await modal.getByRole('link', {name: '반복 횟수'}).click()
   await modal.getByRole('heading', {name: '반복 횟수'}).waitFor()
   await close(topic, true)
   await all.click()
   await modal.getByRole('heading', {name: '기초 지식맵'}).waitFor()
   await close(all, false)
   await previous.click()
   await modal.getByRole('heading', {name: /한 번 호출에서 반복으로/}).waitFor()
   await modal.locator('.basics-content').evaluate(el => { el.scrollTop = 300 })
   await close(previous, true)
   check(!errors.length, errors.join(', '))
  } finally {
   await reader.close()
  }
 }
 return '기초 주제·지식맵·선수 지식 모달과 본문 복귀 통과'
}
