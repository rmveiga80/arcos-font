# Kerning óptico da Arcos (v0.4).
# Para cada par, mede a distância horizontal entre as tintas em faixas de 4 unidades
# dentro da altura-x (ou da faixa comum às duas letras), limita a profundidade de
# cada medida e compara a média com a de um par reto-reto (l|l = GAP).
# Kern = 60% da diferença, entre -30 e +8 unidades de desenho (altura-x = 100).
from shapely.geometry import box
from font import X, ASC, DESC, S

STEP=4; DEPTH=30; FACTOR=0.6; KMIN=-30; KMAX=8

def profile(g, side):
    """Extensão da tinta por faixa: side='r' -> x máximo; 'l' -> x mínimo. None onde não há tinta."""
    out={}
    for y in range(int(DESC), int(ASC)+STEP, STEP):
        sl=g.intersection(box(-500, y, 1000, y+STEP))
        if sl.is_empty: out[y]=None; continue
        b=sl.bounds; out[y]=b[2] if side=='r' else b[0]
    return out

_cache={}
def prof(key, g, side):
    k=(key, side)
    if k not in _cache: _cache[k]=profile(g, side)
    return _cache[k]

def pair(kl, gl, advl, kr, gr, gap, target=None):
    pr=prof(kl, gl, 'r'); pl=prof(kr, gr, 'l')
    bl=gl.bounds; br=gr.bounds
    lo=max(bl[1], br[1]); hi=min(bl[3], br[3])
    if min(hi, X)-max(lo, 0)>=8: lo, hi = max(lo, 0), min(hi, X)
    ys=[y for y in pr if lo<=y<hi]
    if not ys:
        return 0
    ds=[]
    for y in ys:
        a=pr[y]; b=pl[y]
        if a is None or b is None: ds.append(gap+DEPTH); continue
        ds.append(min((advl-a)+gap+b, gap+DEPTH))
    avg=sum(ds)/len(ds)
    k=FACTOR*((target if target is not None else gap)-avg)
    if kl in ('’','‘') or kr in ('’','‘'):
        # aspas: distância mínima (não a média), alvo 1,2 × GAP
        mn=min(ds); k=1.2*gap-mn
    k=max(KMIN, min(KMAX, k))
    return round(k) if abs(k)>=2 else 0

def table(G, ADV, chars, gap):
    t={}
    # referência = o par n|n como foi desenhado (ritmo dos arcos): n|n fica com kern 0
    ref=pair(('L','n',id(G)), G['n'], ADV['n'], ('R','n',id(G)), G['n'], gap, target=0)
    target=-ref/FACTOR if ref else gap
    global TARGET; TARGET=target
    for a in chars:
        for b in chars:
            k=pair(('L',a,id(G)), G[a], ADV[a], ('R',b,id(G)), G[b], gap, target)
            if k: t[(a,b)]=k
    return t
