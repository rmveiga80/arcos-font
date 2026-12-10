# Arcos Condensed: mesmo aro (S=26), vão estreito como os arcos de cima da fachada.
# Redondos viram "estádio": arco em cima e embaixo, com laterais retas.
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import font as F
from font import rect, disk, ring, ell, U, T, rot180, fliph, bar, dot, S, X, ASC, DESC, capital
from shapely.geometry import Polygon

RC=17; RO=RC+S; W=2*RO        # vão 34, largura 86 (o regular tem 122)
GC=dict(F.G); AC=dict(F.ADV)
def add(ch,g):
    g=g.buffer(0); minx,_,maxx,_=g.bounds
    GC[ch]=T(g,-minx,0); AC[ch]=maxx-minx

def archc(x0=0,top=X,base=0):
    cx=x0+RO; cy=top-RO
    out=U(rect(x0,base,x0+W,cy),disk(cx,cy,RO).intersection(rect(x0,cy,x0+W,top)))
    cnt=U(rect(x0+S,base-1,x0+S+2*RC,cy),disk(cx,cy,RC))
    return out.difference(cnt)
def stad(w,h,ro,ri,x0=0,y0=0):
    r=w/2
    o=U(disk(x0+r,y0+r,r),disk(x0+r,y0+h-r,r),rect(x0,y0+r,x0+w,y0+h-r))
    i=U(disk(x0+r,y0+r,r-(ro-ri)) if False else disk(x0+r,y0+r,ri),disk(x0+r,y0+h-r,ri),rect(x0+r-ri,y0+r,x0+r+ri,y0+h-r))
    return o,i
OO,OI=stad(W,X,RO,RC)              # o: estádio 86 x 100, aro 26
def hook(cx,xmin): return F.hookdown(cx,ro=RO,ri=RC,xmin=xmin)

n=archc(); add('n',n)
add('h',U(n,rect(0,0,S,ASC)))
add('m',U(archc(0),archc(W-S)))
u=rot180(n,RO,X/2); add('u',u)
add('w',U(u,T(u,W-S)))
add('r',rect(0,0,RO+4,X).difference(U(disk(RO,X-RO,RC),rect(S,-1,W,X-RO),rect(RO,-1,RO+5,X-S))))
add('o',OO.difference(OI))
add('a',U(OO,rect(RO,0,W,X)).difference(OI))
add('b',U(OO,rect(0,0,RO,X),rect(0,0,S,ASC)).difference(OI))
add('d',U(OO,rect(RO,0,W,X),rect(W-S,0,W,ASC)).difference(OI))
add('p',U(OO,rect(0,0,RO,X),rect(0,DESC,S,X)).difference(OI))
add('q',U(OO,rect(RO,0,W,X),rect(W-S,DESC,W,X)).difference(OI))
add('g',U(OO,rect(RO,0,W,X),rect(W-S,-10,W,X),hook(RO,8)).difference(OI))
add('y',U(u,rect(W-S,-10,W,X),hook(RO,8)))
add('j',U(rect(0,-10,S,X),hook(S-RO,S-RO-28),dot(S/2,ASC-13)))
oring=OO.difference(OI)
add('c',oring.difference(rect(RO,34,W+1,66)))
add('e',U(oring,rect(S,38,W-1,38+S)).difference(rect(RO+2,S-1,W+1,38)))
def s_c(Wd=W,H=X):
    ry=(H+S)/4; rx=Wd/2; cx=Wd/2; cyT=H-ry; cyB=cyT-2*ry+S
    eo=lambda cy: ell(cx,cy,rx,ry).difference(ell(cx,cy,rx-S,ry-S))
    return U(eo(cyT).difference(rect(cx,cyT-ry-1,Wd+1,cyT)),eo(cyB).difference(rect(-1,cyB,cx,cyB+ry+1)))
add('s',s_c())
add('t',U(rect(RC,0,RC+S,128),capital(RC+S/2,r=RC)))
add('f',U(rect(RC,0,RC+S,ASC-RO),archc(RC,top=ASC).intersection(rect(RC,ASC-RO,RC+RO+10,ASC)),capital(RC+S/2,r=RC)))
add('k',U(rect(0,0,S,ASC),bar((S-4,40),(72,X),S).intersection(rect(0,0,200,X)),bar((34,52),(76,0),S).intersection(rect(0,0,200,X))))
add('v',U(bar((0,X+20),(38,-20),S),bar((76,X+20),(38,-20),S)).intersection(rect(-50,0,200,X)))
add('x',U(bar((0,X+10),(72,-10),S),bar((72,X+10),(0,-10),S)).intersection(rect(-50,0,200,X)))
add('z',U(rect(0,X-S,72,X),rect(0,0,72,S),bar((66,X-S/2),(6,S/2),S)).intersection(rect(0,0,72,X)))
# números
H=ASC
o0,i0=stad(W,H,RO,RC); add('0',o0.difference(i0))
top2=ring(RO,H-RO,RO,RC).intersection(rect(-1,H-RO,W+1,H+1))
add('2',U(top2,bar((W-S/2,H-RO),(10,S/2),S).intersection(rect(0,0,W,H-RO)),rect(0,0,W,S)))
ry3=(H+S)/4
def eo(cx,cy,rx,ry): return ell(cx,cy,rx,ry).difference(ell(cx,cy,rx-S,ry-S))
add('3',U(eo(RO,H-ry3,RO,ry3).difference(rect(-1,H-2*ry3,RO,H-ry3)),eo(RO,ry3,RO,ry3).difference(rect(-1,ry3,RO,H))))
add('5',U(rect(0,H-S,W,H),rect(0,66,S,H),eo(RO,46,RO,46).difference(rect(-1,46,RO,93)),rect(0,92-S,RO,92)))
o6,i6=stad(W,96,RO,RC)
six=U(o6.difference(i6),rect(0,48,S,H-RO),ring(RO,H-RO,RO,RC).intersection(rect(0,H-RO,RO+18,H+1)))
add('6',six); add('9',rot180(six,RO,H/2))
add('8',U(stad(W-8,64,0,0)[0].difference(stad(W-8,64,0,RC-4)[1]) if False else ring(RO,H-36,36,10),stad(W,84,RO,RC)[0].difference(stad(W,84,RO,RC)[1])))
add('4',U(bar((50,H),(0,44),S),rect(0,30,W,30+S),rect(50,0,50+S,H)).intersection(rect(0,0,200,H)))
add('7',U(rect(0,H-S,W,H),bar((W-S/2,H-S/2),(22,0),S)).intersection(rect(0,0,W,H)))
# acentos sobre as letras novas
for b,c,acc in [('a','á',F.acute),('e','é',F.acute),('o','ó',F.acute),('u','ú',F.acute),('a','à',F.grave),('a','â',F.circ),('e','ê',F.circ),('o','ô',F.circ),('a','ã',F.tilde),('o','õ',F.tilde),('u','ü',F.diaer)]:
    g=GC[b]; w=AC[b]; ab=acc.bounds; add(c,U(g,T(acc,(w-(ab[2]-ab[0]))/2-ab[0])))
add('ç',U(GC['c'],T(F.ced,RO-50)))
