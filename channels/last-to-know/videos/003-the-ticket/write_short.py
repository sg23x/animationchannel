"""Writes shorts_full.json: the whole story in one tall video under 3 minutes. (line, part of the line or '', extras). Then: SET=shorts_full python3 library/shorts.py 003 plan"""
import json,os
R=os.path.dirname(os.path.abspath(__file__));S={l['id']:l for l in json.load(open(R+'/script.json'))['lines']}
P=json.load(open(R+'/short_windows.json')) if os.path.exists(R+'/short_windows.json') else {}   # {"s1a":{"cx":[.5],"z":[.8]}}
L=[(1,''),(2,''),(4,''),(6,''),(7,'Two days later, his last card came.'),(8,'You never opened it.'),
(11,'The gas station where he bought his tickets.'),(12,'There’s a poster on the door. 90 million dollars.'),(13,'At midnight, the ticket is dead.'),(14,'You run back and tear it open.'),(16,'All six are right.'),
(17,''),(18,''),(19,'June, the cashier.'),(21,''),(23,'And Cole, a state trooper.'),
(26,'Inside is your dad’s handwriting, in blue ink.'),(27,''),(28,'There’s more.'),(30,'Once it’s scanned, whoever has the paper gets the money.'),(31,'Only June has the code for the machine.'),(33,'The dish on the roof is covered in ice, honey.'),
(34,'The ticket goes back into the card.'),(35,''),(38,''),(39,''),
(47,''),(53,'You kick it.'),(54,'The ice breaks off.'),(60,''),(61,''),(62,'No blue ink. No happy birthday, kid.'),(63,''),
(79,''),(80,''),(85,''),(86,'Buck’s hand is in your jacket.'),(88,''),
(94,''),(97,''),(98,''),(104,'June has the real one.'),(106,'June’s garage.'),(110,''),(111,''),(115,''),(116,''),(117,'If he arrests her now, nobody can scan the ticket.'),
(121,'She types the code.'),(123,''),(124,''),(127,'Her smile disappears.'),(128,''),(129,''),(130,''),(132,''),(133,''),
(135,''),(136,''),(137,'I searched his whole car.'),(138,''),(139,'You take the ticket. Cole takes June.'),(143,'For the first time, you read it to the end.'),(144,''),(145,''),(146,''),(147,''),(148,''),(149,''),(150,'')]
X={2:dict(gap=.25),17:dict(gap=.35),35:dict(gap=.45),61:dict(gap=.35),79:dict(gap=.5),97:dict(gap=.4),121:dict(gap=.35),132:dict(gap=.6),133:dict(gap=.5),135:dict(gap=.6),143:dict(gap=.6),147:dict(gap=.4,pad=1.2),148:dict(gap=.5),150:dict(gap=.4,pad=.4)}
SY={139:1480,31:1420,1:1420,2:1420,12:1540,13:1560,14:1450,16:850,26:1580,27:1580,28:1580,61:1480,62:1480,80:1480,121:1640,128:1580,143:1580,144:1580,145:1580,146:1580,79:1530,106:1500,115:1560,124:1480,127:1600,135:1660,138:1560,149:1520,148:1520,150:1520,147:1500,23:1420,19:1420,33:1480,111:1450}
FACE={136,79,80,106,115,17,33,104,116,130,132,133,135,137,138,144,145,146}   # only the name, no round portrait: the person is in the picture, or the portrait would cover something
o=[]
for i,t in L:
    w=S[i]['say'].split();x=dict(l=i,cx=[.5],z=[.72])
    if t:
        q=t.split();k=next(n for n in range(len(w)) if w[n:n+len(q)]==q);x['w']=[k,k+len(q)-1]
    x.update(X.get(i,{}));x.update(sy=SY[i]) if i in SY else None;x.update(face=1) if i in FACE else None;x['pic']=P;o.append(x)
n=sum((x['w'][1]-x['w'][0]+1) if 'w' in x else len(S[x['l']]['say'].split()) for x in o);print(len(o),'lines',n,'words')
json.dump(dict(note='One video under 3 minutes with the whole story and the ending. Written by write_short.py',top='THE FULL STORY',parts=[dict(recap='',cue=dict(l=38,at=.2,len=3.6),end=dict(yt=['THE LONG FILM','IS ALREADY ON MY CHANNEL','SUBSCRIBE FOR MORE'],ig=['THE LONG FILM','IS ON YOUTUBE','FOLLOW FOR MORE']),
 music=[['unease',0,-37],['dread',35,-37],['confront',60,-36],['dread',79,-37],['confront',86,-36],['dread',97,-37],['confront',117,-36],['dread',127,-37],['mother',143,-35],['dread',148,-37]],lines=o)]),open(R+'/shorts_full.json','w'),ensure_ascii=False,indent=0)
