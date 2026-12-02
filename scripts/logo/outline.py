# Convert Space Grotesk 700 text to SVG paths (HarfBuzz shaping + fontTools outlines)
import os
import io, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
_f=TTFont(next(p for p in ('/home/claude/export/sg700.woff2', os.path.join(os.path.dirname(os.path.abspath(__file__)),'sg700.woff2')) if os.path.exists(p))); _buf=io.BytesIO(); _f.flavor=None; _f.save(_buf); _data=_buf.getvalue()
_hbfont=hb.Font(hb.Face(_data)); UPM=_f['head'].unitsPerEm; GS=_f.getGlyphSet(); ORDER=_f.getGlyphOrder()
def text_path(txt,x,y,size,tracking_px=0.0):
    b=hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(_hbfont,b,{"kern":True})
    s=size/UPM; pen=SVGPathPen(GS); cx=0.0
    for info,pos in zip(b.glyph_infos,b.glyph_positions):
        name=ORDER[info.codepoint]
        tp=TransformPen(pen,(s,0,0,-s,x+cx+pos.x_offset*s,y-pos.y_offset*s))
        GS[name].draw(tp); cx+=pos.x_advance*s+tracking_px
    return pen.getCommands()
