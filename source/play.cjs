// Plays the whole game through, all five levels, by tapping what a player would tap.
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();
for(const [w,h] of [[390,844],[844,390]]){const c=await b.newContext({viewport:{width:w,height:h},hasTouch:true,isMobile:true});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/game/index.html');await p.tap('.go');let blocked=0,lost=0,wrong=0;
const solve=async()=>{for(let k=0;k<4;k++){await p.waitForFunction(()=>document.querySelector('.sum')?.textContent.includes('?')&&!document.querySelector('.ans.yes'));const s=await p.textContent('.sum');const [x,y]=s.match(/\d+/g).map(Number);const o=(await p.$$eval('.ans',e=>e.map(x=>+x.textContent)));if(!o.includes(x+y)||new Set(o).size!==3)throw 'bad options '+s+o;
 if(k===1){wrong++;await p.tap(`.ans:nth-child(${o.findIndex(v=>v!==x+y)+1})`)}
 await p.tap(`.ans:nth-child(${o.indexOf(x+y)+1})`);await p.waitForTimeout(1300)}};
for(let l=1;l<=5;l++){await p.tap('.node.now');for(let i=1;i<=4;i++){await p.tap(`.chest:nth-child(${i})`);await p.waitForTimeout(80)}
 await p.waitForSelector('[data-do=next]');if(l===1)await p.screenshot({path:`/tmp/r_${w}_1.png`});await p.tap('[data-do=next]');await solve();await p.waitForSelector('[data-do=next]');await p.tap('[data-do=next]');
 // battle: guard on the "!" sign, otherwise strike
 if(l===1){await p.waitForSelector('.kh svg');const n=await p.$$eval('.kh svg',e=>e.length);await p.screenshot({path:`/tmp/r_${w}_b.png`})}
 for(let t=0;t<400&&!await p.$('#after');t++){if(await p.$('[data-do=again]')){lost++;await p.tap('[data-do=again]')}
  if(await p.$('.wind')){await p.waitForTimeout(Math.max(0,[2200,1800,1500,1300,1100][l-1]-500));await p.tap('.sh').catch(()=>{});await p.waitForTimeout(450);if((await p.$('.pow')) && (await p.textContent('.pow').catch(()=>''))==='חסמת!')blocked++;await p.waitForTimeout(500)}
  else if(await p.$('.sw'))await p.tap('.sw',{timeout:800}).catch(()=>{});await p.waitForTimeout(l<3?900:600)}
 await solve();await p.waitForSelector('[data-do=next]');await p.waitForTimeout(700);if(l===1||l===5)await p.screenshot({path:`/tmp/r_${w}_up${l}.png`});await p.tap('[data-do=next]')}
console.log(w,h,'finished',await p.evaluate(()=>localStorage.getItem('eyal-knight-1')),{blocked,lost,wrong},errs);await c.close()}
await b.close()})()
