const { chromium } = require('playwright');
const assert = require('node:assert/strict');
(async () => {
 const browser = await chromium.launch({headless:true});
 try {
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto('http://127.0.0.1:8765/simulator/');
  await page.locator('#quiet').evaluate(el => {el.checked=true;el.dispatchEvent(new Event('change'));});
  await page.locator('#sleepNow').evaluate(el => el.click());
  await page.locator('#wake').evaluate(el => el.click());
  await page.locator('#connectPanel').evaluate(el => {el.open=true;});
  await page.waitForTimeout(1100);
  assert.match(await page.locator('#connectState').textContent(), /Despierto/);
  await page.reload();
  assert.equal(await page.locator('#quiet').isChecked(),true);
  assert.deepEqual(errors,[]);
  console.log('Browser smoke checks passed');
 } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
