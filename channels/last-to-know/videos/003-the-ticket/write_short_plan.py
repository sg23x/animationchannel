"""The plan of the short version, second try (26 December 2026). (line, sentences from-to or None, extras). Then: python3 library/short_full.py 003"""
import json,os
R=os.path.dirname(os.path.abspath(__file__))
L=[(1,None,dict(sec='night')),(4,None),(6,None),(7,None),(8,[1,1]),
(11,None,dict(sec='storm')),(13,None),(14,None),(16,[3,3]),(17,None,dict(gap=.55)),(18,None),
(19,[1,1],dict(sec='shop',gap=.55,nofade=1)),(21,None,dict(short=.55)),(23,[1,1]),
(26,None,dict(gap=.6)),(27,None,dict(show='s27')),(28,[1,1],dict(show='s27')),(30,[2,2],dict(gap=.6)),(34,[1,1]),(35,None,dict(gap=.55)),(38,None,dict(gap=1.1)),(39,None),
(60,None,dict(gap=.7)),(61,None,dict(gap=.55)),(63,None),
(79,None,dict(sec='window')),(80,None),(85,None),
(97,None,dict(sec='shop2')),(98,None),
(106,None,dict(sec='garage')),(109,[2,2],dict(short=.5,pad=.35)),(110,None),(111,None,dict(gap=.55)),(115,None,dict(gap=.55)),(116,None),(117,[2,2]),
(119,[2,2],dict(sec='back')),(120,None),(121,[1,1]),(123,None,dict(gap=.9)),(124,None,dict(gap=.6)),
(127,[1,1],dict(gap=.7)),(128,None),(129,None),(130,None),(132,None,dict(gap=.75,show='s132')),(133,None,dict(gap=1.1,show='s132')),
(135,None,dict(gap=1.0)),(136,None,dict(gap=.6)),(137,None),(138,None,dict(gap=.55)),(139,[1,2],dict(gap=.6)),
(143,[2,2],dict(sec='morning')),(144,None,dict(gap=.6)),(145,None,dict(gap=.55)),(146,None,dict(gap=.55)),(147,None,dict(gap=.7,pad=2.0)),
(148,None,dict(sec='end',gap=.7)),(149,None,dict(gap=.6)),(150,None,dict(gap=.7))]
SY={80:1580,1:1420,13:1560,14:1450,16:850,26:1580,27:1580,28:1580,61:1480,121:790,128:1580,143:1580,144:1580,145:1580,146:1580,79:1530,106:1500,115:1560,124:1480,127:1600,135:1660,138:1560,149:1520,148:1520,150:1520,147:1500,111:1450,139:1480}
FACE={136,79,80,106,115,17,33,104,116,130,132,133,135,137,138,144,145,146}
o=[]
for q in L:
    x=dict(l=q[0]);x.update(q[2] if len(q)>2 else {})
    if q[1]: x['s']=q[1]
    if q[0] in SY: x['sy']=SY[q[0]]
    if q[0] in FACE: x['face']=1
    o.append(x)
json.dump(dict(top='THE FULL STORY',gap=.4,sec_gap=.8,card=2.5,last=.7,lines=o,cue=dict(l=38,at=.2,len=3.6),
 bed=dict(night=['wind',-44],storm=['wind',-36],shop=['hum',-44],window=['hum',-44],shop2=['hum',-44],garage=['wind',-38],back=['hum',-39],morning=['field',-40],end=None),
 music=[dict(m='unease',**{'from':0,'to':35},g=-36,out=.3,fade=.8),dict(m='dread',**{'from':60,'to':106},g=-36),dict(m='confront',**{'from':106,'to':127},g=-35,out=.8),dict(m='dread',**{'from':127,'to':133},g=-36),dict(m='dread',**{'from':135,'to':143},g=-37),dict(m='mother',**{'from':143,'to':148},g=-34,out=-1.2),dict(m='dread',**{'from':148},g=-35)],
 end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/short_plan.json','w'),ensure_ascii=False,indent=0)
