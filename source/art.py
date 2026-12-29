import math,random
INK='#23214a'
_n=[0]
def uid():
    _n[0]+=1; return f'c{_n[0]}'
def shaded(d,fill,shade,sd,extra=''):
    i=uid()
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{fill}" stroke="none"/><g clip-path="url(#{i})" stroke="none"><path d="{sd}" fill="{shade}"/>{extra}</g><path d="{d}" fill="none"/>'
def at(x,y,s,body,flip=False,sw=6,rot=0):
    f=f'{-s} {s}' if flip else f'{s}'
    r=f' rotate({rot})' if rot else ''
    return f'<g transform="translate({x} {y}) scale({f}){r}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round">{body}</g>'
def shadow(w): return f'<ellipse cx="0" cy="2" rx="{w}" ry="{w*.16:.0f}" fill="{INK}" opacity=".28" stroke="none"/>'
def sword():
    return '<path d="M-11,-20V-128L0,-152L11,-128V-20Z" fill="#eef4ff"/><path d="M2,-24V-140L10,-126V-24Z" fill="#b4c5e4" stroke="none"/><rect x="-7" y="-14" width="14" height="38" rx="5" fill="#8a4b2a"/><rect x="-32" y="-28" width="64" height="15" rx="7" fill="#ffc531"/><circle cx="0" cy="28" r="9" fill="#ffc531"/>'
def eyes(pts,mood='open',r=9,look=-2):
    o=''
    for x,y in pts:
        if mood=='happy': o+=f'<path d="M{x-r},{y+3}Q{x},{y-r-5} {x+r},{y+3}" fill="none" stroke-width="6"/>'
        elif mood=='dizzy': o+=f'<path d="M{x-r},{y-r}L{x+r},{y+r}M{x+r},{y-r}L{x-r},{y+r}" fill="none" stroke-width="6"/>'
        else: o+=f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.3:.1f}" fill="{INK}" stroke="none"/><circle cx="{x+look}" cy="{y-r*.5:.1f}" r="{r*.38:.1f}" fill="#fff" stroke="none"/>'
    return o
