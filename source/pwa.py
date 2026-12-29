import re,json,urllib.request,os
from art import *
s=open('index.html').read()
css=urllib.request.urlopen(urllib.request.Request('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&display=swap',headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'})).read().decode()
blocks=re.findall(r'/\* (hebrew|latin) \*/\s*(@font-face \{.*?\})',css,re.S);faces={}
for sub,b in blocks:
    u=re.search(r'url\((.*?)\)',b)[1];faces.setdefault(sub,(u,b))
assert len(faces)==2
out=''
for sub,(u,b) in faces.items():
    open(f'pwa/fredoka-{sub}.woff2','wb').write(urllib.request.urlopen(u).read())
    out+=re.sub(r'font-weight: \d+','font-weight: 500 700',b.replace(u,f'fredoka-{sub}.woff2'))+'\n'
s=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>','<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="icon-180.png">\n<link rel="icon" href="icon-192.png">\n<meta name="theme-color" content="#5fb545">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="אייל האביר">\n<meta name="robots" content="noindex">\n<style>\n'+out+'</style>',s)
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
s=s.replace('</body>',"<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js')</script>\n</body>")
open('pwa/index.html','w').write(s)
json.dump({"name":"אייל האביר","short_name":"אייל האביר","lang":"he","dir":"rtl","id":"./","start_url":"./","scope":"./","display":"fullscreen","display_override":["fullscreen","standalone"],"orientation":"any","background_color":"#5fb545","theme_color":"#5fb545","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open('pwa/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open('pwa/sw.js','w').write('''// Keeps the game playable offline. Fresh copy first, saved copy when there is no network.
const C='eyal-knight-v3',F=['./','index.html','manifest.webmanifest','fredoka-hebrew.woff2','fredoka-latin.woff2','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('eyal-knight-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
const save=(q,r)=>caches.open(C).then(c=>c.put(q,r));
const saved=q=>caches.open(C).then(c=>c.match(q,{ignoreSearch:true}));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return;
  const net=fetch(e.request).then(r=>{if(r.ok)e.waitUntil(save(e.request,r.clone()));return r});
  const slow=new Promise(r=>setTimeout(r,3000));
  e.waitUntil(net.catch(()=>{}));
  e.respondWith(Promise.race([net,slow]).catch(()=>{}).then(async r=>r&&r.ok?r:await saved(e.request)||r||net));
});
''')
rays=''.join('<path d="M256,270L%.0f,%.0fL%.0f,%.0fZ" fill="#5a8bff"/>'%(256+500*math.cos(k*math.pi/6),270+500*math.sin(k*math.pi/6),256+500*math.cos(k*math.pi/6+.26),270+500*math.sin(k*math.pi/6+.26)) for k in range(12))
open('icon.svg.html','w').write('<body style="margin:0"><svg width="512" height="512" viewBox="0 0 512 512"><rect width="512" height="512" fill="#2f6bff"/>'+rays+at(268,520,1.18,knight(-10,'happy'))+'</svg>')
