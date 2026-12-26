"""The plan of the short version (27 December 2026). (line, sentences from-to or None, extras). Then: python3 library/short_full.py 004"""
import json,os
R=os.path.dirname(os.path.abspath(__file__))
L=[(1,[2,2],dict(sec='video')),(2,None,dict(gap=.3)),(3,None),(4,None),(5,None),(6,None),(8,None),
(12,[1,1],dict(sec='office')),
(15,None,dict(sec='gas')),
(21,None,dict(sec='video2')),
(22,None,dict(sec='home',gap=.75)),(23,None,dict(gap=.6)),(24,None),(25,None),(26,None),(27,None),(28,None),(29,None,dict(gap=.45,pad=2.75)),
(30,None,dict(gap=.35,pad=1.75,pics=[['s30',.3,2.05],['s30a',.05,.85],['s30b',.1,1.5]],fx=[['bolt',2.0,8]])),(31,None,dict(gap=.35)),
(35,[1,1],dict(sec='search')),(38,None),
(45,[1,1],dict(sec='tom')),(46,None),(49,None),(54,None),(55,None),
(72,[1,1],dict(sec='back',pics=[['s72b',.2,2]])),(73,None),(74,[1,1],dict(pics=[['s74',.4,2.0]])),(77,None),
(78,None,dict(sec='video3',gap=.55)),(79,[2,2]),(80,[1,1],dict(gap=.35)),(81,None,dict(gap=.5)),(82,None,dict(gap=.5)),(83,None,dict(gap=.7)),
(84,None,dict(sec='truth',gap=.7)),(87,None),(88,None),(90,None,dict(gap=.5)),(97,[1,2],dict(gap=.6)),
(103,None,dict(sec='out')),(104,None),(107,None,dict(gap=.75,pad=1.7,pics=[['s107',.1,1.35],['s107c',.1,.9],['s107e',.0,1.2]],fx=[['chain',1.35,-9,1.0],['padlock',2.3,-6]])),
(111,None,dict(sec='poison',gap=.6)),(113,[1,1],dict(gap=.45)),(116,None,dict(gap=.45)),(117,None,dict(gap=.5)),
(119,None,dict(sec='after',gap=.9)),(120,None),(122,None,dict(gap=.5)),
(125,None,dict(sec='dark',gap=.7)),(126,None,dict(gap=1.0)),(127,None),
(128,None,dict(sec='mic',gap=1.7,pad=6.7,pics=[['s128',.0,1.9],['s128b',.2,1.2],['s128d',.0,1.5],['s128e',.2,2.1],['s128f',.6,1.6]],fx=[['knock2',3.35,2],['hum',0,-30,7.5]])),
(129,None,dict(gap=.3)),(130,None,dict(gap=1.6,pad=.5)),
(131,None,dict(sec='end',gap=.8)),(132,None,dict(gap=.8))]
SY={}
FACE=set()
exec(open(R+'/short_words.py').read()) if os.path.exists(R+'/short_words.py') else None   # where the words stand, whose face is in the picture
o=[]
for q in L:
    x=dict(l=q[0]);x.update(q[2] if len(q)>2 else {})
    if q[1]: x['s']=q[1]
    if q[0] in SY: x['sy']=SY[q[0]]
    if q[0] in FACE: x['face']=1
    o.append(x)
hum=['hum',-42]
json.dump(dict(top='THE FULL STORY',gap=.3,sec_gap=.5,card=2.5,last=1.0,lead=.12,short=.8,lines=o,cue=dict(l=31,at=.1,len=2.8),
 bed=dict(video=hum,office=hum,gas=['wind',-38],video2=hum,home=['hum',-44],search=hum,tom=hum,back=['hum',-40],video3=['hum',-40],truth=hum,out=['wind',-38],poison=['hum',-39],after=hum,dark=['hum',-39],mic=['hum',-37],end=['hum',-41]),
 music=[dict(m='confront',**{'from':0,'to':22},g=-35,out=.4,fade=.9),dict(m='mother',**{'from':22,'to':35},g=-32,out=.4),dict(m='dread',**{'from':35,'to':45},g=-35),dict(m='unease',**{'from':45,'to':72},g=-35),dict(m='dread',**{'from':72,'to':84},g=-34),dict(m='unease',**{'from':84,'to':103},g=-36),dict(m='confront',**{'from':103,'to':119},g=-33,out=-.2,fade=.8),dict(m='mother',**{'from':119,'to':125},g=-34,out=-.1,fade=1.6),dict(m='dread',**{'from':131},g=-37)],
 end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/short_plan.json','w'),ensure_ascii=False,indent=0)