def knight(sw=-18,mood='open',gold=False,shield=True,lean=0):
    tun,tsh=('#2f6bff','#1f4fd0')
    met,msh=('#ffd45c','#eaa91f') if gold else ('#d6dff0','#a9b8d6')
    o=shadow(95)+f'<g transform="rotate({lean})">'
    o+=shaded('M-20,-156C50,-165 95,-120 138,-34C112,-44 100,-22 74,-26C50,-6 10,-14 -30,-30Z','#f2453d','#c22a35','M30,-150C60,-100 60,-40 50,0H150V-150Z')
    for x in(-30,26):
        o+=f'<rect x="{x-17}" y="-62" width="34" height="50" fill="{met}"/><path d="M{x-30},0C{x-32},-26 {x-10},-30 {x+18},-26V0Z" fill="{msh}"/>'
    o+=shaded('M-56,-56C-62,-110 -50,-152 0,-154C50,-152 62,-110 56,-56Q0,-38 -56,-56Z',tun,tsh,'M22,-160C40,-110 34,-70 20,-40H80V-160Z')
    o+=f'<path d="M-57,-84Q0,-68 57,-84L57,-68Q0,-51 -57,-68Z" fill="#8a4b2a"/><rect x="-22" y="-82" width="24" height="24" rx="5" fill="#ffc531"/>'
    o+=f'<circle cx="-14" cy="-113" r="20" fill="#ffc531" stroke-width="4"/><path d="M-14,-127l4.5,9 10,1.4 -7.2,7 1.7,9.9 -9,-4.7 -9,4.7 1.7,-9.9 -7.2,-7 10,-1.4z" fill="#fff" stroke="none"/>'
    if shield:
        o+=shaded('M30,-140Q64,-128 98,-140V-96C98,-64 80,-46 64,-38C48,-46 30,-64 30,-96Z','#ffc531','#e59b17','M64,-150H110V-30H64Z')
        o+='<path d="M72,-126L44,-88H62L54,-56L86,-98H67Z" fill="#fff" stroke-width="5"/>'
    o+=f'<path d="M-46,-134Q-74,-128 -90,-106" fill="none" stroke-width="34"/><path d="M-46,-134Q-74,-128 -90,-106" fill="none" stroke="{met}" stroke-width="22"/>'
    o+=f'<g transform="translate(-94 -102) rotate({sw})">{sword()}</g><circle cx="-94" cy="-102" r="17" fill="{msh}"/>'
    # head
    o+=shaded('M8,-296C10,-352 78,-362 112,-306C90,-314 84,-296 62,-300C56,-280 30,-276 12,-284Z','#f2453d','#c22a35','M30,-280C60,-330 80,-320 120,-300V-270H30Z')
    o+=shaded('M-84,-212C-86,-268 -48,-298 0,-298C48,-298 86,-268 84,-212C84,-164 50,-142 0,-142C-50,-142 -84,-164 -84,-212Z',met,msh,'M40,-300C66,-240 60,-180 30,-140H100V-300Z','<path d="M-62,-250C-52,-272 -34,-282 -16,-284" stroke="#fff" stroke-width="9" fill="none"/>')
    o+=shaded('M-70,-212C-72,-240 -50,-246 -12,-246C28,-246 48,-240 46,-212C46,-174 24,-156 -12,-156C-48,-156 -70,-174 -70,-212Z','#ffcfa3','#f2b080','M30,-250V-150H60V-250Z','<path d="M-80,-250H60V-226C40,-232 30,-218 14,-230C0,-216 -20,-220 -30,-230C-44,-214 -60,-222 -80,-214Z" fill="#6b3a20"/><circle cx="-54" cy="-184" r="11" fill="#ff9c8a"/><circle cx="30" cy="-184" r="11" fill="#ff9c8a"/>')
    o+=eyes([(-36,-203),(12,-203)],'happy' if mood=='happy' else 'open')
    if mood=='fierce': o+='<path d="M-52,-224L-28,-216M28,-224L4,-216" fill="none"/>'
    o+='<path d="M-32,-184Q-12,-158 8,-184Z" fill="#b3243a" stroke-width="5"/>' if mood!='open' else '<path d="M-30,-182Q-12,-166 6,-182" fill="none"/>'
    o+=f'<path d="M-84,-240Q-12,-262 84,-240" fill="none" stroke="{INK}" stroke-width="22"/><path d="M-82,-240Q-12,-262 82,-240" fill="none" stroke="#ffc531" stroke-width="11"/>'
    return o+'</g>'
def leaf(x,y,r,c='#57b947'): return f'<path transform="translate({x} {y}) rotate({r})" d="M0,0C10,-22 36,-24 50,-4C34,14 12,14 0,0Z" fill="{c}" stroke-width="5"/>'
def flag(x,y):
    return f'<path d="M{x},{y}V{y-130}" stroke-width="15" fill="none"/><path d="M{x},{y}V{y-130}" stroke="#c98b55" stroke-width="6" fill="none"/><path d="M{x},{y-128}C{x+30},{y-146} {x+50},{y-112} {x+86},{y-130}V{y-72}C{x+50},{y-56} {x+30},{y-88} {x},{y-70}Z" fill="#fff"/>'
