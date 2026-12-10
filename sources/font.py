# Fonte "Arcos": alfabeto modular cortado da fachada dos Arcos da Lapa.
# Unidades de desenho: altura-x = 100, y para cima, linha de base 0. Fonte em UPM 1000 (escala 5).
import math
from shapely.geometry import Polygon, Point, box, LineString
from shapely.ops import unary_union
from shapely import affinity
from shapely.geometry.polygon import orient

X=100; S=26; R=35; ASC=140; DESC=-60; RO=R+S           # arco: vão 70, aro 26, raio externo 61
CY=X-RO                                                # centro do arco do n (39)
RES=64

def rect(x0,y0,x1,y1): return box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))
def disk(cx,cy,r): return Point(cx,cy).buffer(r,RES)
def ring(cx,cy,ro,ri): return disk(cx,cy,ro).difference(disk(cx,cy,ri))
def ell(cx,cy,rx,ry): return affinity.scale(disk(0,0,1),rx,ry,origin=(0,0)).buffer(0) if False else affinity.translate(affinity.scale(Point(0,0).buffer(1,RES),rx,ry,origin=(0,0)),cx,cy)
def sector(cx,cy,r,a0,a1):
    pts=[(cx,cy)]+[(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in [a0+(a1-a0)*k/90 for k in range(91)]]
    return Polygon(pts)
def U(*g): return unary_union([x for x in g if x is not None])
def T(g,dx=0,dy=0): return affinity.translate(g,dx,dy)
def flipv(g,y=X/2): return affinity.scale(g,1,-1,origin=(0,y))
def fliph(g,x): return affinity.scale(g,-1,1,origin=(x,0))
def rot180(g,cx,cy): return affinity.rotate(g,180,origin=(cx,cy))
def bar(p,q,w):  # traço reto de espessura w, pontas retas
    return LineString([p,q]).buffer(w/2,cap_style=2)

# ---- peças ----
def arch(x0=0,top=X,base=0):
    # o "n": aro redondo por fora e por dentro, concêntrico ao vão do arco de baixo
    cx=x0+RO; cy=top-RO
    out=U(rect(x0,base,x0+2*RO,cy),disk(cx,cy,RO).intersection(rect(x0,cy,x0+2*RO,top)))
    cnt=U(rect(x0+S,base-1,x0+S+2*R,cy),disk(cx,cy,R))
    return out.difference(cnt)
def dot(cx,cy,r=13): return disk(cx,cy,r)
FURO=X/2-S                                                # furo do "o" (40% da altura-x), aprovado
def bowl(cx=50,cy=50): return ring(cx,cy,50,FURO)
def hookdown(cx,ro=50,ri=24,xmin=None,cy=-10):
    g=ring(cx,cy,ro,ri).intersection(rect(cx-ro-1,cy-ro-1,cx+ro+1,cy))
    if xmin is not None: g=g.intersection(rect(xmin,cy-ro-1,cx+ro+1,cy))
    return g
def capital(cx,y=X,r=R,w=S):
    # capitel do pilar: barra no alto com a curva do arco descendo para os dois lados
    xl=cx-w/2; xr=cx+w/2; yb=y-S
    g=rect(xl-r,yb,xr+r,y)
    g=U(g,rect(xl-r,yb-r,xl,yb).difference(disk(xl-r,yb-r,r)))
    g=U(g,rect(xr,yb-r,xr+r,yb).difference(disk(xr+r,yb-r,r)))
    return g

G={}; ADV={}
def add(ch,g,adv=None):
    g=g.buffer(0)
    minx,_,maxx,_=g.bounds
    g=T(g,-minx,0); w=maxx-minx
    G[ch]=g; ADV[ch]=adv if adv is not None else w

n=arch()
add('n',n)
add('h',U(n,rect(0,0,S,ASC)))
add('m',U(arch(0),arch(2*RO-S)))
u=rot180(n,RO,X/2); add('u',u)
add('w',U(rot180(arch(0),RO,X/2),T(rot180(arch(0),RO,X/2),2*RO-S)))
# r: mantém o ombro reto (aprovado)
add('r',rect(0,0,64,X).difference(U(disk(61,CY,R),rect(S,-1,96,CY),rect(61,-1,65,X-S))))
a=U(disk(50,50,50),rect(50,0,100,X)).difference(disk(50,50,FURO)); add('a',a)
add('o',bowl())
add('i',U(rect(0,0,S,X),dot(S/2,ASC-13)))
add('l',rect(0,0,S,ASC))
add('t',U(rect(R,0,R+S,128),capital(R+S/2)))
b=U(disk(50,50,50),rect(0,0,50,X),rect(0,0,S,ASC)).difference(disk(50,50,FURO)); add('b',b)
d=U(disk(50,50,50),rect(50,0,100,X),rect(100-S,0,100,ASC)).difference(disk(50,50,FURO)); add('d',d)
add('p',U(disk(50,50,50),rect(0,0,50,X),rect(0,DESC,S,X)).difference(disk(50,50,FURO)))
add('q',U(disk(50,50,50),rect(50,0,100,X),rect(100-S,DESC,100,X)).difference(disk(50,50,FURO)))
add('g',U(disk(50,50,50),rect(50,0,100,X),rect(100-S,-10,100,X),hookdown(50,xmin=12)).difference(disk(50,50,FURO)))
add('y',U(u,rect(2*RO-S,-10,2*RO,X),hookdown(2*RO-50,xmin=2*RO-50-38)))
add('j',U(rect(0,-10,S,X),hookdown(S-50,xmin=S-50-38),dot(S/2,ASC-13)))
# c, e: anel com aro igual ao das hastes
cring=ring(50,50,50,24)
add('c',cring.difference(sector(50,50,60,-38,38)))
add('e',U(cring,rect(24,38,98,38+S)).difference(U(sector(50,50,60,-42,0).intersection(rect(0,-20,120,40)),rect(52,37.9,120,38))))
# s: dois meio-anéis empilhados
def s_glyph(W=88,tv=S,th=S,H=X):
    ry=(H+tv)/4; rx=W/2; cx=W/2; cyT=H-ry; cyB=cyT-2*ry+tv
    eo=lambda cy: ell(cx,cy,rx,ry).difference(ell(cx,cy,rx-th,ry-tv))
    top=eo(cyT).difference(rect(cx,cyT-ry-1,W+1,cyT))
    bot=eo(cyB).difference(rect(-1,cyB,cx,cyB+ry+1))
    return U(top,bot)
add('s',s_glyph())
add('f',U(rect(R,0,R+S,ASC-RO),arch(R,top=ASC).intersection(rect(R,ASC-RO,R+RO+14,ASC)),capital(R+S/2)))
add('k',U(rect(0,0,S,ASC),bar((S-4,42),(92,X),S).intersection(rect(0,0,200,X)),bar((40,52),(96,0),S).intersection(rect(0,0,200,X))))
V=U(bar((0,X+20),(48,-20),S),bar((96,X+20),(48,-20),S)).intersection(rect(-50,0,200,X))
add('v',V)
add('x',U(bar((0,X+10),(90,-10),S),bar((90,X+10),(0,-10),S)).intersection(rect(-50,0,200,X)))
add('z',U(rect(0,X-S,86,X),rect(0,0,86,S),bar((80,X-S/2),(6,S/2),S)).intersection(rect(0,0,86,X)))

# ---- números (altura das ascendentes) ----
H=ASC
def stadium(w,h,ro,ri):  # anel em forma de arco duplo (topo e base redondos)
    r=w/2; o=U(disk(r,r,r),disk(r,h-r,r),rect(0,r,w,h-r))
    i=U(disk(r,r,r-(ro)),disk(r,h-r,r-ro),rect(ro,r,w-ro,h-r))
    return o.difference(i)
add('0',stadium(100,H,S,0))
add('1',U(rect(30,0,30+S,H),rect(0,H-S,30,H)))
top2=ring(50,H-50,50,24).intersection(rect(-1,H-50,101,H+1))
add('2',U(top2,bar((87,H-50),(13,S/2),S).intersection(rect(0,0,100,H-50)),rect(0,0,100,S)))
def eo(cx,cy,rx,ry,tx,ty): return ell(cx,cy,rx,ry).difference(ell(cx,cy,rx-tx,ry-ty))
ry3=(H+S)/4; cyT3=H-ry3; cyB3=ry3
t3=eo(46,cyT3,46,ry3,S,S).difference(rect(-1,cyT3-ry3-1,46,cyT3))
b3=eo(48,cyB3,48,ry3,S,S).difference(rect(-1,cyB3,48,cyB3+ry3+1))
add('3',U(t3,b3))
add('4',U(bar((62,H),(0,44),S),rect(0,30,100,30+S),rect(62,0,62+S,H)).intersection(rect(0,0,200,H)))
b5=eo(48,46,48,46,S,S).difference(rect(-1,46,48,93))
add('5',U(rect(4,H-S,94,H),rect(4,66,4+S,H),b5,rect(4,92-S,48,92)))
six=U(ring(50,50,50,50-S),rect(0,50,S,95),ring(50,95,50,24).intersection(rect(0,95,82,H)))
add('6',six)
add('9',rot180(six,50,H/2))
add('7',U(rect(0,H-S,100,H),bar((100-S/2,H-S/2),(30,0),S)).intersection(rect(0,0,100,H)))
add('8',U(ring(50,H-38,40,40-S),ring(50,46,46,46-S)))

# ---- pontuação ----
add('.',dot(13,13)); add(',',U(dot(13,13),bar((13,13),(2,-26),S).intersection(rect(-20,-30,26,13))))
add(':',U(dot(13,13),dot(13,X-13))); add(';',U(G[','],dot(13,X-13)))
add('!',U(rect(0,40,S,ASC),dot(13,13)))
qm=U(ring(46,ASC-36,46,46-S).intersection(rect(-1,ASC-36,100,ASC+1)),ring(46,ASC-36,46,46-S).intersection(rect(46,ASC-60,100,ASC-36)),rect(33,40,59,ASC-60),dot(46,13))
add('?',qm.difference(rect(-1,ASC-60,33,ASC-36)))
ap=rect(0,ASC-40,S,ASC)                                    # ' e " retos (de máquina) continuam
# v0.4: aspas tipográficas = a vírgula (furo + rabicho) levada ao topo da ascendente
cq=T(G[','],0,ASC-26); cqi=rot180(cq,cq.centroid.x,cq.centroid.y)
add("'",ap); add('’',cq); add('‘',cqi)
add('"',U(ap,T(ap,40))); add('“',U(cqi,T(cqi,36))); add('”',U(cq,T(cq,36)))
add('-',rect(0,37,60,37+S)); add('–',rect(0,37,100,37+S)); add('—',rect(0,37,200,37+S))
add('(',ring(70,50,90,64).intersection(rect(-20,DESC+10,30,ASC))); add(')',fliph(G['('],G['('].bounds[2]/2))
add('/',bar((80,ASC+5),(0,DESC+5),S).intersection(rect(-20,DESC,100,ASC)))
add('+',U(rect(0,37,90,63),rect(32,-5,58,105))); add('=',U(rect(0,14,90,14+S),rect(0,60,90,60+S)))
add('@',U(ring(70,40,70,44),ring(70,40,36,10),rect(80,10,106,76)).intersection(rect(0,-30,140,ASC)))
add('&',U(ring(46,ASC-36,38,38-S),ring(50,46,46,46-S).difference(rect(60,40,120,100)),bar((30,90),(100,0),S)).intersection(rect(0,0,130,ASC)))
add('%',U(ring(30,ASC-30,30,4),ring(100,30,30,4),bar((120,ASC),(10,0),S).intersection(rect(0,0,120,ASC))))
add('#',U(rect(18,0,18+S,ASC-20),rect(62,0,62+S,ASC-20),rect(0,26,106,26+S),rect(0,70,106,70+S)))

# ---- acentos (peças: barra inclinada, arquinho, furos) ----
acute=bar((24,X+14),(40,X+46),S).intersection(rect(0,X+14,100,X+46))
grave=fliph(acute,35)
circ=ring(30,X+14,30,4).intersection(rect(0,X+14,60,X+60))
tilde=U(disk(20,X+30,20).intersection(rect(0,X+30,40,X+60)),disk(56,X+30,20).intersection(rect(36,X,76,X+30)))
diaer=U(dot(13,X+27,12),dot(53,X+27,12))
def accented(base,acc,dx=None):
    g=G[base]; w=ADV[base]; ab=acc.bounds; aw=ab[2]-ab[0]
    ac=T(acc,(w-aw)/2-ab[0])
    if base=='i': g=rect(0,0,S,X)
    return U(g,ac)
for b in 'aeiou':
    add({'a':'á','e':'é','i':'í','o':'ó','u':'ú'}[b],accented(b,acute))
add('à',accented('a',grave))
for b,c in zip('aeo','âêô'): add(c,accented(b,circ))
for b,c in zip('ao','ãõ'): add(c,accented(b,tilde))
add('ü',accented('u',diaer))
ced=U(rect(37,-14,37+S,1),disk(37,-14,S).intersection(rect(37,-41,64,-14)))
add('ç',U(G['c'],ced))

GAP=13; SPACE=46
