"""The plan of the version under 3 minutes. (line, sentences from-to or None, extras). Then: python3 library/short_full.py ltk-007
The one line of story: he tells "the nurse" his secret, she gives the key to the man whose secret it is, three open the door. Out: the dinner, the washing of hands, the calls for help, Ben's red ears, Sunday morning, the deer."""
import json,os
R=os.path.dirname(os.path.abspath(__file__))
L=[('h1',None,dict(sec='chair',pics=[['s1b',.0,5]])),(2,None),(5,None),(7,None,dict(pics=[['s6b',.0,1.08],['s7b',.0,5]])),(8,None,dict(pics=[['s8a',.1,2.75],['s15a',.3,1.08],['s8b',.3,5]])),
(13,None,dict(sec='night')),(14,[1,1],dict(pad=.2)),
(19,None,dict(sec='mask')),(22,None),(23,None),(24,None),(25,None),(26,None),(27,None,dict(pad=.3)),(29,None),(30,None),(33,None),(35,None),(36,None),(37,None,dict(pics=[['s37a',.2,3.54],['s37b',.0,5]])),
(43,None,dict(sec='corr',pics=[['s40',.5,1.08],['s43a',.3,5]])),(45,None),(48,[1,2],dict(pics=[['s48a',.35,1.35],['s48b',.0,5]])),(49,None),(50,None,dict(pad=.3)),
(52,[2,3],dict(sec='ben')),(54,None),(55,None),(57,None),(62,None),(63,None),(65,None,dict(pad=.3)),
(66,None,dict(sec='past')),(67,None),(70,None,dict(pad=1.0)),(71,None,dict(sec='now')),(72,None,dict(pad=.3)),
(77,None,dict(sec='river')),(79,None),(80,None),(83,None,dict(pad=2.9,pics=[['s83',.0,3.3],['s83d',.0,4]])),(84,None),(85,None),(86,None),(87,None,dict(pad=.8)),(88,None,dict(pad=.4)),
(90,None,dict(sec='boat')),(93,None,dict(pad=1.65,pics=[['s93a',.05,2.75],['s93b',.0,1.84],['s92b',.1,5]])),(94,None,dict(pad=.2)),(95,None,dict(pad=4.6,pics=[['s95a',.05,2.25],['s95b',.0,1.6],['s95c',.0,6]]))]
SY={}
exec(open(R+'/short_words.py').read()) if os.path.exists(R+'/short_words.py') else None
o=[]
for q in L:
    x=dict(l=q[0]);x.update(q[2] if len(q)>2 else {})
    if q[1]: x['s']=q[1]
    if q[0] in SY: x['sy']=SY[q[0]]
    o.append(x)
hum=['hum',-42];rain=['rain',-41];roof=['rainroof',-38]
json.dump(dict(top='THE FULL STORY',gap=.42,sec_gap=.85,card=2.5,last=.5,lead=.1,short=.95,lines=o,cue=dict(l=36,at=.2,len=2.4),
 tops=[dict(t=['LAST NIGHT'],l=13,at=.0,len=2.4),dict(t=['ONE HOUR AGO'],l=66,at=.0,len=2.8),dict(t=['NOW'],l=71,at=.0,len=1.7),dict(t=['NUMBER 8:',"DR. WEBB'S SHED"],l=79,at=.0,len=3.0,size=84)],
 bed=dict(chair=hum,night=rain,mask=hum,corr=rain,ben=hum,past=hum,now=hum,river=roof,boat=rain),
 music=[dict(m='unease',**{'from':0,'to':13},g=-35,fade=.9),dict(m='mother',**{'from':13,'to':19},g=-35),dict(m='dread',**{'from':19,'to':43},g=-34),dict(m='unease',**{'from':43,'to':57},g=-34),dict(m='mother',**{'from':57,'to':62},g=-34),dict(m='unease',**{'from':62,'to':66},g=-35,out=.3),dict(m='dread',**{'from':66,'to':77},g=-33),dict(m='confront',**{'from':77,'to':83},g=-34,out=.4),dict(m='mother',**{'from':88},g=-33)],
 end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/short_plan.json','w'),ensure_ascii=False,indent=0)