def butzi(mood='open',fl=False):
    o=shadow(135)+'<path d="M-52,-176C-60,-206 -84,-214 -92,-236M-68,-206L-50,-226" fill="none" stroke-width="16"/><path d="M-52,-176C-60,-206 -84,-214 -92,-236M-68,-206L-50,-226" fill="none" stroke="#a8743f" stroke-width="6"/>'+leaf(-90,-236,-60)+leaf(-50,-228,-30)
    o+='<path d="M44,-176C54,-206 76,-212 80,-232" fill="none" stroke-width="16"/><path d="M44,-176C54,-206 76,-212 80,-232" fill="none" stroke="#a8743f" stroke-width="6"/>'+leaf(80,-232,-40)
    
    o+=shaded('M-124,0C-150,-40 -110,-70 -98,-116C-88,-172 -44,-194 4,-192C58,-190 92,-160 98,-112C106,-68 152,-42 126,0Q92,16 62,2Q30,20 0,4Q-34,20 -62,2Q-94,16 -124,0Z','#a9683f','#824a2d','M50,-200C80,-120 70,-50 40,20H160V-200Z','<path d="M-70,-128C-60,-152 -44,-164 -26,-168" stroke="#d3986a" stroke-width="13" stroke-linecap="round" fill="none"/><circle cx="-76" cy="-40" r="12" fill="#824a2d"/><circle cx="-46" cy="-24" r="7" fill="#824a2d"/><circle cx="76" cy="-50" r="11" fill="#6a3a22"/>')
    if mood=='dizzy': o+=eyes([(-36,-116),(36,-116)],'dizzy',13)+'<path d="M-24,-66Q-12,-80 0,-66T24,-66" fill="none"/>'
    else:
        o+='<circle cx="-34" cy="-116" r="32" fill="#fff"/><circle cx="42" cy="-120" r="23" fill="#fff"/>'+eyes([(-26,-112),(46,-117)],'open',11)
        o+='<path d="M-72,-158L-20,-144M72,-152L30,-146" fill="none" stroke-width="9"/><path d="M-46,-70Q4,-52 56,-72Q44,-22 4,-22Q-34,-24 -46,-70Z" fill="#4a1830"/><path d="M-30,-66L-20,-46L-8,-62ZM18,-62L30,-44L40,-67Z" fill="#fff" stroke-width="4"/>'
    if fl:o+='<g transform="scale(-1 1)">'+flag(112,-36)+'</g><circle cx="-112" cy="-44" r="17" fill="#a9683f"/>'
    return o
def kotzon():
    pts=[]
    N=17
    for i in range(N*2):
        a=math.pi*2*i/(N*2)-math.pi/2; r=132 if i%2==0 else 98
        pts.append(f'{r*math.cos(a):.0f},{-118+r*math.sin(a)*.95:.0f}')
    o=shadow(120)+'<path d="M-66,2C-70,-24 -20,-24 -22,2ZM22,2C20,-24 70,-24 66,2Z" fill="#ff9d3c"/>'
    o+=shaded('M'+'L'.join(pts)+'Z','#2fae8f','#1c8273','M40,-260C90,-150 70,-50 20,20H160V-260Z')
    o+='<ellipse cx="-4" cy="-104" rx="76" ry="68" fill="#bdf0cf"/><path d="M-60,-140L-16,-122M52,-140L8,-122" fill="none" stroke-width="9"/>'+eyes([(-34,-108),(26,-108)],'open',12)
    o+='<path d="M-34,-74Q-4,-92 26,-74" fill="none"/><path d="M-24,-77L-18,-62L-10,-81M4,-81L12,-62L17,-77" fill="#fff" stroke-width="4"/>'
    for a in range(0,360,72): o+=f'<ellipse cx="0" cy="-19" rx="12" ry="16" fill="#ff6fa3" stroke-width="5" transform="translate(4 -240) rotate({a})"/>'
    return o+'<circle cx="4" cy="-240" r="11" fill="#ffc531" stroke-width="5"/>'
def salon():
    o=shadow(150)
    o+=shaded('M-150,-20L-168,-96L-128,-132L-92,-104L-88,-30L-118,-4Z','#8d8fb5','#686a94','M-120,-140L-80,0H-60V-140Z')
    o+=shaded('M92,-104L128,-134L168,-98L152,-18L118,-4L88,-30Z','#8d8fb5','#686a94','M130,-140L120,0H180V-140Z')
    o+='<path d="M-74,2L-78,-44H-14L-12,2ZM14,2L16,-44H78L76,2Z" fill="#686a94"/>'
    o+=shaded('M-92,-46L-104,-150L-66,-226L10,-248L84,-218L106,-140L90,-44L0,-30Z','#a3a5cb','#7577a3','M40,-250L56,-150L30,-20H120V-250Z','<path d="M-88,-150L-58,-214L4,-234L-20,-206L-54,-190Z" fill="#c9cbe6"/>')
    o+='<path d="M-68,-226L10,-248L84,-218C80,-196 66,-206 56,-216C46,-190 24,-202 14,-222C0,-200 -20,-206 -26,-218C-38,-200 -58,-204 -68,-226Z" fill="#7ccf52"/>'
    o+='<path d="M-68,-172L-16,-158L-22,-132L-60,-138ZM68,-172L18,-158L24,-132L60,-138Z" fill="#ffe14d"/>'+eyes([(-36,-148),(40,-148)],'open',7)
    return o+'<path d="M-46,-96L-22,-84L0,-96L22,-84L48,-96L42,-70H-40Z" fill="#3b2b52"/><path d="M62,-116L78,-98L70,-80M-86,-88L-72,-74" fill="none" stroke-width="5"/>'
