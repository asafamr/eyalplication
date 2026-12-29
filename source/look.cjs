const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const sizes=[[390,844],[844,390],[320,480],[768,1024],[700,690],[1280,600]];
async function open(w,h,st){const c=await b.newContext({viewport:{width:w,height:h},hasTouch:true});if(st)await c.addInitScript(s=>{localStorage.setItem('eyal-knight-1',s)},JSON.stringify(st));const p=await c.newPage();p.on('pageerror',e=>errs.push(e.message));await p.goto('file:///home/user/game/index.html');await p.waitForTimeout(500);return p}
const shots=[];
for(const [w,h] of sizes){let i=0;const snap=async(p,n)=>{await p.waitForTimeout(350);const f=`/tmp/g_${w}x${h}_${i++}_${n}.png`;await p.screenshot({path:f});
 const bad=await p.evaluate(()=>[...document.querySelectorAll('button,.hp,.sum,.board,.pill,.say')].filter(e=>{const r=e.getBoundingClientRect();return r.left<-1||r.top<-1||r.right>innerWidth+1||r.bottom>innerHeight+1}).map(e=>e.className));
 const hits=await p.evaluate(()=>[...document.querySelectorAll('button')].filter(e=>{const r=e.getBoundingClientRect(),t=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return !document.querySelector('#over')&&!e.contains(t)}).map(e=>e.className));
 if(bad.length||hits.length)console.log(w,h,n,'offscreen',bad,'covered',hits)};
 let p=await open(w,h,{level:3,play:3,phase:'forest'});await snap(p,'title');await p.click('.go');await snap(p,'map');await p.click('.node.now');await snap(p,'forest');
 for(const s of [['gate',1],['gate',5],['battle',1],['battle',5],['after',4]]){p=await open(w,h,{level:5,play:s[1],phase:s[0],bonus:2});await p.click('.go');await p.click('.node.now');if(s[0]!=='battle'){await p.click('.help')}await snap(p,s.join(''))}
}
console.log('errs',errs);await b.close()})()
