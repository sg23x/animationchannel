#!/usr/bin/env python3
"""Writes script.json and story.md's page. One tuple a line: part, speaker, words, rest before it, picture before or with it, direction. Video 6, The alert.
python3 write_script.py [OUTDIR]   OUTDIR: one small text file for each part (only the spoken lines), for a blind listener"""
import json,os,re,sys
N,Y,M,A_,R='','YOU','MIA','ANNA','RIDER'
HEAD={1:'EVERY PHONE',2:'TEN STEPS',3:'THE KITCHEN',4:'THE RADIO',5:'THE CROSSING',6:'THE TRUNK',7:'BLUE LIGHTS',8:'TWELVE',9:'ALL OF THEM',10:'WALTER'}
A=[
# 1 EVERY PHONE
(1,M,"Daddy, why does every phone say you stole me?",.3,"Sun, wooden tables at a highway rest stop. Every phone screams at once. Mia, six, two braids, looks at a phone on the next table. A motorbike helmet lies beside it.","cheerful, curious"),
(1,N,"It’s you. On every single screen.",.6,"Phones on tables, in hands, in a stroller: the same picture of you on all of them. STOLEN: MIA, 6."),
(1,M,"M, I, A. That’s me!",.4,"Her finger under the letters, one after the other."),
(1,N,"Mia is six. She just learned to read. And you’re her father.",.5),
(1,N,"A rest stop, eleven in the morning. Forty people look up at you.",1.6,"The alarm stops. Heads turn, one after the other. A fork falls."),
(1,M,"Daddy!",1.2,"A big man takes her hand and pulls her behind his back. Her lemonade lies on the ground.","screaming"),
(1,Y,"She’s my daughter! Call her mother! Ask her!",.4,None),
(1,N,"Somebody holds out a phone. All you have to do is type the number.",.8,"A woman’s face, a phone in her hand."),
(1,N,"You don’t know it. It’s in your own phone. And your pocket is empty.",1.6,"Your finger over the keys. It does not move. The woman pulls her phone back."),
(1,N,"Then you read the last line under your picture.",.8),
(1,N,"Reported by her mother.",.6,"REPORTED BY HER MOTHER.","slowly"),
# 2 TEN STEPS
(2,M,"Let me go! That’s my daddy!",1.3,"The big man looks at her. He looks at you. His hand opens. She runs into your arms.","screaming"),
(2,N,"Ten steps to the car. Forty phones point at you. Nobody knows who’s right.",2.0,"You hold her. The crowd opens, step by step."),
(2,Y,"We’re going home, Mia. To Mommy. She has to tell them.",.6,"Belt, click. The backpack lands beside her on the back seat."),
(2,N,"At the next table, one woman isn’t filming. She puts on her helmet.",1.0,"Red jacket, black helmet. She looks at your car."),
# 3 THE KITCHEN
(3,N,"Home is an hour away. And the radio already knows your car.",1.7,"Fields, sun. A small red light on the radio."),
(3,N,"By twelve, every road will be closed.",.5),
(3,N,"Why would your own wife do this?",1.2,"Your hands on the wheel. The road."),
(3,N,"An hour ago, Anna was still helping you pack.",.6,"Warm light, a kitchen. Mia draws at the table, a sheet of gold stars beside her. On the table a hat, a teddy, a sweater, a small brown paper bag, as for a lunch. Your phone, dark, half under a box of corn flakes."),
(3,A_,"Hat. Teddy. Sweater...",.5,None),
(3,Y,"I know, Anna. I never forget.",.3,"You take the things out of her hands and pack them yourself.","warm, a little proud"),
(3,M,"I have a star for you, Daddy!",.8,"Mia sticks a gold star on the back of your hand. It stays there for the whole film."),
(3,N,"Since Monday, you don’t live here anymore. This is your first Saturday with Mia.",1.5),
(3,A_,"Dan? You’ll bring her back, right?",.8,"Anna in the door. You are on the stairs already, Mia on your arm.","quietly, afraid"),
(3,Y,"Of course I will.",.5,None),
(3,N,"If they believe her now, you’ll never be alone with Mia again.",2.6,"The car drives off. At a bus stop an old man lifts his hat to Mia, and she waves. A small brown bag stands beside him. Then the road again, your hands, the gold star."),
# 4 THE RADIO
(4,A_,"Dan, please. If you can hear me, don’t...",1.2,"Out of the radio, suddenly. Mia sits up.","crying, out of the radio"),
(4,M,"Make Mommy stop crying!",.1,"Mia, both hands on her ears.","crying"),
(4,N,"You switch it off.",1.2,"Your finger. Click. It is quiet."),
(4,M,"Is Mommy mad at us?",1.2,"Mia in the mirror.","small"),
(4,Y,"No, sweetheart. She’s scared.",.7,None,"quietly"),
(4,N,"In the mirror, there’s a light. It’s the motorbike.",1.0),
# 5 THE CROSSING
(5,N,"A train crossing. The barrier comes down right in front of you.",.9),
(5,N,"Cars behind you. A train in front. You can’t go anywhere.",1.2,"Wagon after wagon, so loud that the windows shake."),
(5,N,"Then all the phones scream again.",1.2,"In the car behind you a man looks at his phone. He looks at your car. His door flies open."),
(5,N,"At the rest stop, they stepped back. Now they run at you.",1.5),
(5,N,"They point at the back seat. At Mia.",1.6,"Hands hit the glass. Mouths wide open."),
(5,N,"They shout something. The train is louder.",1.6,"The train rolls over everything, you cannot understand one word."),
(5,M,"N... O... T...",1.0,"Somebody presses a phone flat on Mia’s window. Her head and one braid cover it, you only see the light on her face and her finger on the glass."),
(5,Y,"Head down, Mia! Don’t look!",.2,"She puts her head on her knees.","shouting"),
(5,N,"The woman with the helmet pulls at Mia’s door.",.9,"The handle, a black glove, twice. It is locked."),
(5,N,"The barrier goes up. You drive.",1.2,"The last wagon. She lets go and steps back, all the others too. Then she runs to her motorbike, behind the row of cars."),
(5,M,"Are they taking me away?",1.2,"The crossing gets small behind you.","very small"),
(5,Y,"Nobody’s taking you out of this car. Not until we’re with Mommy. I promise.",0.7,None,"firmly"),
# 6 THE TRUNK
(6,N,"They all pointed at the back seat. So you stop, and you search it.",1.0,"The side of a country road, fields. Doors open. Your hands under the seats."),
(6,N,"Hat, teddy, sweater. You packed it all yourself. Nothing.",.8,"Hat, teddy, sweater, the brown paper bag. Your hands push it all back in."),
(6,N,"In the trunk, there’s only your bed. Since Monday, you sleep in this car.",.9,"A suitcase, a pillow, a blanket."),
(6,M,"The phone said NOT, Daddy.",1.4,"She sits in the open door, the backpack in her arms.","puzzled"),
(6,Y,"Not what?",.9,"You kneel down in front of her."),
(6,M,"I don’t know. You said, don’t look.",1.2,None,"small, honest"),
(6,N,"You try the radio. Only music. And there’s the motorbike again.",1.3,"Your finger presses the button. A cheerful song. You wait. Then, far away on the long road behind you, a light. Doors shut, you drive."),
# 7 BLUE LIGHTS
(7,N,"Five to twelve. One more hill, and you’re home.",0.9),
(7,N,"On the hill, there’s a white car. And blue lights.",1.2,"Far away and small: police cars across the road. Beside them, half behind a tree, a white car."),
(7,N,"They haven’t seen you yet. You could drive up there and explain it all.",0.8,"Your foot is already on the brake. In the mirror, far back, a small light."),
(7,N,"But if they take her now, there won’t be a second Saturday.",.8),
(7,M,"Daddy. You promised.",1.4,"Mia in the mirror. She holds the teddy.","very small"),
(7,N,"There’s an old road through the forest. It goes home, too.",2.8,"Your hands on the wheel, the gold star. They turn it. Behind the trees, far back, the motorbike races past the forest road, and its red brake light goes on."),
(7,N,"You pull the gate shut behind you. And you put the chain on.",1.4,"An old gate of three wooden bars, a chain, a rusty hook. You have to hit it in with your hand."),
(7,N,"The motorbike stops at the gate. There’s a child’s seat on it.",1.7,"Only in the mirror, already far away and small. It stands in the grass beside the gate post."),
(7,N,"The woman puts her hand on her mouth.",2.4,"She has taken off the helmet. She shakes the gate, it holds. Then the flat hand on her mouth, and her head: no, no, no."),
(7,M,"She wants us to be quiet.",2.2,"Mia looks out of the back window and puts a hand on her own mouth.","whispers"),
# 8 TWELVE
(8,N,"Nobody behind you.",2.0,"Trees, sun."),
(8,M,"Did we win?",2.2,"Only birds.","hopeful"),
(8,Y,"Yes. We won.",.7,None),
(8,N,"Your watch beeps. Twelve o’clock. For this, you always stop.",1.8,"Mia laughs, for the first time since the rest stop. Beep. Beep. The car stands in the sun."),
(8,N,"Every day at twelve: one small pill for her heart, and a gold star.",.9,"The backpack. Hat, teddy, sweater, the brown paper bag. It is still stapled shut. You tear it open."),
(8,N,"You never miss it. Not even today.",.5),
(8,M,"Mine are white.",2.4,"The staple, the paper. In your palm lies one small pill. It is yellow.","puzzled"),
(8,R,"Stop!",3.7,"You look at the pill. The little bottle is in your other hand. You begin to turn it round, to read the name. Then far away, between the trees, a red jacket. She runs.","shouting from far away"),
(8,Y,"It’s only a new color. Quick, before they come!",1.1,"You look at the woman. The bottle falls into the grass.","afraid, hurried"),
(8,M,"W... A... L... Daddy, who’s Walter?",4.0,"Your hand, the water. She swallows. She sticks a gold star on her own hand. She picks up the little bottle and reads it, as she reads everything.","reading, then curious"),
# 9 ALL OF THEM
(9,R,"Did you give it to her?",4.0,"Only the watch. Beep. Beep. You turn the bottle round: WALTER. The woman, out of breath, on her knees in the grass.","out of breath"),
(9,R,"Drive! Back to the hill! No signal here!",2.3,"You cannot answer. The open bottle is in your hand. She sees it.","shouting"),
(9,M,"NOT... the... pill.",2.4,"The car races back. On the back seat the woman, her arm round Mia, her phone in Mia’s hands. Mia reads it to the end.","reading"),
(9,A_,"Dan, please. If you can hear me, don’t give her the pill!",.9,"One second each, the engine under all of it: Anna at a police microphone, crying. The hands on the glass. The hand on the mouth.","crying, out of the radio"),
(9,N,"Nobody was hunting you. They were all trying to tell you.",1.0,None,"slowly"),
(9,M,"Daddy, I’m tired.",1.2,"Mia’s head sinks on the woman’s arm."),
(9,R,"Faster! The wrong pill can stop a heart! Mia, stay awake!",.4,None,"afraid"),
(9,N,"And then you’re standing in front of your own chain.",1.0),
(9,R,"Dan! Her eyes are closing!",2.9,"Your fingers slip off the hook. Once. Twice.","shouting"),
(9,N,"For an hour, you hoped nobody would see you.",1.4,"The gate swings open, the motorbike still stands in the grass. The road, the hill, the blue lights."),
(9,N,"Now you keep your hand on the horn.",.5,"The horn, on and on. The police cars roll apart. All the cars that hunted you stand on the grass."),
(9,N,"The white car. It was waiting for you the whole time.",1.0,"Its doors are open. A bed, a blanket."),
(9,Y,"Read to me, Mia! What does that say?",.8,"You carry her. The big letters on the white car.","begging"),
(9,M,"A... M...",1.4,"Her eyes. The letters blur. Her hand slips off your neck.","almost asleep"),
# 10 WALTER
(10,N,"One hour later.",3.2,"One second of black, the siren fades. A hospital corridor, daylight. A closed door with a small window. Anna in front of it."),
(10,Y,"Will she wake up?",1.0,None),
(10,A_,"They don’t know yet.",.8,None,"empty, quiet"),
(10,A_,"The pharmacy mixed up two bags. Ours and an old man’s. Nobody can find him.",1.2,None,"quiet"),
(10,A_,"I called you right away. It rang on my kitchen table.",.7,"The kitchen. Under the box of corn flakes a phone lights up."),
(10,Y,"So you told them I stole her.",1.0,None),
(10,A_,"For a wrong pill, they send one car. For a stolen child, they wake up everybody.",.8,None,"firmly"),
(10,A_,"They sent your picture first. The part about the pill came later.",.7),
(10,Y,"I never forget her pill.",1.8,"You look at the gold star on your hand.","broken"),
(10,A_,"I know. That’s why.",1.0,"She takes the hand with the star. Behind the small window in the door a light goes on.","warm"),
(10,M,"Did Walter get mine?",4.4,"The door opens. The bed by the window. A small hand moves. Mia opens her eyes and looks at you both.","sleepy, soft"),
# after it: 6 seconds, nobody speaks. You look at Anna. Then every phone in the corridor screams: an old man with a hat. WALTER, 81. NOT THE PILL. Last picture, silent: a bench at a lake, far away, the old man in the sun, on his knees a small brown bag. His fingers pull at the staple. Cut
]
SHORT=dict(speaker='MIA',say="Daddy, did you steal me?",tag='',other=["Every phone says you stole your daughter.","Daddy, the phones say you stole me."])
NUM=[]
FX={}
VFX={"Dan, please. If you can hear me, don’t...":'radio',"Dan, please. If you can hear me, don’t give her the pill!":'radio',"Stop!":'memory'}
P0=os.path.dirname(os.path.abspath(__file__));NUDGE=json.load(open(P0+'/nudge.json')) if os.path.exists(P0+'/nudge.json') else {}
lines=[]
for n,x in enumerate(A,1):
    p,s,t,g=x[:4];v=t;g=round(g+NUDGE.get(str(n),0),6)
    for a,b in NUM: v=v.replace(a,b)
    l=dict(id=n,part=p,speaker=s,say=t,gap=g,shot=f's{n}')
    if len(x)>4 and x[4]: l['see']=x[4]
    if len(x)>5: l['tag']=x[5]
    if n in FX: l['fx']=FX[n]
    if s=='MIA': l['fx']='kid'
    if t in VFX: l['fx']=VFX[t]
    if v!=t: l['voice']=v[0].upper()+v[1:]
    lines.append(l)