def dragon():
    o=shadow(190)
    for s in(1,-1):
        o+=f'<g transform="scale({s} 1)"><path d="M54,-190C110,-300 190,-330 236,-320C216,-286 226,-262 240,-236C206,-240 190,-220 192,-192C160,-200 140,-180 134,-150C110,-160 80,-150 60,-130Z" fill="#7b2ff0"/><path d="M60,-170C110,-240 160,-290 236,-320M70,-160C120,-200 150,-206 192,-192" fill="none" stroke-width="5"/></g>'
    o+='<path d="M80,-20C150,10 200,-10 196,-62C194,-80 176,-86 170,-72C168,-44 130,-50 90,-70Z" fill="#e8432e"/><path d="M170,-68L166,-112L190,-94L212,-108L198,-62Z" fill="#ffc531"/>'
    o+='<path d="M-100,2C-108,-34 -34,-38 -28,2ZM28,2C34,-38 108,-34 100,2Z" fill="#c22a35"/>'
    o+=shaded('M-98,-14C-128,-90 -92,-190 0,-196C92,-190 128,-90 98,-14Q0,10 -98,-14Z','#f25a35','#c93527','M50,-200C80,-110 70,-40 50,10H140V-200Z')
    o+='<path d="M-56,-10C-72,-70 -44,-130 0,-132C44,-130 72,-70 56,-10Q0,4 -56,-10Z" fill="#ffd67a"/><path d="M-60,-46Q0,-32 60,-46M-56,-82Q0,-68 56,-82" fill="none" stroke-width="5"/>'
    o+='<path d="M-62,-306C-90,-330 -92,-366 -72,-388C-66,-360 -48,-346 -28,-334ZM62,-306C90,-330 92,-366 72,-388C66,-360 48,-346 28,-334Z" fill="#fff0c9"/><path d="M-20,-334L-10,-372L4,-346L20,-370L24,-332Z" fill="#ffc531"/>'
    o+=shaded('M-88,-250C-94,-310 -50,-340 0,-340C50,-340 94,-310 88,-250C104,-220 88,-168 0,-168C-88,-168 -104,-220 -88,-250Z','#f25a35','#c93527','M46,-345C76,-280 70,-200 40,-160H110V-345Z')
    o+='<path d="M-70,-296L-16,-274L-22,-250C-44,-240 -66,-256 -70,-296ZM70,-296L16,-274L22,-250C44,-240 66,-256 70,-296Z" fill="#ffe14d"/>'+eyes([(-38,-264),(38,-264)],'open',7)
    return o+'<circle cx="-16" cy="-232" r="5" fill="#23214a" stroke="none"/><circle cx="16" cy="-232" r="5" fill="#23214a" stroke="none"/><path d="M-66,-214Q0,-194 66,-214Q50,-176 0,-176Q-50,-176 -66,-214Z" fill="#4a1830"/><path d="M-50,-209L-40,-190L-28,-204ZM28,-204L40,-190L50,-209Z" fill="#fff" stroke-width="4"/>'
GEM={1:('#3ecf8e','#1f9c6b','#a6f5cf'),2:('#38b6ff','#1c7fd6','#b5e6ff'),3:('#ffc531','#ef9412','#fff0ad')}
def num(n,y=16,s=54,c='#fff'): return f'<text x="0" y="{y}" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="700" font-size="{s}" fill="{c}" stroke="{INK}" stroke-width="9" paint-order="stroke">{n}</text>'
def gem(n,empty=False):
    a,b,c=GEM[n]
    d={1:'M0,-56L42,-18L28,48H-28L-42,-18Z',2:'M-30,-54H30L56,-14L0,60L-56,-14Z',3:'M0,-66L20,-26L64,-20L32,12L40,58L0,36L-40,58L-32,12L-64,-20L-20,-26Z'}[n]
    if empty: return f'<path d="{d}" fill="#fff" fill-opacity=".35" stroke-dasharray="10 11"/>'
    return shaded(d,a,b,'M6,-70L16,70H80V-70Z',f'<path d="M-70,-20L-10,-70L-14,-34L-50,4Z" fill="{c}"/>')+num(n,18,50)
