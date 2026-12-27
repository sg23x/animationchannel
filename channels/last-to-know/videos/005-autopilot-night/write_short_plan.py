"""The plan of the short version. (line, sentences from-to or None, extras). Then: python3 library/short_full.py ltk-005"""
import json,os
R=os.path.dirname(os.path.abspath(__file__))
# since 27 December 2026, 2:24 pm (owner: "slightly confusing", "everything happened so fast"): one line of story, half the lines, nine new clear sentences (n1 to n9, short_lines in script.json), more air.
# Out: the dart and Sultan's last night, the bet with the meat, the noise of the motor, Daniel, one click and two clicks.
L=[('h1',None,dict(sec='cage',pics=[['s1a',.0,2.0],['s2b',.05,3]])),(3,None),(4,None),
('n1',None,dict(pics=[['s6a',.0,3.15],['s2a',.0,3]])),
(24,None,dict(sec='before')),(25,None,dict(pics=[['s25',.05,1.9],['s17b',.0,3]])),(16,None),(17,None,dict(pad=.3)),
('n2',None,dict(pics=[['s19a',.05,2.7],['s19b',.35,3]],fx=[['keybars',1.0,-14,1.8]])),(21,None),('n3',None,dict(pad=.3,pics=[['s22a',.3,1.3],['s22c',.02,3]])),
(8,None,dict(sec='now')),(9,None),('n4',None,dict(pics=[['s13',.05,2.9],['s12a',.05,3.2],['s12b',.0,3]])),(14,None,dict(pad=.3,pics=[['s14',.3,3]])),
(39,[1,1],dict(sec='ruth')),(41,None),(42,None,dict(pics=[['s42b',.05,1.95],['s26c',.05,1.25],['s42b',2.0,3]])),(43,None),(46,None,dict(pad=.5)),(47,None,dict(pad=.5)),(48,None,dict(pad=.3)),
(53,None,dict(sec='key')),('n5',None,dict(pad=.3,pics=[['s75',.3,1.95],['s76',.3,1.6],['s78a',.15,1.35],['s78b',.05,3]])),(80,None),('n6',None,dict(pad=.6,pics=[['s86',.0,5]])),(84,None),(85,None),(89,None),(91,None,dict(pics=[['s90',.3,1.4],['s91a',.1,1.6],['s91b',.2,3]])),
(93,None,dict(sec='count')),(94,None,dict(short=.85)),(95,None,dict(pad=.2)),(98,None,dict(pad=.5)),(99,None),(101,None,dict(pad=.4,pics=[['s101a',.1,1.6],['s101c',.1,3]])),(102,None,dict(pad=.3)),
(108,None,dict(sec='fourth',pics=[['s108a',.05,2.1],['s108b',.05,2.3],['s108c',.05,3]],pad=.4)),(109,None),(110,[2,2],dict(pad=1.4,pics=[['s110b',.1,1.9],['s111a',.3,3]])),(112,[1,1],dict(pad=.2)),(113,None,dict(pad=6.35,mute=['roar'],pics=[['s113a',.3,1.75],['s113b',.1,.95],['s113c',.05,.95],['s113e',.05,1.15],['s113f',.0,1.9],['s113h',.05,3]],fx=[['roar',4.72,-1]])),('n7',None,dict(pad=.6,pics=[['s113i',.0,.85],['s113j',.0,.85],['s113k',.0,1.1],['s114a',2.3,4]])),
('n8',[1,2],dict(sec='why',pics=[['s97a',.05,3]])),('n8',[3,3],dict(pad=.2,pics=[['s26c',.05,3]])),('n8',[4,4],dict(pad=.8,pics=[['s26a',.9,1.55],['s118b',.0,3]])),
('n9',None,dict(sec='week',pics=[['s121',.0,2.6],['s123a',.0,3]])),(122,None),(123,None,dict(pics=[['s123c',.0,3]])),(124,None,dict(pad=2.5,pics=[['s124a',.1,2.1],['s124b',.85,3.4]]))]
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
json.dump(dict(top='THE FULL STORY',gap=.62,sec_gap=1.1,card=2.5,last=.5,lead=.1,short=1.3,lines=o,cue=dict(l=48,at=.0,len=2.4),tops=[dict(t=['EARLIER','THAT DAY'],l=24,len=2.6),dict(t=['SULTAN ROARS =','ALL LIE DOWN'],l=21,at=.9,len=2.9,size=84),dict(t=['NOW'],l=8,len=1.7),dict(t=['7:00','4 LIONS COME IN'],l='n4',at=3.4,len=3.4),dict(t=['GUS SAW','1 LION'],l=43,at=.9,len=2.2),dict(t=['GUS: A LION','IS OUT THERE'],l=46,at=.1,len=2.9),dict(t=['RUTH: ALL 4','COME IN HERE AT 7:00'],l=47,at=.1,len=3.1,size=78),dict(t=['6:56'],l='n5',at=2.2,len=3.0),dict(t=['ONLY 3 COME IN =','1 IS OUT HERE'],l='n6',at=1.6,len=3.2,size=84),dict(t=['7:00'],l=89,at=.0,len=2.9),dict(t=['THE KEY:','SIGNAL FOR SULTAN'],l=109,at=1.2,len=2.6),dict(t=['SULTAN ROARS'],l=113,at=5.0,len=2.2),dict(t=['NOT LOCKED: THE','LION PUSHED IT OPEN'],l='n8b',at=.5,len=2.6,size=84)],
 bed={k:hum for k in('cage','before','now','ruth','key','count','fourth','why','week')},
 music=[dict(m='confront',**{'from':0,'to':24},g=-35,out=.4,fade=.9),dict(m='mother',**{'from':24,'to':8},g=-33,out=.4),dict(m='unease',**{'from':8,'to':46},g=-35),dict(m='dread',**{'from':46,'to':53},g=-35),dict(m='unease',**{'from':53,'to':89},g=-35),dict(m='confront',**{'from':89,'to':93},g=-34),dict(m='dread',**{'from':93,'to':98},g=-34,out=-.1,fade=.5),dict(m='dread',**{'from':101,'to':113},g=-34,out=2.0,fade=1.2),dict(m='mother',**{'from':'n8'},g=-34)],
 end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/short_plan.json','w'),ensure_ascii=False,indent=0)
