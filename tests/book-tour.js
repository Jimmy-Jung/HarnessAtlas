// JunyoungJung · 2026-12-16 · 교재를 열고 playwright-cli run-code --filename=tests/book-tour.js
async page => {
 const base = page.url().split('#')[0]
 const errors = []
 const reader = await page.context().browser().newPage({viewport: {width: 390, height: 844}})
 reader.setDefaultTimeout(5000)
 reader.on('pageerror', e => errors.push(e.message))
 const go = async hash => reader.goto(base + '#' + hash)
 const check = (ok, what) => { if (!ok) throw Error(reader.url() + ' · ' + what) }
 const layout = async () => {
  check(await reader.evaluate(() => document.body.scrollWidth <= innerWidth), '화면 너비')
  check(!(await reader.locator('main').innerText()).includes('undefined'), '화면 표시 누락')
 }
 try {
  await go('project/agent-loop')
  const selector = reader.locator('[data-lesson-route="project"]')
  await selector.waitFor()
  const ids = await selector.locator('option').evaluateAll(items => items.map(item => item.value))
  check(ids.length > 0 && new Set(ids).size === ids.length, '절 선택기')
  let visits = 0
  for (const id of ids) {
   await go('book/' + id)
   const article = reader.locator('article[data-book-id="' + id + '"]')
   await article.waitFor()
   await layout()
   const link = article.locator('a[href="#project/' + id + '"]').first()
   if (!await link.count()) continue
   visits++
   await link.click()
   await selector.waitFor()
   check(await selector.inputValue() === id, '실습 선택')
   await reader.locator('main h3').first().waitFor()
   await layout()
   await go('sim/' + id)
   await reader.locator('.lab-events li').first().waitFor()
   check(await reader.locator('[data-lesson-route="sim"]').inputValue() === id, '기록 선택')
   await layout()
   await go('map/' + id)
   await reader.getByRole('button', {name: '요청 흐름'}).click()
   await reader.locator('.map-context .visual').first().waitFor()
   await layout()
  }
  await go('learn/agent-loop')
  await reader.locator('[data-lesson-route="learn"]').selectOption('acceptance')
  await reader.locator('main a[href="#project/acceptance"]').waitFor()
  await go('book/stream')
  await reader.locator('article[data-book-id="stream"]').waitFor()
  await reader.locator('#open-tools').click()
  await reader.locator('#book-tools [data-tab="basics"]').click()
  await reader.locator('#book-tools').getByRole('link', {name: '델타'}).click()
  await reader.getByRole('dialog').getByRole('heading', {name: '델타'}).waitFor()
  check(reader.url() === base + '#book/stream', '기초 지식 페이지 이동')
  check(!errors.length, errors.join(', '))
  return {sections: ids.length, projects: visits, modal: '델타'}
 } finally {
  await reader.close()
 }
}
