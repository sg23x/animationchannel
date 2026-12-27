"""The plan of the short version and of the teaser. (line, sentences from-to or None, extras). Then: python3 library/short_full.py ltk-006 and SET=teaser python3 library/short_full.py ltk-006
One line of story: the phones say you stole your daughter, you think her mother wants to take her away, all of them only wanted to tell you: not the pill."""
import json,os
R=os.path.dirname(os.path.abspath(__file__))
L=[('h1',None,dict(sec='stop',pics=[['s1b',.9,3]])),(2,None),(7,None),(10,None),(11,None,dict(pad=.3)),(12,None),(14,None),
(18,None,dict(sec='road')),(23,None),(26,None),('n1',None,dict(pics=[['s32a',.04,2.13],['s32b',.1,3]])),(27,None),(28,None,dict(gap=.2)),(29,None),
(33,None,dict(sec='crossing')),(35,None),(36,None),(38,None),(39,None),(40,None,dict(gap=.3)),(42,None),
(52,None,dict(sec='hill')),(53,None),(55,None),(57,None),(58,None),
(65,None,dict(sec='twelve')),(66,None),(68,None),(69,None,dict(gap=1.0)),(70,None,dict(pad=2.6,pics=[['s70a',.05,1.45],['s70b',.0,1.45],['s70c',.05,1.5],['s70d',.0,3]])),(71,None,dict(pad=1.3)),
(72,None,dict(sec='back')),(74,None),(75,None),(76,None),(78,None),(79,None),(81,None),(82,None,dict(pics=[['s82a',.0,1.4],['s82b',.0,4]])),(83,None),
(86,None,dict(sec='later',pics=[['s86',.85,5]])),(87,None),(88,None),(89,None),(92,None),(94,None),(95,None),(96,None,dict(pad=8.6,pics=[['s96a',.1,2.2],['s96b',.0,1.2],['s96c',.05,2.6],['s96d',.05,2.0],['s96e',.0,2.3],['s96d',.0,5]]))]
SY={};FACE=set()
exec(open(R+'/short_words.py').read()) if os.path.exists(R+'/short_words.py') else None
def go(L):
    o=[]
    for q in L:
        x=dict(l=q[0]);x.update(q[2] if len(q)>2 else {})
        if q[1]: x['s']=q[1]
        if q[0] in SY: x['sy']=SY[q[0]]
        if q[0] in FACE: x['face']=1
        o.append(x)
    return o
hum=['hum',-42];drive=['hum',-40]
json.dump(dict(top='THE FULL STORY',gap=.5,sec_gap=.95,card=2.5,last=.5,lead=.1,short=.95,lines=go(L),cue=dict(l=42,at=.2,len=2.4),
 tops=[],
 bed=dict(stop=hum,road=drive,crossing=drive,hill=drive,twelve=hum,back=drive,later=hum),
 music=[dict(m='confront',**{'from':0,'to':18},g=-35,out=.4,fade=.9),dict(m='unease',**{'from':18,'to':33},g=-34),dict(m='confront',**{'from':33,'to':52},g=-35),dict(m='unease',**{'from':52,'to':65},g=-34),dict(m='mother',**{'from':65,'to':68},g=-35,out=.2),dict(m='dread',**{'from':72,'to':86},g=-33),dict(m='mother',**{'from':86},g=-34)],
 end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/short_plan.json','w'),ensure_ascii=False,indent=0)
# the teaser: 25 to 45 seconds, stops on N... O... T...
T=[('h1',None,dict(sec='stop',pics=[['s1b',.9,3]])),(2,None),(10,None),(11,None,dict(pad=.3)),(14,[1,2],None or {}),(33,[1,1],dict(sec='crossing')),(35,None),(36,None),(37,None),(38,None),(39,None,dict(pad=.9,pics=[['s39',.0,2.65],['s38a',.0,1.2],['s38b',.0,5]]))]
json.dump(dict(top='',gap=.32,sec_gap=.6,card=3.0,last=.4,lead=.1,short=.85,lines=go(T),tops=[dict(t=['YOU ARE HER FATHER'],l=2,at=.0,len=2.2)],bed=dict(stop=hum,crossing=drive),
 music=[dict(m='confront',**{'from':0,'to':33},g=-34,out=.4,fade=.9),dict(m='dread',**{'from':33},g=-33)],
 end=dict(yt=['NOT WHAT?','THE FULL STORY IS LINKED BELOW','SUBSCRIBE FOR MORE'],ig=['NOT WHAT?','THE FULL STORY IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/teaser.json','w'),ensure_ascii=False,indent=0)
