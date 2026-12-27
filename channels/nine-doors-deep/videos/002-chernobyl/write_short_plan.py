"""The plan of the version under 3 minutes (27 December 2026). (line, sentences from-to or None, extras). Then: python3 library/short_full.py ndd-002"""
import json,os
R=os.path.dirname(os.path.abspath(__file__))
L=[('h1',None,dict(sec='night',pics=[['o1',.7,1.15],['o1_2',.0,2]])),(2,None,dict(gap=.35)),(3,None),(4,None,dict(gap=.35)),(5,None,dict(gap=1.1)),(6,None,dict(sec='doors',gap=.55)),
(7,None,dict(sec='photo',gap=.4)),(8,None),(9,[1,1]),
(11,None,dict(sec='d1',gap=.5)),(13,None),
(18,None,dict(sec='d2',gap=.5)),(19,None),
(24,None,dict(sec='d3',gap=.5)),(25,[2,2]),
(35,None,dict(sec='d4',gap=.5)),(36,[1,1]),(41,None),(42,None,dict(gap=.45)),
(45,None,dict(sec='d5',gap=.6)),(46,None),(47,[1,1],dict(gap=.35)),(48,None),(50,None),
(58,None,dict(sec='d6',gap=.5)),(59,None),(60,[1,1]),(63,None,dict(gap=.6)),(64,[2,2],dict(gap=.35)),
(66,None,dict(sec='d7',gap=.45)),(69,None),(72,None,dict(gap=.55)),(73,[1,1]),
(75,None,dict(sec='d8',gap=.5)),(81,None),(82,None,dict(gap=.35,pics=[['o9',.9,2.5]])),(83,None),(84,None),(85,None),(88,None),
(90,None,dict(sec='d9',gap=.55,pics=[['card9',.35,1.85],['i1',2.0,3]])),(92,None,dict(gap=1.75)),(93,None,dict(gap=.4)),(94,None,dict(sec='time',gap=.45)),(95,None,dict(gap=.35,pad=.9)),(96,None),(97,[1,1]),(98,[2,2],dict(gap=.35)),
(101,None,dict(sec='end',gap=.7)),(103,None),(104,None,dict(gap=.35)),(105,None,dict(gap=.45)),(106,None,dict(gap=.6))]
SY={k:9999 for k in (11,18,24,35,45,58,66,75,90)};SY.update({94:1500,96:1500,97:1560,98:1560,103:1500,72:640,81:640,'h1':1400})   # the cards say their name themselves; elsewhere the words must not hide a hand
FACE=set()
exec(open(R+'/short_words.py').read()) if os.path.exists(R+'/short_words.py') else None   # where the words stand
o=[]
for q in L:
    x=dict(l=q[0]);x.update(q[2] if len(q)>2 else {})
    if q[1]: x['s']=q[1]
    if q[0] in SY: x['sy']=SY[q[0]]
    if q[0] in FACE: x['face']=1
    o.append(x)
hum=['hum',-42];wind=['wind',-38]
json.dump(dict(top='THE FULL STORY',gap=.25,sec_gap=.5,card=2.5,last=.5,lead=.1,short=.8,lines=o,cue=dict(l=19,at=.3,len=2.8),tops=[dict(t=['CHERNOBYL, 1986'],len=2.4),dict(t=['DOOR 9: TIME'],l=95,len=1.9),dict(t=["VALERY'S WIFE"],l=101,len=3.4)],
 bed=dict(night=hum,doors=hum,photo=hum,d1=wind,d2=wind,d3=['hum',-40],d4=['hum',-40],d5=['hum',-40],d6=['hum',-40],d7=['hum',-39],d8=['hum',-39],d9=['wind',-39],time=['wind',-38],end=['hum',-41]),
 music=[dict(m='dread',**{'from':'h1','to':6},g=-35,out=.4,fade=.9),dict(m='unease',**{'from':6,'to':24},g=-35,out=.4),dict(m='dread',**{'from':24,'to':45},g=-35),dict(m='unease',**{'from':45,'to':66},g=-35),dict(m='dread',**{'from':66,'to':82},g=-34),dict(m='unease',**{'from':82,'to':90},g=-36,out=-.1,fade=.8),dict(m='mother',**{'from':94},g=-34)],
 end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/short_plan.json','w'),ensure_ascii=False,indent=0)
# one window a picture: cx its middle 0..1, z size (1 = full height), up share of the extra height above
W={'o1':(.665,.92,.5),'o1_2':(.57,.66),'o2':([.38,.40],.52),'o2_2':(.52,.46),'o3':(.70,.52),'o3_2':([.36,.46],.5),'o4':([.52,.55],.46,.62),'o5_3':(.765,.5),'o5':([.44,.52],.5),'o5_2':([.52,.56],.5),
'o6':(.5,.62),'o6_2':(.5,[.66,.74]),'o7':(.49,.42),'o7_2':(.235,.5),'o7_3':([.34,.40],.6,.8),'o8':([.50,.54],.5,1),'o8_2':(.395,.31),'o9':(.5,.62),
'a2':([.40,.46],.5),'b1_2':(.36,.38,.5),'c1_2':(.5,.62),'c3':(.5,.6,1),'c3_2':(.5,.6),'d1':(.52,.62),'d5b':(.52,.5),'d5b_2':([.36,.44],.52),'d5c':(.5,.44),'d5c_2':([.36,.44],.55),
'e1':(.5,.55,.92),'e1_2':(.5,.55),'e2':(.40,.62),'e2_2':(.68,.55),'e3':(.38,.52),'e3_2':(.52,.6),'e3_3':([.45,.34],.5),'e5':(.36,.56),
'f1':(.45,.5),'f1_2':(.41,.47),'f2':(.61,.44,.7),'f5':(.55,.55,.78),'f7_2':([.30,.40],.5),'g3':(.5,.6),'g3_2':(.62,.58),'g9':([.66,.5],.55,1),'g9_2':(.46,.55,1),'g10':(.47,.42),'g10_2':(.5,.7),
'h6':(.48,.5,1),'h6_2':(.5,.6,1),'h7':(.55,.5),'h8':(.40,.44),'h8_2':(.42,.42),'h9':(.36,.38),'h10':([.24,.46],.52),'h10_2':(.42,.5),'h15':([.40,.55],.55,1),'h15_2':(.52,.62,1),
'i1':(.5,.62),'i1_2':(.54,.6),'i2':(.5,.6),'i2_2':(.5,.62),'i4':(.52,.55),'i6':(.51,.62),'i6_2':(.56,.55),'i7':(.5,.5),'i8':(.44,.44),'i8_2':(.52,.6),
'z6':(.44,.5),'z6_2':(.47,.55),'z8':(.5,.58),'z8_2':(.5,.58),'z9':(.5,.55,0),'z10':(.42,.5),'z11':(.5,[.36,.48],.55)}
for i in range(1,10): W[f'card{i}']=(.5,.5)
W['c3_2']=(.5,.6,1);W['i9']=(.5,.36,.62)
l=lambda v:v if isinstance(v,list) else [v]
json.dump({k:dict(cx=l(v[0]),z=l(v[1]),**({'up':v[2]} if len(v)>2 else {})) for k,v in W.items()},open(R+'/short_windows.json','w'),indent=0)
