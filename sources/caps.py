# Maiúsculas da fonte Arcos (v0.3), com as mesmas peças e o mesmo aro de 26.
# Funciona para a regular (vão 70) e para a Condensed (vão 34): recebe RC (raio do vão).
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import font as F
from font import rect, disk, ring, ell, U, T, rot180, fliph, bar, dot, S, X, ASC, capital
from shapely.geometry import Polygon
from shapely import affinity
CH=ASC  # altura das maiúsculas = ascendentes (140)

def rrect(x0,y0,x1,y1,r,corners='1111'):
    # retângulo com cantos redondos (ordem: sup-esq, sup-dir, inf-dir, inf-esq)
    g=rect(x0,y0,x1,y1)
    cs=[(x0,y1,x0+r,y1-r),(x1,y1,x1-r,y1-r),(x1,y0,x1-r,y0+r),(x0,y0,x0+r,y0+r)]
    for on,(cx,cy,ccx,ccy) in zip(corners,cs):
        if on=='1' and r>0:
            sq=rect(cx,cy,ccx,ccy); g=g.difference(sq).union(disk(ccx,ccy,r).intersection(sq))
    return g
def rring(x0,y0,x1,y1,r,corners='1111',open_bottom=False):
    o=rrect(x0,y0,x1,y1,r,corners)
    i=rrect(x0+S,y0+(-1 if open_bottom else S),x1-S,y1-S,max(r-S,0),corners)
    return o.difference(i)

def build(RC):
    RO=RC+S; W=2*RO
    C={}
    def add(ch,g): C[ch]=g
    def arch_tall(x0=0,top=CH):
        cx=x0+RO; cy=top-RO
        out=U(rect(x0,0,x0+W,cy),disk(cx,cy,RO).intersection(rect(x0,cy,x0+W,top)))
        return out.difference(U(rect(x0+S,-1,x0+W-S,cy),disk(cx,cy,RC)))
    full=lambda: rring(0,0,W,CH,RO)                      # anel alto (estádio)
    A=arch_tall(); add('A',U(A,rect(S,50,W-S,50+S)))
    add('M',U(arch_tall(0),arch_tall(W-S)))
    add('U',rot180(arch_tall(),RO,CH/2))
    u=rot180(arch_tall(),RO,CH/2); add('W',U(u,T(u,W-S)))
    add('O',full())
    add('C',full().difference(rect(RO,52,W+1,88)))
    add('G',U(full().difference(rect(RO,66,W+1,96)),rect(RO-4,52,W,52+S)))
    add('Q',U(full(),bar((W-RO*0.55,RO*0.55),(W+6,-12),S).intersection(rect(0,-14,W+8,CH))))
    add('D',rring(0,0,W,CH,RO,'0110'))
    rb=min(RO,37)
    add('P',U(rect(0,0,S,CH),rring(0,CH-80,W,CH,min(RO,40),'0110')))
    add('B',U(rect(0,0,S,CH),rring(0,CH-74,W-8,CH,rb,'0110'),rring(0,0,W,CH-74+S,min(RO,40),'0110')))
    add('R',U(rect(0,0,S,CH),rring(0,CH-80,W,CH,min(RO,40),'0110'),bar((W*0.45,CH-80+S/2),(W-S/2+2,0),S).intersection(rect(0,0,W+4,CH-80+S))))
    add('E',U(rect(0,0,S,CH),rect(0,CH-S,W-6,CH),rect(0,57,W-16,57+S),rect(0,0,W-6,S)))
    add('F',U(rect(0,0,S,CH),rect(0,CH-S,W-6,CH),rect(0,57,W-16,57+S)))
    add('H',U(rect(0,0,S,CH),rect(W-S,0,W,CH),rect(0,57,W,57+S)))
    add('I',rect(0,0,S,CH))
    add('L',U(rect(0,0,S,CH),rect(0,0,W-10,S)))
    add('J',U(rect(W-S,RO,W,CH),rring(0,0,W,2*RO+10,RO,'0011').intersection(rect(0,0,W,RO)).difference(rect(-1,-1,10,RO))))
    add('T',U(rect(W/2-S/2,0,W/2+S/2,CH-S),capital(W/2,y=CH,r=W/2-S/2)))
    add('K',U(rect(0,0,S,CH),bar((S-4,56),(W,CH),S).intersection(rect(0,0,300,CH)),bar((S+12,72),(W,0),S).intersection(rect(0,0,300,CH))))
    add('N',U(rect(0,0,S,CH),rect(W-S,0,W,CH),bar((S/2,CH),(W-S/2,0),S).intersection(rect(0,0,W,CH))))
    add('V',U(bar((0,CH+20),(W*0.5,-20),S),bar((W,CH+20),(W*0.5,-20),S)).intersection(rect(-50,0,300,CH)))
    add('X',U(bar((0,CH+10),(W,-10),S),bar((W,CH+10),(0,-10),S)).intersection(rect(-50,0,300,CH)))
    add('Y',U(bar((0,CH+12),(W/2,62),S),bar((W,CH+12),(W/2,62),S),rect(W/2-S/2,0,W/2+S/2,70)).intersection(rect(-50,0,300,CH)))
    add('Z',U(rect(0,CH-S,W,CH),rect(0,0,W,S),bar((W-S/2-2,CH-S/2),(S/2+2,S/2),S)).intersection(rect(0,0,W,CH)))
    ry=(CH+S)/4; cx=W/2
    eo=lambda cy: ell(cx,cy,W/2,ry).difference(ell(cx,cy,W/2-S,ry-S))
    cyT=CH-ry; cyB=ry
    add('S',U(eo(cyT).difference(rect(cx,cyT-ry-1,W+1,cyT)),eo(cyB).difference(rect(-1,cyB,cx,cyB+ry+1))))
    return C,W