lines[-1]['tail']=8.5   # nobody speaks, every phone screams, Walter's picture, then the closing frame
json.dump(dict(title="The alert (working name)",twist="Nobody was hunting you. They were all trying to tell you one thing: not the pill",clues=["Mia reads everything that has letters","The brown paper bag, stapled shut: on the kitchen table, in the search, at twelve","The old man at the bus stop with the same brown bag","The gold star on your hand","Anna's sentence on the radio stops at don't","After the second alarm they run toward you, not away","N, O, T","They all point at the back seat, where the backpack lies","A white car beside the blue lights","The hand on the mouth","Mine are white"],lines=lines,hook_short=SHORT,short_lines=[dict(id='n1',speaker='',say='And a woman on a motorbike follows you.')]),open(P0+'/script.json','w'),ensure_ascii=False,indent=1)
w=[len(l['say'].split()) for l in lines];FULL=[];tot=sum(len(l.get('voice',l['say']).split()) for l in lines)
print(len(lines),'lines',tot,'spoken words, longest',max(w),[(l['id'],x) for l,x in zip(lines,w) if x>16]);print('says/asks:',[l['id'] for l in lines if not l['speaker'] and re.search(r'\b(says|asks|tells|whispers|answers)\b',l['say'])])
print('narrator',sum(len(l['say'].split()) for l in lines if not l['speaker']),'words, others',sum(len(l['say'].split()) for l in lines if l['speaker']),'| silent pictures over 2 s:',sum(1 for l in lines if l['gap']>=2),round(sum(l['gap'] for l in lines if l['gap']>=2)),'s')
t=0
for p in HEAD:
    q=[l for l in lines if l['part']==p];n=sum(len(l.get('voice',l['say']).split()) for l in q)/2.75+sum(l['gap'] for l in q);print(p,HEAD[p],f'{int(t//60)}:{int(t%60):02}',round(n),'s');t+=n
