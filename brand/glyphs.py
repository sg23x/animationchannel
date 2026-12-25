# The letters of League Gothic as shapes, so that the art can be drawn anywhere without the font file. python3 brand/glyphs.py FONT.woff2
import sys,json,os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
f=TTFont(sys.argv[1]);gs=f.getGlyphSet();cm=f.getBestCmap();G={}
for ch in sorted(set('NINE DOORS DEEP PLACES NOBODY GETS INTO. ONE DOOR AT A TIME.')):
    g=gs[cm[ord(ch)]];p=SVGPathPen(gs,ntos=lambda v:str(round(v)));g.draw(p);G[ch]=[round(g.width),p.getCommands()]
json.dump({'cap':f['OS/2'].sCapHeight,'g':G},open(os.path.dirname(os.path.abspath(__file__))+'/glyphs.json','w'),separators=(',',':'))