def book(n):
    a,b,c=GEM[n]; h=46+n*8
    o=''.join('<path d="M%d,%d Q0,%d %d,%d" fill="none"/>'%(-40,h-4-i*7,h+2-i*7,40,h-4-i*7) for i in range(0))
    return o+f'<rect x="-44" y="{-h+8}" width="96" height="{h*2-4}" rx="8" fill="#fff6df"/>'+shaded(f'M-52,{-h}H40Q48,{-h} 48,{-h+8}V{h-14}Q48,{h-6} 40,{h-6}H-52Z',a,b,f'M-52,{-h}H-32V{h}H-52Z')+(f'<path d="M-32,{-h+14}H34V{h-20}H-32Z" fill="none" stroke="{c}" stroke-width="5"/>' if n>1 else '')+(f'<path d="M20,{-h}V{-h-26}L30,{-h-14}L40,{-h-26}V{-h}Z" fill="#f2453d"/>' if n==3 else '')+f'<g transform="translate(4 0)">{num(n,16,48)}</g>'
def pet(n):
    a,b,c=GEM[n]; s=.62+.19*n
    o=f'<g transform="translate(0 56) scale({s})">'+shadow(60)
    if n==3: o+=f'<path d="M-46,-70C-90,-120 -120,-110 -128,-84C-104,-84 -100,-62 -80,-44ZM46,-70C90,-120 120,-110 128,-84C104,-84 100,-62 80,-44Z" fill="#fff"/>'
    if n>=2: o+=f'<path d="M-44,-96L-54,-138L-18,-114ZM44,-96L54,-138L18,-114Z" fill="{b}"/>'
    o+=shaded('M-60,0C-76,-60 -52,-116 0,-116C52,-116 76,-60 60,0Q0,14 -60,0Z',a,b,'M26,-120C50,-70 44,-20 24,20H90V-120Z')
    o+=eyes([(-22,-76),(22,-76)],'open',9)+'<path d="M-10,-60Q0,-50 10,-60" fill="none"/>'
    if n==3:o+='<path d="M-32,-112L-36,-150L-14,-134L0,-158L14,-134L36,-150L32,-112Z" fill="#ffc531"/>'
    if n==1:o+='<path d="M0,-116Q2,-136 14,-140" fill="none"/>'+leaf(8,-138,-20)
    return o+num(n,-6,40)+'</g>'
def chest(opened=False,g=None):
    if not opened:
        return shadow(80)+shaded('M-74,-52H74V0H-74Z','#b96a34','#8a4b2a','M20,-60H80V10H20Z')+shaded('M-78,-52C-78,-108 -50,-116 0,-116C50,-116 78,-108 78,-52Z','#d6843f','#a85c2c','M24,-120C44,-90 40,-60 36,-50H90V-120Z','<path d="M-62,-78C-58,-96 -46,-102 -30,-104" stroke="#f2b06c" stroke-width="8" fill="none"/>')+'<path d="M-52,0V-112M52,0V-112" stroke-width="17" fill="none"/><path d="M-52,-2V-106M52,-2V-106" stroke="#ffc531" stroke-width="7" fill="none"/><rect x="-18" y="-70" width="36" height="38" rx="8" fill="#ffc531"/><circle cx="0" cy="-54" r="5" fill="#23214a" stroke="none"/><path d="M0,-54V-43" stroke-width="5"/>'
    o=shadow(80)+('<path d="M-60,-58L-130,-270H130L60,-58Z" fill="#fff3b0" opacity=".5" stroke="none"/>' if g else '')+shaded('M-78,-60C-84,-120 -64,-150 0,-150C64,-150 84,-120 78,-60Z','#7a3f22','#5e2e19','M24,-160H90V-50H24Z')+'<ellipse cx="0" cy="-58" rx="76" ry="18" fill="#ffe89a"/>'
    if g:o+=f'<g transform="translate(0 -175)">{gem(g)}</g>'
    return o+shaded('M-78,-56H78V0H-78Z','#b96a34','#8a4b2a','M20,-60H80V10H20Z')+'<path d="M-52,0V-54M52,0V-54" stroke-width="17"/><path d="M-52,-2V-52M52,-2V-52" stroke="#ffc531" stroke-width="7"/>'
