"""The plan of the short version. (line, sentences from-to or None, extras). Then: python3 library/short_full.py ltk-005"""
import json,os
R=os.path.dirname(os.path.abspath(__file__))
L=[('h1',None,dict(sec='cage',pics=[['s1a',.0,1.3],['s2b',.05,3]])),(4,None),(8,None),(9,None),(5,None),(6,None),(11,None),(12,None),
(15,None,dict(sec='before')),(16,None),(17,None),(21,None,dict(fx=[['keybars',-.9,-14,1.6]])),(23,None),(24,None),(25,None),(26,None),(27,None),
(39,None,dict(sec='ruth')),(41,None),(42,[2,3]),(43,None),(46,None),(47,None),(48,None),
(55,None,dict(sec='dart')),(56,None,dict(pics=[['s56a',.05,1.45],['s56b',.05,1.4],['s57',.05,3]])),
(61,None,dict(sec='meat')),(62,None,dict(pics=[['s62a',.05,3]])),(63,None,dict(pad=.25)),(71,None),(72,None),(73,None,dict(pics=[['s73a',.1,.88],['s73b',.05,3]])),(74,None),
(76,None,dict(sec='key')),(78,None,dict(pics=[['s78a',.15,1.45],['s78b',.05,.95],['s78d',.1,3]])),(80,None),(83,None),(84,None),(85,None),(88,None),(89,None),(91,None,dict(pics=[['s90',.3,1.25],['s91a',.1,1.25],['s91b',.2,3]])),
(93,None,dict(sec='count')),(94,None),(95,None),(96,None),(98,None,dict(pad=.5)),(99,None),(100,None),(101,None,dict(pics=[['s101a',.1,1.45],['s101c',.1,3]])),
(102,None,dict(sec='fourth')),(103,[2,2]),(109,None,dict(pics=[['s109a',.0,1.35],['s109b',.05,3]])),(110,None),(111,None),(112,None,dict(pics=[['s112a',.1,1.95],['s108c',.1,3]])),(113,None,dict(pad=6.35,mute=['roar'],pics=[['s113a',.3,1.75],['s113b',.1,.95],['s113c',.05,.95],['s113e',.05,1.15],['s113f',.0,1.9],['s113k',.05,2]],fx=[['roar',4.72,-1]])),(114,None,dict(pics=[['s114a',1.45,2.75],['s114b',.1,3]])),(115,None),(116,None),
(117,None,dict(sec='click')),(118,None,dict(pics=[['s26a',.4,1.2],['s118b',.05,3]])),(119,None,dict(pics=[['s119a',.1,2.0],['s119b',.1,3]])),(120,None,dict(pad=.35,pics=[['s119c',.0,3]])),
(121,None,dict(sec='week')),(122,None),(123,None),(124,None,dict(pad=2.5,pics=[['s124a',.1,1.75],['s124b',.85,3.4]]))]
SY={};FACE=set()
exec(open(R+'/short_words.py').read()) if os.path.exists(R+'/short_words.py') else None
o=[]
for q in L:
    x=dict(l=q[0]);x.update(q[2] if len(q)>2 else {})
    if q[1]: x['s']=q[1]
    if q[0] in SY: x['sy']=SY[q[0]]
    if q[0] in FACE: x['face']=1
    o.append(x)
hum=['hum',-42]
json.dump(dict(top='THE FULL STORY',gap=.22,sec_gap=.42,card=2.5,last=.5,lead=.1,short=.85,lines=o,cue=dict(l=39,at=.0,len=2.8),tops=[dict(t=['GUS FORGETS','THINGS NOW'],l=24,at=.3,len=3.4),dict(t=['SULTAN WILL BE','PUT DOWN TONIGHT'],l=56,at=1.3,len=3.0),dict(t=['RUTH’S DART HITS','THE LIONESS'],l=115,at=-.35,len=2.4)],
 bed={k:hum for k in('cage','before','ruth','dart','meat','key','count','fourth','click','week')},
 music=[dict(m='confront',**{'from':0,'to':15},g=-35,out=.4,fade=.9),dict(m='mother',**{'from':15,'to':27},g=-33,out=.4),dict(m='unease',**{'from':27,'to':46},g=-35),dict(m='dread',**{'from':46,'to':61},g=-35),dict(m='unease',**{'from':61,'to':76},g=-35),dict(m='confront',**{'from':76,'to':93},g=-34),dict(m='dread',**{'from':93,'to':98},g=-34,out=-.1,fade=.5),dict(m='dread',**{'from':101,'to':113},g=-34,out=2.0,fade=1.2),dict(m='mother',**{'from':117},g=-34)],
 end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/short_plan.json','w'),ensure_ascii=False,indent=0)
