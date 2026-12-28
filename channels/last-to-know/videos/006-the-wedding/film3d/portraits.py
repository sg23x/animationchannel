"""round portraits for the name tags"""
import film as FM;from look import *;import numpy as np
FM.load();S3=FM.S3
for n,w,o,k in(('DANIEL','daniel','suit',dict(bin=.35,smile=.25)),('MAYA','maya','green',dict(smile=1.0,corner=.3,jaw=.05,squint=.3,bout=.4)),('OWEN','owen','owen',dict(bin=.3)),('YOU',None,None,None)):
    s=FM.scene(420,420,48);S3.light()
    if w: p=FM.K3.Person(w,o,(0,0,0,0));lamp((-70,-85,45),(0,0,-3),40,105000,(1,.9,.8));p.pose(k);cam((-30,-150,2),(0,0,-6),(118 if w!='maya' else 104))
    else: b=FM.Standing((0,0,.0),FM.HD['bouquet']);b.pose(20);lamp((-120,-90,40),(0,0,-20),60,160000,(1,.9,.8));cam((-90,-120,-10),(0,2,-27),104)
    shoot('/home/claude/animationchannel/channels/last-to-know/videos/006-the-wedding/film3d/pics/tag_%s.png'%n)
