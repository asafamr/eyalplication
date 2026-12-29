import json,re
import art as A
from art import *
def var(s): 
    for a,b in (('#d6dff0','--m1'),('#a9b8d6','--m2'),('#2f6bff','--t1'),('#1f4fd0','--t2')): s=s.replace(f'"{a}"',f'"var({b},{a})"')
    return s
def grp(b,sw=6): return at(0,0,1,b,sw=sw)
def empty(n):
    d={1:'M0,-56L42,-18L28,48H-28L-42,-18Z',2:'M-30,-54H30L56,-14L0,60L-56,-14Z',3:'M0,-66L20,-26L64,-20L32,12L40,58L0,36L-40,58L-32,12L-64,-20L-20,-26Z'}[n]
    return f'<path d="{d}" fill="#e9e2d2" stroke-dasharray="12 12"/>'
H='M0,44C-46,12 -52,-6 -52,-18C-52,-46 -16,-52 0,-26C16,-52 52,-46 52,-18C52,-6 46,12 0,44Z'
frog=shadow(54)+shaded('M-54,0C-66,-50 -40,-84 0,-84C40,-84 66,-50 54,0Q0,10 -54,0Z','#6fd34f','#46a834','M26,-90C46,-50 40,-20 20,10H80V-90Z')+'<circle cx="-28" cy="-84" r="18" fill="#6fd34f"/><circle cx="28" cy="-84" r="18" fill="#6fd34f"/>'+eyes([(-28,-84),(28,-84)],'open',8)+'<path d="M-32,-46Q0,-20 32,-46" fill="none"/>'
rays='<rect x="-500" y="-500" width="1000" height="1000" fill="#2f6bff"/>'+''.join('<path d="M0,0L%.0f,%.0fL%.0f,%.0fZ" fill="#5a8bff"/>'%(720*math.cos(k*math.pi/7),720*math.sin(k*math.pi/7),720*math.cos(k*math.pi/7+.22),720*math.sin(k*math.pi/7+.22)) for k in range(14))+'<circle r="105" fill="#7ea4ff"/>'
K='-165 -360 310 372'
art={'knight_idle':(K,var(grp(knight()))),'knight_happy':(K,var(grp(knight(-24,'happy')))),'knight_strike':(K,var(grp(knight(-66,'fierce',lean=-7)))),
'butzi':('-150 -270 300 285',grp(butzi())),'butzi_dizzy':('-150 -270 300 285',grp(butzi('dizzy',True))),'kotzon':('-140 -275 280 290',grp(kotzon())),'salon':('-172 -255 344 272',grp(salon())),'dragon':('-245 -395 490 412',grp(dragon())),'king':('-210 -425 420 442',grp(shadowking())),
'chest':('-88 -165 176 175',grp(chest())),'chest_open':('-88 -165 176 175',grp(chest(True))),'frog':('-62 -108 124 124',grp(frog)),
'heart':('-60 -56 120 112',grp(shaded(H,'#f2453d','#c22a35','M14,-60C40,-20 20,20 0,50H60V-60Z'),9)),'heart0':('-60 -56 120 112',grp(f'<path d="{H}" fill="#e4dccb"/>',9)),
'sword':('-75 -75 150 150',grp('<g transform="rotate(45) translate(0 56)">'+sword()+'</g>')),
'shield':('-48 -60 96 120',grp(shaded('M-36,-50Q0,-38 36,-50V-6C36,26 16,44 0,54C-16,44 -36,26 -36,-6Z','#ffc531','#e59b17','M0,-60H50V60H0Z')+'<path d="M8,-34L-20,4H-2L-10,34L22,-8H3Z" fill="#fff"/>')),
'star':('-26 -26 52 52',grp(star(0,0,22),4)),'rays':('-500 -500 1000 1000',rays)}
for n in(1,2,3): art[f'gem{n}']=('-72 -74 144 144',grp(gem(n)));art[f'hole{n}']=('-72 -74 144 144',grp(empty(n)))
js='{\n'+',\n'.join(f'{k}:{json.dumps(list(v))}' for k,v in art.items())+'\n}'
s=open('game.src.html').read();assert '/*ART*/{}' in s
open('index.html','w').write(s.replace('/*ART*/{}',js))
