import sys; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from font import *
from meta import COPYRIGHT, DESIGNER, DESIGNER_URL, VERSION_STR
import caps; caps.install()
COND='--cond' in sys.argv
if COND:
    import font_c as FC; G=FC.GC; ADV=FC.AC
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from shapely.geometry.polygon import orient
K=5
def gname(ch): return 'space' if ch==' ' else f'uni{ord(ch):04X}'
def draw(g):
    pen=TTGlyphPen(None)
    polys=[g] if g.geom_type=='Polygon' else list(g.geoms)
    for p in polys:
        p=orient(p.simplify(0.05),sign=-1.0)
        for r in [p.exterior]+list(p.interiors):
            c=list(r.coords)[:-1]
            pts=[]
            for x,y in c:
                q=(round((x+GAP/2)*K),round(y*K))
                if not pts or q!=pts[-1]: pts.append(q)
            if len(pts)>1 and pts[0]==pts[-1]: pts.pop()
            if len(pts)<3: continue
            pen.moveTo(pts[0])
            for q in pts[1:]: pen.lineTo(q)
            pen.closePath()
    return pen.glyph()
chars=sorted(G)
order=['.notdef','space']+[gname(c) for c in chars]
fb=FontBuilder(1000,isTTF=True)
fb.setupGlyphOrder(order)
cmap={32:'space'}; cmap.update({ord(c):gname(c) for c in chars})
fb.setupCharacterMap(cmap)
empty=TTGlyphPen(None).glyph()
nd=TTGlyphPen(None); nd.moveTo((50,0)); nd.lineTo((50,700)); nd.lineTo((450,700)); nd.lineTo((450,0)); nd.closePath()
glyphs={'.notdef':nd.glyph(),'space':empty}
metrics={'.notdef':(500,50),'space':(SPACE*K,0)}
for c in chars:
    glyphs[gname(c)]=draw(G[c]); metrics[gname(c)]=(round((ADV[c]+GAP)*K),round((G[c].bounds[0]+GAP/2)*K))
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics(metrics)
fb.setupHorizontalHeader(ascent=800,descent=-300)
FAM='Arcos Condensed' if COND else 'Arcos'; PS=('ArcosCondensed' if COND else 'Arcos')+'-Black'
fb.setupNameTable({'familyName':FAM,'styleName':'Black','uniqueFontIdentifier':VERSION_STR+';RMVG;'+PS,'fullName':FAM+' Black','psName':PS,'version':'Version '+VERSION_STR,
  'copyright':COPYRIGHT,'designer':DESIGNER,'designerURL':DESIGNER_URL,'manufacturer':DESIGNER,
  'description':'Fonte desenhada a partir da fachada dos Arcos da Lapa, Rio de Janeiro.',
  'licenseDescription':'This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org',
  'licenseInfoURL':'https://openfontlicense.org'})
fb.setupOS2(sTypoAscender=800,sTypoDescender=-300,sTypoLineGap=0,usWinAscent=850,usWinDescent=350,sxHeight=500,sCapHeight=700,usWeightClass=900,achVendID='RMVG',fsType=0)
fb.setupPost()
import kern, json
LOW=[c for c in chars if c.islower() or c in '’']
KT=kern.table(G,ADV,LOW,GAP)
fea='languagesystem DFLT dflt;\nlanguagesystem latn dflt;\nfeature kern {\n'+''.join(f'  pos {gname(a)} {gname(b)} {k*K};\n' for (a,b),k in sorted(KT.items()))+'} kern;\n'
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
addOpenTypeFeaturesFromString(fb.font,fea)
json.dump({a+b:k for (a,b),k in KT.items()},open(os.path.join(HERE,'kern-'+('cond' if COND else 'reg')+'.json'),'w'),ensure_ascii=False,indent=0)
print(len(KT),'pares de kerning')
fb.save(os.path.join(HERE,'..','fonts','ttf','ArcosCondensed-Black.ttf' if COND else 'Arcos-Black.ttf'))
print(len(chars),'glifos')