def accents_caps(C,add,G,ADV):
    up=CH-X+6
    def comp(base,acc):
        g=C[base]; w=g.bounds[2]-g.bounds[0]; a=T(acc,0,up); ab=a.bounds
        return U(g,T(a,(w-(ab[2]-ab[0]))/2-ab[0]))
    for b,c,acc in [('A','Á',F.acute),('A','À',F.grave),('A','Â',F.circ),('A','Ã',F.tilde),('E','É',F.acute),('E','Ê',F.circ),('I','Í',F.acute),('O','Ó',F.acute),('O','Ô',F.circ),('O','Õ',F.tilde),('U','Ú',F.acute),('U','Ü',F.diaer)]:
        add(c,comp(b,acc))
    cw=C['C'].bounds[2]; add('Ç',U(C['C'],T(F.ced,cw/2-50)))

def install():
    import font_c as FC
    for mod_add,G,ADV,RC in [(F.add,F.G,F.ADV,F.R),(FC.add,FC.GC,FC.AC,FC.RC)]:
        C,W=build(RC)
        if RC<30:   # Condensed: O mais largo e 0 mais estreito, para não confundir
            CO,_=build(RC+10); C['O']=CO['O']; C['Q']=CO['Q']
        for k,v in C.items(): mod_add(k,v)
        if RC<30:
            z,zi=FC.stad(74,CH,0,11); mod_add('0',z.difference(zi))
        # j: o gancho passa por baixo da letra anterior (sem espaço à esquerda)
        j=G['j']; hk=j.bounds[2]-S; G['j']=T(j,-hk*0.6,0); ADV['j']=S+hk*0.4
        accents_caps({k:G[k] for k in G},mod_add,G,ADV)
        for k in 'ÓÔÕ': pass
        # extras
        n=G['n']; nw=ADV['n']; t=F.tilde; tb=t.bounds
        mod_add('ñ',U(n,T(t,(nw-(tb[2]-tb[0]))/2-tb[0])))
        N=G['N']; Nw=ADV['N']; t2=T(t,0,CH-X+6); tb=t2.bounds
        mod_add('Ñ',U(N,T(t2,(Nw-(tb[2]-tb[0]))/2-tb[0])))
        Sg=G['S']; sw=ADV['S']
        mod_add('$',U(Sg,rect(sw/2-S/2,-16,sw/2+S/2,CH+16)))
        mod_add('·',dot(13,X/2))
        mod_add('…',U(dot(13,13),dot(53,13),dot(93,13)))
    return FC
