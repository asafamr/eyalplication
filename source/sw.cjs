const {chromium}=require('/opt/node22/lib/node_modules/playwright');const http=require('http'),fs=require('fs');
const T={html:'text/html',js:'text/javascript',png:'image/png',woff2:'font/woff2',webmanifest:'application/manifest+json'};
const s=http.createServer((q,r)=>{let f=q.url.replace('/g/','').split('?')[0]||'index.html';try{const d=fs.readFileSync('pwa/'+f);r.setHeader('content-type',T[f.split('.').pop()]);r.end(d)}catch(e){r.statusCode=404;r.end()}}).listen(8123,async()=>{
const b=await chromium.launch();const c=await b.newContext({viewport:{width:844,height:390}});const p=await c.newPage();const e=[];p.on('pageerror',x=>e.push(x.message));p.on('requestfailed',x=>e.push(x.url()));
await p.goto('http://localhost:8123/g/');await p.evaluate(()=>navigator.serviceWorker.ready);await p.waitForTimeout(800);
const cdp=await c.newCDPSession(p);console.log('install problems',JSON.stringify((await cdp.send('Page.getInstallabilityErrors')).installabilityErrors),'manifest errors',JSON.stringify((await cdp.send('Page.getAppManifest')).errors));
await new Promise(r=>{s.close(r);s.closeAllConnections()});await p.reload();await p.tap?.call;await p.click('.go');console.log('offline map nodes',await p.locator('.node').count(),'font',await p.evaluate(()=>[...document.fonts].filter(f=>f.status==='loaded').length),e);await b.close()})