print('about',f'{int(t//60)}:{int(t%60):02}')
if len(sys.argv)>1:
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for p in HEAD: open(f'{o}/{p}.txt','w').write('\n'.join(f"{l['speaker'] or 'NARRATOR'}: {l['say']}" for l in lines if l['part']==p)+'\n')

# the page in story.md, always the same words as the script
P=[];M0=0
for p in HEAD:
    b=[]
    for l in lines:
        if l['part']!=p: continue
        if l.get('see'): b.append(f"*({l['see']})*")
        b.append((f"**{l['speaker']}:** " if l['speaker'] else '')+l['say'])
    P.append(f"### {p}. {HEAD[p].capitalize()}\n"+'\n'.join(b))
END="*(Nobody speaks. Anna looks at you. Then every phone in the corridor screams at once. On all of them: the old man with the hat. WALTER, 81. NOT THE PILL. Last picture, silent: a bench at a lake, far away, nobody near him, the old man in the sun, on his knees a small brown paper bag. His fingers pull at the staple. Cut.)*"
f=P0+'/story_notes.md';open(P0+'/story.md','w').write((open(f).read() if os.path.exists(f) else '')+'\n## The page, the same words as the script\n'+'\n\n'.join(P)+'\n'+END+'\n')
os.makedirs(P0+'/blind',exist_ok=True)
for i,p in enumerate(P,1): open(f'{P0}/blind/{i}.md','w').write(p.split('\n',1)[1]+('\n'+END if i==len(P) else '')+'\n')
