// Plays given levels side by side: node level.cjs WIDTH HEIGHT. Raises the shield as soon as the "!" shows.
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const [w,h]=process.argv.slice(2).map(Number);
(async()=>{const b=await chromium.launch();await Promise.all([1,2,3,4,5].map(async l=>{const c=await b.newContext({viewport:{width:w,height:h},hasTouch:true,isMobile:true});
await c.addInitScript(l=>{if(!localStorage.getItem('eyal-knight-1'))localStorage.setItem('eyal-knight-1',JSON.stringify({level:l,play:l,prog:{}}))},l);const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.setDefaultTimeout(8000);let step='start';
try{const st=()=>p.evaluate(()=>JSON.parse(localStorage.getItem('eyal-knight-1')));const start=async()=>{await p.goto('http://127.0.0.1:8125/index.html');await p.tap('.go');await p.tap('.node.now')};await start();
for(const i of [1,2,3,4]){await p.tap(`.chest:nth-child(${i})`);await p.waitForTimeout(60)}step='stone 1';await p.tap('[data-do=next]');
const solve=async n=>{for(;n--;){await p.waitForFunction(()=>document.querySelector('.sum')?.textContent.includes('?')&&!document.querySelector('.ans.yes'));const [x,y]=(await p.textContent('.sum')).match(/\d+/g).map(Number);const o=await p.$$eval('.ans',e=>e.map(x=>+x.textContent));await p.tap(`.ans:nth-child(${o.indexOf(x+y)+1})`);await p.waitForTimeout(1250)}};
step='gate';await solve(2);await start();const kept=await p.$$eval('.dots .on',e=>e.length);await solve(2);await p.tap('[data-do=next]');
step='battle';await p.waitForSelector('.kh svg');const K=(await st()).prog[l].kh;let blocks=0;
await p.waitForSelector('.wind');await p.tap('.sh');await p.waitForSelector('.pow');const promptBlock=await p.textContent('.pow');await p.waitForTimeout(500);
await p.tap('.sw');await p.waitForTimeout(350);await start();const resumed=(await st()).prog[l];
for(let t=0;t<120&&(await st()).prog[l]?.phase==='battle';t++){if(await p.$('.wind')){if(!await p.$('.bubble'))await p.tap('.sh').catch(()=>{})}else if(!await p.$('.bubble'))await p.tap('.sw').catch(()=>{});await p.waitForTimeout(250)}
const end=(await st()).prog[l];step='after';await start();await solve(4);await p.tap('[data-do=next]');const f=await st();
console.log(`${w}x${h} level ${l}: done`,JSON.stringify({kept,promptBlock,heartsAtStart:K,resumed,heartsAtEnd:end.kh,now:f.level,done:f.done}),errs)}catch(e){console.log(`${w}x${h} level ${l} STUCK at ${step}:`,String(e).slice(0,200),errs);await p.screenshot({path:`/tmp/st${l}.png`})}}));await b.close()})()
