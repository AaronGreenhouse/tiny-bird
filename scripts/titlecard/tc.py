# Tiny bird title card (web header, 2400x800): the logo in the centre, the family peeking up from below on both sides.
import os, sys, io
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,'/home/claude/logo')
from logo5 import logo
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
# people: person() from the lineup script (six characters, including the older brother) (everything above its scene section)
src=open('/home/claude/lineup/scene.py').read().split('# ---------- scene ----------')[0]
ns={'__file__':'/home/claude/lineup/scene.py'}; exec(src,ns); person=ns['person']; PXCM=ns['PXCM']

def outline_font(path):
    f=TTFont(path); b=io.BytesIO(); f.flavor=None; f.save(b); font=hb.Font(hb.Face(b.getvalue()))
    gs=f.getGlyphSet(); order=f.getGlyphOrder(); upm=f['head'].unitsPerEm
    def tp(txt,x,y,size,anchor='start'):
        buf=hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties(); hb.shape(font,buf,{"kern":True})
        s=size/upm; adv=sum(p.x_advance for p in buf.glyph_positions)*s
        if anchor=='end': x-=adv
        pen=SVGPathPen(gs); cx=0
        for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
            gs[order[info.codepoint]].draw(TransformPen(pen,(s,0,0,-s,x+cx+pos.x_offset*s,y)))
            cx+=pos.x_advance*s
        return pen.getCommands()
    return tp
SG=outline_font('/home/claude/export/sg700.woff2'); IN=outline_font('/home/claude/export/inter400.woff2')

W,H=2400,800
E=lambda k,d: float(os.environ.get(k,d))
PS=E('PS',1.3)          # people scale vs the series lineup
FY=E('FY',1440)         # floor line, off the bottom of the card
LS=E('LS',0.84)         # logo scale (final logo at S=400)
o=[f'<rect width="{W}" height="{H}" fill="#dfe6ee"/>']
# soft sun patches on the wall, for daylight
o.append(f'<path d="M 0 0 L 520 0 L 300 800 L 0 800 Z" fill="#e8eef4"/>')
o.append(f'<path d="M 1880 0 L 2400 0 L 2400 800 L 2120 800 Z" fill="#e8eef4"/>')
# logo, hanging by a cord from the top edge
lw,lh=910*LS,748*LS; lx=(W-lw)/2; ly=E('LY',H-lh-60)
ring_x=lx+(465-10)*LS  # ring centre in the final logo is at x≈465 (S=400, X=0.3S)
o.append(f'<path d="M {ring_x:.1f} 0 L {ring_x:.1f} {ly+(60-34)*LS:.1f}" stroke="#9a5940" stroke-width="5"/>')
raw=logo(0.30*400,0.55*400,400,'#e8cfa8','#c9673f','#6b7fa8','#c9673f','tc',style='arch')
o.append(f'<g transform="translate({lx:.1f} {ly:.1f}) scale({LS}) translate(-10 -34)">{raw}</g>')
# the family: parents on the left facing right, the three kids on the right facing left
RAD={'elder':54,'man':54,'mother':46,'girl':49,'sister':47,'brother':49}
cast=[('elder',E('EX',150),72,-1,0),('man',E('MX',300),72,1,0),('mother',E('WX',590),60,1,0),
      ('girl',E('GX',1830),65,-1,0),('sister',E('SX',2060),62,-1,0),('brother',E('BX',2290),62,-1,E('TIP',30))]
for kind,x,inch,face,lift in cast:
    Hp=inch*2.54*PXCM
    svg,(hx_,hy_,ys_,s_)=person(kind,Hp,RAD[kind])
    extra=''
    if kind=='elder':
        # he ignores the bird: turned away from the sign, headphones on
        extra=(f'<g transform="translate({hx_:.1f} {hy_:.1f}) scale({s_:.3f})">'
               '<path d="M -3 -10 C -6 -40, -4 -64, 4 -72" stroke="#2b2e35" stroke-width="10" fill="none" stroke-linecap="round"/>'
               '<ellipse cx="0" cy="6" rx="15" ry="21" fill="#2b2e35"/><ellipse cx="2" cy="6" rx="8" ry="13" fill="#6b7fa8"/></g>')
    o.append(f'<g transform="translate({x} {FY-lift}) scale({face*PS} {PS})">{svg}{extra}</g>')
# headline and subline, top-left, drawn as outlines
hx,hy=E('HX',72),E('HY',150)
o.append(f'<path d="{SG("Tiny bird.",hx,hy,84)}" fill="#3d4463"/>')
o.append(f'<path d="{SG("Whole flock.",hx,hy+86,84)}" fill="#3d4463"/>')
o.append(f'<path d="{IN("Six people, one cockatiel. Guess who’s in charge.",hx+3,hy+140,30)}" fill="#4a5068"/>')
open(os.path.join(HERE,'card.svg'),'w').write('\n'.join(o))
