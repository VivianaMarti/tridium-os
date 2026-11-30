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
  await page.evaluate(() => {
   localStorage.setItem('tridyName','Ana');
   localStorage.setItem('tridyFacts',JSON.stringify(['Me gusta el café']));
  });
  await page.reload();
  assert.match(await page.locator('#speech').textContent(), /Ana/);
  assert.match(await page.locator('#connectMemory').textContent(), /Recuerdos: 1/);
  await page.locator('#forget').evaluate(el => el.click());
  await page.reload();
  assert.equal(await page.evaluate(() => localStorage.getItem('tridyName')),null);
  assert.match(await page.locator('#connectMemory').textContent(), /Recuerdos: 0/);
  await page.evaluate(() => {
   document.getElementById('lang').value='es-AR';
   document.getElementById('provider').value='local';
   reply('estoy triste');
  });
  assert.match(await page.locator('#status').textContent(), /tired/);
  await page.evaluate(() => reply('estoy feliz'));
  assert.match(await page.locator('#status').textContent(), /happy/);
  await page.evaluate(() => { startGame(); target=7; reply('7'); });
  assert.match(await page.locator('#speech').textContent(), /Ganaste/);
  await page.evaluate(() => { startGame(); reply('cancelar'); });
  assert.equal(await page.evaluate(() => target),null);
  await page.evaluate(async () => {
   const result = await deviceRequest('command',{version:1,command:'status'});
   if(result !== null) throw Error('Unauthorized command accepted');
  });
  assert.match(await page.locator('#remoteResult').textContent(), /No autorizado/);
  await page.route('**/api/chat', route => route.fulfill({status:503,contentType:'application/json',body:JSON.stringify({error:'Simulated offline'})}));
  await page.evaluate(async()=>{document.getElementById('provider').value='openai';await cloud('Test offline recovery');});
  assert.equal(await page.locator('#provider').inputValue(),'local');
  assert.match(await page.locator('#notice').textContent(), /Modo local activo/);
  assert.equal(await page.evaluate(()=>busy),false);
  await page.evaluate(()=>reply('hola'));
  assert.match(await page.locator('#speech').textContent(), /Hola/i);
  await page.unroute('**/api/chat');
  await page.locator('#runDiagnostics').evaluate(el=>el.click());
  await page.waitForFunction(()=>document.getElementById('diagnosticReport').textContent.includes('Servidor: conectado'));
  assert.match(await page.locator('#diagnosticReport').textContent(), /Batería simulada/);
  assert.match(await page.locator('#technicalLog').textContent(), /Diagnóstico solicitado/);
  await page.evaluate(()=>{for(let i=0;i<60;i++)logTechnicalEvent('Evento de prueba');});
  assert.equal(await page.evaluate(()=>technicalEvents.length),50);
  await page.locator('#clearTechnicalLog').evaluate(el=>el.click());
  assert.equal(await page.locator('#technicalLog').textContent(),'');
  assert.deepEqual(errors,[]);
  console.log('Browser smoke checks passed');
 } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
