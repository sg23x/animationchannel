"""The plan of the short version (27 December 2026). (line, sentences from-to or None, extras). Then: python3 library/short_full.py ltk-004"""
import json,os
R=os.path.dirname(os.path.abspath(__file__))
L=[(1,[2,2],dict(sec='video')),(2,None,dict(gap=.25)),(3,None,dict(gap=.25,pics=[['s3a',.1,1.02],['s3b',0,3]])),(4,None,dict(gap=.25,pics=[['s4',1.5,2.7],['s33b',.1,2]])),(5,None),(8,None),
(12,[1,1],dict(sec='office')),
(15,None,dict(sec='gas')),
(21,None,dict(sec='video2')),
(22,None,dict(sec='home',gap=.75)),(23,None,dict(gap=.6)),(24,None),(25,None),(26,None),(27,None),(28,None),(29,None,dict(gap=.45,pad=2.75)),
(30,None,dict(gap=.35,pad=1.75,pics=[['s30',.3,2.05],['s30a',.05,.85],['s30b',.1,1.5]],fx=[['bolt',2.0,8]])),(31,None,dict(gap=.35)),
(35,[1,1],dict(sec='search')),(38,None),
(45,[1,1],dict(sec='tom')),(46,None),(49,None),(50,None),(54,None),
(72,[1,1],dict(sec='back',pics=[['s72b',.2,2]])),(73,None),(74,[1,1],dict(pics=[['s74',.4,2.0]])),(77,None,dict(pics=[['s76',1.1,1.75],['s77',.6,3]])),
(78,None,dict(sec='video3',gap=.55)),(79,[2,2]),(80,[1,1],dict(gap=.35)),(81,None,dict(gap=.5)),(82,None,dict(gap=.5)),(83,None,dict(gap=.7)),
(84,None,dict(sec='truth',gap=.6,nofade=1,pics=[['s83c',.75,.95],['s84',.0,3]])),(86,[2,2],dict(pics=[['s90',.0,4]])),(87,None),(88,None),(90,None,dict(gap=.4,pics=[['s91',.0,6]])),(92,None,dict(gap=.4)),(93,None,dict(gap=.45)),(97,[1,2],dict(gap=.45)),
(103,None,dict(sec='out')),(104,None,dict(pics=[['s106',.2,6]])),(107,None,dict(gap=.6,pad=1.7,pics=[['s107',.1,1.35],['s107c',.1,.9],['s107e',.0,1.2]],fx=[['chain',1.35,-9,1.0],['padlock',2.3,-6]])),
(111,None,dict(sec='poison',gap=.55)),(116,None,dict(gap=.45)),(117,None,dict(gap=.4)),
(119,None,dict(sec='after',gap=.8)),(120,None),(122,None,dict(gap=.45)),
(125,None,dict(sec='dark',gap=.6)),(126,None,dict(sec='memory',gap=.8)),(127,None,dict(pics=[['s127',.0,2.05],['s127c',.1,2]])),
(128,None,dict(sec='mic',gap=1.7,pad=6.3,pics=[['s128',.0,1.9],['s128d',.0,2.15],['s128e',.1,2.15],['s128f',.0,1.6]],fx=[['knock2',3.0,2],['hum',0,-30,7.5]])),
(129,None,dict(gap=.3,pics=[['s128f',None,1.25],['s129c',.1,1.0]])),(130,None,dict(gap=1.4,pad=.3)),
(131,None,dict(sec='end',gap=.75)),(132,None,dict(gap=.7))]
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
json.dump(dict(top='THE FULL STORY',gap=.3,sec_gap=.5,card=2.5,last=.5,lead=.12,short=.8,lines=o,cue=dict(l=35,at=.0,len=2.8),tops=[dict(t=['YOU CAME TO PICK UP','YOUR DAUGHTER'],len=3.1),dict(t=['THIS MORNING'],l=126,len=4.6),dict(t=['KNOCK. KNOCK.'],l=128,at=2.95,len=1.3,y=1235,size=124)],
 bed=dict(video=hum,office=hum,gas=['wind',-38],video2=hum,home=['hum',-44],search=hum,tom=hum,back=['hum',-40],video3=['hum',-40],truth=hum,out=['wind',-38],poison=['hum',-39],after=hum,dark=['hum',-39],memory=['hum',-39],mic=['hum',-37],end=['hum',-41]),
 music=[dict(m='confront',**{'from':0,'to':22},g=-35,out=.4,fade=.9),dict(m='mother',**{'from':22,'to':35},g=-32,out=.4),dict(m='dread',**{'from':35,'to':45},g=-35),dict(m='unease',**{'from':45,'to':72},g=-35),dict(m='dread',**{'from':72,'to':84},g=-34),dict(m='unease',**{'from':84,'to':103},g=-36),dict(m='confront',**{'from':103,'to':119},g=-33,out=-.2,fade=.8),dict(m='mother',**{'from':119,'to':125},g=-34,out=-.1,fade=1.6),dict(m='dread',**{'from':131},g=-37)],
 end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/short_plan.json','w'),ensure_ascii=False,indent=0)