def tree(x,y,s,c1,c2,tr):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22,6C-12,-40 -14,-110 -20,-180H20C14,-110 14,-40 26,6Z" fill="{tr}"/><path d="M-4,-90L-52,-140M4,-110L46,-160" stroke="{tr}" stroke-width="13"/><path d="M-120,-190C-150,-250 -100,-300 -70,-296C-60,-360 40,-370 60,-306C110,-310 150,-250 116,-200C104,-150 40,-140 0,-160C-40,-136 -106,-146 -120,-190Z" fill="{c1}"/><path d="M-60,-170C10,-180 60,-230 62,-304C110,-310 150,-250 116,-200C104,-150 40,-140 0,-160C-20,-150 -40,-150 -60,-170Z" fill="{c2}"/></g>'
def pine(x,y,s,c): return f'<path transform="translate({x} {y}) scale({s})" d="M0,-300C16,-250 40,-220 62,-200H36C56,-160 80,-130 100,-112H62C80,-70 110,-40 128,-20H-128C-110,-40 -80,-70 -62,-112H-100C-80,-130 -56,-160 -36,-200H-62C-40,-220 -16,-250 0,-300Z" fill="{c}"/>'
def bush(x,y,s,c): return f'<path transform="translate({x} {y}) scale({s})" d="M-150,40C-170,-20 -120,-50 -90,-40C-80,-90 -20,-100 0,-64C30,-104 90,-80 88,-40C130,-50 170,-10 150,40Z" fill="{c}"/>'
def tufts(rnd,n,y0,y1,c): return ''.join((lambda x,y:f'<path d="M{x-9},{y}L{x-13},{y-15}L{x-3},{y-7}L{x},{y-22}L{x+5},{y-7}L{x+14},{y-14}L{x+9},{y}Z" fill="{c}"/>')(rnd.randint(20,1260),rnd.randint(y0,y1)) for _ in range(n))
P={'day':dict(sky=('#8fe0f5','#e4f9d8'),far='#a9dfb8',mid='#6fc48d',c1='#3fa65a',c2='#2b8550',tr='#7a4a35',g=('#8fd65a','#5fb545'),t='#4a9c3c',p='#f0d493',b='#1f6b4a',sun='#fff8c9'),
 'dusk':dict(sky=('#6a4bd8','#ff9f7a'),far='#c5749f',mid='#8a4c98',c1='#5b3a8e',c2='#43296f',tr='#35205a',g=('#7d67c4','#54429a'),t='#4b3a8c',p='#c9a3d6',b='#2b1c56',sun='#ffe2a0')}
