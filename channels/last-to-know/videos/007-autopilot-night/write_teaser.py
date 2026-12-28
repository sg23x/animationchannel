"""The teaser: 25 to 45 seconds, cut at the strongest question. Never in it: Dr. Webb, the key, the river, the truth. Then: SET=teaser python3 library/short_full.py ltk-007"""
import json,os
R=os.path.dirname(os.path.abspath(__file__));hum=['hum',-42]
SY={'h1':1500,8:1580,23:1500,24:1560,26:1500,27:1640,28:1500,29:1500,30:1500,33:1500,35:1500}
L=[('h1',dict(sec='chair',pics=[['s1b',.0,5]])),(2,{}),(8,dict(pics=[['s8a',.1,2.75],['s15a',.3,1.08],['s8b',.3,5]])),(23,dict(sec='mask')),(24,{}),(26,{}),(27,dict(pad=.3)),(28,{}),(29,{}),(30,{}),(33,{}),(35,dict(pad=.5))]
json.dump(dict(top='',gap=.34,sec_gap=.6,card=3.0,last=.4,lead=.1,short=.85,lines=[dict(l=i,**x,**({'sy':SY[i]} if i in SY else {})) for i,x in L],
 tops=[dict(t=['YOUR HUSBAND,','AFTER THE DENTIST'],l='h1',at=.0,len=2.9,size=84),dict(t=['HE DOESN\'T KNOW YOU'],l=2,at=.0,len=1.5,size=84),dict(t=['HE THINKS YOU ARE','A STRANGER'],l=23,at=.0,len=1.6,size=84)],
 bed=dict(chair=hum,mask=hum),music=[dict(m='unease',**{'from':0,'to':23},g=-34,fade=.9),dict(m='dread',**{'from':23},g=-33)],
 end=dict(yt=['WHAT DID BEN DO?','THE FULL STORY IS LINKED BELOW','SUBSCRIBE FOR MORE'],ig=['WHAT DID BEN DO?','THE FULL STORY IS ON YOUTUBE','FOLLOW FOR MORE'])),open(R+'/teaser.json','w'),ensure_ascii=False,indent=0)