def forest(k='day',seed=1,path=True):
    p=P[k];r=random.Random(seed);i=uid()
    o=f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["sky"][0]}"/><stop offset="1" stop-color="{p["sky"][1]}"/></linearGradient><linearGradient id="{i}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["g"][0]}"/><stop offset="1" stop-color="{p["g"][1]}"/></linearGradient></defs><rect width="1280" height="720" fill="url(#{i})"/>'
    o+=f'<circle cx="640" cy="230" r="190" fill="{p["sun"]}" opacity=".35"/><circle cx="640" cy="230" r="110" fill="{p["sun"]}" opacity=".7"/>'
    o+=f'<path d="M0,360C160,250 300,330 440,300C620,240 760,340 900,290C1060,240 1180,300 1280,270V560H0Z" fill="{p["far"]}"/>'
    for x in range(-20,1320,95): o+=pine(x+r.randint(-20,20),470,r.uniform(.6,.95),p['mid'])
    o+=f'<path d="M0,452Q320,414 640,440T1280,440V720H0Z" fill="url(#{i}g)"/>'
    if path:o+=f'<path d="M600,436C660,490 420,540 300,720H980C900,560 700,520 660,436Z" fill="{p["p"]}"/>'
    for x,y,s in((70,500,1.15),(270,470,.8),(1020,470,.8),(1215,510,1.2)): o+=tree(x,y,s,p['c1'],p['c2'],p['tr'])
    o+=tufts(r,24,500,700,p['t'])
    return o+bush(40,712,1,p['b'])+bush(1250,716,1.1,p['b'])
def star(x,y,r,c='#ffc531'):
    q=' '.join(f'{x+(r if i%2==0 else r*.45)*math.sin(math.pi*i/5):.1f},{y-(r if i%2==0 else r*.45)*math.cos(math.pi*i/5):.1f}' for i in range(10))
    return f'<polygon points="{q}" fill="{c}"/>'
def castle(): 
    o=''
    def tower(x,w,h,roof): 
        return shaded(f'M{x-w/2},0V{-h}H{x+w/2}V0Z','#f4e6ff','#c9b2ea',f'M{x+w*.12},0V{-h-9}H{x+w}V0Z')+shaded(f'M{x-w*.68},{-h}Q{x-w*.1},{-h-w*.5} {x},{-h-w*1.5}Q{x+w*.1},{-h-w*.5} {x+w*.68},{-h}Z',roof,'#b92747',f'M{x+w*.1},{-h}V{-h-w*2}H{x+w}V{-h}Z')+f'<path d="M{x-9},{-h+62}V{-h+38}Q{x},{-h+24} {x+9},{-h+38}V{-h+62}Z" fill="#ffd95e" stroke-width="4"/>'
    o+=tower(-120,60,150,'#f0567a')+tower(120,60,150,'#f0567a')+tower(0,84,230,'#f0567a')
    return o+shaded('M-160,0V-100H-136V-84H-112V-100H-88V-84H-64V-100H-40V-84H-16V-100H16V-84H40V-100H64V-84H88V-100H112V-84H136V-100H160V0Z','#e6d3fb','#bda2e2','M40,0V-110H170V0Z')+'<path d="M-32,0V-42Q0,-78 32,-42V0Z" fill="#8a4b2a"/><path d="M0,0V-58" stroke-width="4"/>'
def shadowking():
    o=shadow(170)
    for s in(1,-1):
        o+=f'<g transform="scale({s} 1)"><path d="M70,-200C130,-214 168,-170 172,-112" fill="none" stroke-width="50"/><path d="M70,-200C130,-214 168,-170 172,-112" fill="none" stroke="#4a37a0" stroke-width="38"/><path d="M146,-112C140,-84 144,-66 152,-52L164,-76L174,-46L184,-76L198,-54C204,-80 202,-98 196,-114Z" fill="#5dffe0"/></g>'
    o+=shaded('M-118,-6C-140,-90 -124,-190 -70,-226H70C124,-190 140,-90 118,-6L84,-32L52,2L18,-28L-16,4L-50,-28L-84,2Z','#4a37a0','#2f2170','M36,-230C80,-150 80,-70 50,10H150V-230Z')
    o+=f'<path d="M-30,-128L6,-128L-10,-92H22L-26,-36L-12,-78H-42Z" fill="#5dffe0" stroke-width="5"/>'
    o+=shaded('M-100,-226C-112,-316 -60,-352 0,-352C60,-352 112,-316 100,-226C92,-176 40,-160 0,-160C-40,-160 -92,-176 -100,-226Z','#4a37a0','#2f2170','M50,-360C90,-290 80,-210 50,-150H130V-360Z')
    o+='<path d="M-74,-232C-80,-296 -44,-318 0,-318C44,-318 80,-296 74,-232C66,-194 34,-182 0,-182C-34,-182 -66,-194 -74,-232Z" fill="#140d33"/>'
    for x,y,r in((-34,-252,15),(34,-252,15),(0,-272,12),(-54,-280,7),(54,-280,7)): o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5dffe0" stroke="none"/><ellipse cx="{x}" cy="{y}" rx="{r*.3:.1f}" ry="{r*.75:.1f}" fill="#140d33" stroke="none"/>'
    o+='<path d="M-44,-222L-28,-210L-14,-222L0,-210L14,-222L28,-210L44,-222C40,-198 20,-192 0,-192C-20,-192 -40,-198 -44,-222Z" fill="#fff" stroke="none"/>'
    o+=shaded('M-78,-330L-96,-402L-54,-372L-36,-420L0,-376L36,-420L54,-372L96,-402L78,-330Q0,-352 -78,-330Z','#ffc531','#ef9412','M20,-430V-320H110V-430Z')
    return o+'<circle cx="0" cy="-358" r="9" fill="#f2453d" stroke-width="4"/>'
