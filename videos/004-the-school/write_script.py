#!/usr/bin/env python3
"""Writes script.json. One tuple a line: part, speaker, words, rest before it, picture before it (only where the picture says more than the words), direction. Video 4, The school.
python3 write_script.py [OUTDIR]   OUTDIR: one small text file for each part, for a blind reader"""
import json,os,re,sys
N,Y,L,H,T='','YOU','LILY','MS. HALE','TOM'
HEAD={1:'THE VIDEO',2:'THE WORD',3:'TOM',4:'THE GIRL IN YELLOW',5:'THE LOCKER',6:'THE NOD',7:'SIX O’CLOCK',8:'THE WORD AGAIN'}
A=[
# 1 THE VIDEO
(1,H,"Lily? You already picked her up.",0),
(1,N,"You just got here.",.5),
(1,N,"Ms. Hale, her teacher, shows you the video from the front door.",.5),
(1,N,"A man walks out. Your green jacket. Your walk.",.8,"The camera over the door. The man is only seen from behind. The ground is wet, there is a puddle. In the corner only the time, no date."),
(1,N,"He’s holding your daughter’s hand.",.5),
(1,N,"She’s wearing the yellow raincoat you buttoned up for her this morning.",.7,"Her other hand is empty."),
(1,N,"At the door she jumps, like she always does.",.5),
(1,N,"The clock in the corner reads 4:30. Right on time.",.5),
(1,H,"See? Ten minutes ago.",.4),
(1,N,"Ten minutes ago, you were stuck in traffic with a dead phone.",.6),
(1,N,"Late, like almost every day.",.4),
(1,Y,"That’s not me. Get on the microphone. Call her!",.5),
(1,H,"Lily? Come to the front door, please.",1.0,"A chime. Her voice comes out of every loudspeaker."),
(1,N,"It echoes down every hallway, up to the men pulling a tent over the school.",.6,"The whole school from outside. A huge striped tent already covers half of it. On the roof, the workers turn their heads."),
(1,N,"Termites. At six, they pump in sulfuryl fluoride. A poison gas with no smell at all.",.5),
(1,N,"That’s her bench. She waits for you there every day.",2.4,"The empty hallway. Silence. Nobody comes. (2 seconds)"),
(1,N,"It’s just the two of you. Nobody else picks her up.",.5),
(1,N,"And now a man who looks just like you has Lily.",.6),
# 2 THE WORD
(2,N,"Two cops are on the corner, blocking the road for the gas truck.",.8),
(2,Y,"Help! Somebody took my daughter!",.4),
(2,N,"But one thing makes no sense. Lily would never go with a stranger.",.9),
(2,N,"This morning.",1.0,"First sun in the hallway at home. Her bedroom door is shut. You try the knob: locked."),
(2,Y,"It’s me.",1.35),
(2,L,"What’s the secret word?",.5),
(2,Y,"It’s Dad.",.5),
(2,L,"Dads don’t count. Voices can trick you.",.5),
(2,Y,"And if you’re hiding, when can you answer me?",.6),
(2,L,"When you say the word.",.5),
(2,N,"So you say your secret word. Quietly, so nobody else can hear it.",1.0,"You get down on your knees and put your mouth to the keyhole."),
(2,L,"That’s our word!",3.0,"You say it into the keyhole. We hear only a muffled voice. Below, nine empty boxes fill with stars, like a password."),
(2,N,"No word, no Lily. You taught her that.",4.45,"The lock clicks, the knob turns. The door flies open. She jumps into your arms and laughs, her stuffed rabbit in her hand. You button up her yellow raincoat. (3 seconds)"),
(2,N,"Nobody else knows it.",.6),
(2,N,"So this man looks like you. He walks like you. And he knows the word.",.7),
# 3 TOM
(3,Y,"I was stuck in traffic!",1.6,"One of the cops looks at the screen. Then at your green jacket."),
(3,N,"They search the school. Closets, desks, curtains.",.7),
(3,N,"An officer lifts the lid of the bench. Old coats.",.6),
(3,H,"The lockers are empty, too. They cleared them out this morning.",3.6,"A red coat lies in the pile. He lets the lid fall. Nothing hangs out. (1 second) He goes upstairs, his steps fade. The empty hallway. One classroom door now stands open, no wider than a hand. (2 seconds) Then the office: you, Ms. Hale and the principal, with your backs to the hallway. Under her voice, somewhere outside, a soft thump."),
(3,N,"You sit down on Lily’s bench.",1.0,"Wide shot of the whole hallway. Small, at the edge of the bench: a red sleeve that was not there before."),
(3,H,"This can’t happen again.",5.0,"You cry. Nobody talks. Ms. Hale puts down her box, class photos and a mug. She lays her hand on your shoulder. The hand is shaking. (4 seconds)"),
(3,N,"Again?",.7),
(3,N,"An officer goes back to the video. The man never shows his face.",.6),
(3,H,"That’s all there is.",1.5,"The principal is watching her. Her eyes go to him, then back to the screen."),
(3,H,"They shut the cameras off right after that. For the gas.",.5),
(3,N,"Two minutes later, that picture is on every phone in town.",.7),
(3,N,"Tom, the janitor. He’s been here for 19 years.",3.4,"At the end of the hallway, the light goes out. A man stands there in the dark. Very still. His eyes are closed. (3 seconds)"),
(3,T,"She’s still in here. Every last day of school, one of them hides.",.6),
(3,T,"You search, they move.",.6),
(3,T,"Give me ten minutes. Alone, with the lights out.",.5),
(3,N,"On his cart hangs a green jacket. Just like yours.",.8),
(3,T,"That’s from the lost and found.",.6),
(3,N,"You lost one just like it last winter.",.6),
(3,N,"And his pockets are full of candy.",.9),
(3,Y,"Don’t let him in there.",.8),
(3,N,"They put Tom in the police car.",.8),
(3,T,"Then stop the gas!",.6),
(3,N,"They promise Tom one thing. They’ll check every room again.",.7),
# 4 THE GIRL IN YELLOW
(4,N,"5:15. A bus driver spotted a girl in yellow. With a man.",1.0),
(4,Y,"Stop the bus! Lily!",1.4,"The bus pulls out. You run alongside and pound on the door until it opens."),
(4,N,"It’s not her.",2.2,"A yellow sweater. She turns around."),
(4,N,"For a second, you’re the strange man in the green jacket.",2.0,"Her father pulls her behind him."),
(4,N,"5:35. Back at the school. An officer checks every room one more time.",1.0,"The tent now covers the whole school. The light in the hallway is striped, red and white."),
(4,N,"Ms. Hale sits in the hallway, her face in her hands.",.8,"Wide shot. Ms. Hale has been sitting there for a while, on Lily’s bench. There is dust on her knees. Her skirt covers the red sleeve."),
(4,N,"Every room is empty. Only the front door is still open.",4.0,"The same officer as before. He stops in front of her. He glances at the lid, then at her. He doesn’t make her get up. He lays a hand on her shoulder, and walks on. (3 seconds)"),
(4,N,"Ms. Hale comes out last. She walks up to the officer. She opens her mouth.",.6),
(4,N,"Then she sees the principal. And turns to you instead.",.9),
(4,H,"Go home. Somebody has to be there when she comes back.",.6),
(4,N,"She’s right. But something’s bothering you. Lily’s stuffed rabbit.",.8),
(4,N,"She brought it for the last day of school. She never leaves without it.",.5),
(4,N,"But in the video, her other hand is empty.",.6),
(4,N,"So it must still be in there.",.5),
(4,N,"Nobody’s watching the door. They all think you’re on your way home.",1.0,"The cops walk down the street with the parents. The police car stays in the yard, with Tom in it. The workers are at the truck."),
(4,N,"You go back inside. Only Tom sees you.",1.2,"Tom’s face behind the window of the police car. He watches you go in through the front door."),
# 5 THE LOCKER
(5,N,"5:50. The lockers are supposed to be empty.",2.6,"You, small in the long hallway, passing the bench. (2 seconds)"),
(5,N,"You try hers anyway. The combination is her birthday.",.5),
(5,N,"There’s the rabbit.",1.2),
(5,N,"And behind it, her yellow raincoat.",1.0),
(5,N,"How did she walk out in it, if it’s hanging right here?",.9),
(5,N,"At the door, she jumped. Over a puddle.",1.0,"The school video again. The puddle."),
(5,N,"Lily wears that coat rain or shine. But it didn’t rain today.",.6),
(5,N,"It rained yesterday. The screen shows the time. Never the day. And nobody asked.",.9),
(5,N,"4:30. Right on time. You’re never on time.",.8),
(5,N,"Except yesterday.",.9),
(5,N,"That man doesn’t just look like you. He is you.",1.0),
(5,Y,"Ms. Hale. Where is she?",2.4,"Steps in the hallway. They stop. Somebody gasps. You turn around: Ms. Hale. She sees the raincoat."),
(5,H,"They wanted every child out early today. I called you six times.",1.4),
(5,H,"You were late again. I only wanted to drive her home.",.5),
(5,H,"I took her by the arm. She kept saying, only my dad picks me up.",.5),
(5,H,"Then she pulled away and ran.",.5),
(5,Y,"Why didn’t you just say that?",.6),
(5,H,"Last year, I lost track of a boy. They gave me one last chance.",.7),
(5,H,"This school is all I have. I thought I’d find her in five minutes.",.6),
(5,Y,"Then what’s on today’s video?",.9),
(5,H,"Nobody walks out.",1.3),
(5,Y,"She never left.",1.4),
# 6 THE NOD
(6,N,"5:57. Something crashes, right above you.",1.0),
(6,Y,"Lily?",.5),
(6,Y,"Go! Tell them she’s in here! Tell them everything!",.5),
(6,Y,"Lily! It’s me! It’s Dad!",1.6,"She runs for the door. You run up the stairs."),
(6,N,"It’s only a hose, pushed in through the window.",1.3,"A chair lies on the floor. The window is taped shut around the hose."),
(6,N,"Outside, they’re all back. The workers. The police. The principal.",.9),
(6,N,"With every minute, the truth got more expensive.",1.6,"Ms. Hale comes out and stops right in front of them."),
(6,N,"An hour ago, it would have cost her the job. Now it means prison.",.6),
(6,N,"The principal turns to her. Everybody’s out, right?",1.0),
(6,N,"Only two people know what she did. And they’re both behind that door.",1.2),
(6,N,"You’ll come out any second, with Lily in your arms. You have to.",.7),
(6,N,"And for one second, she thinks: what if you don’t?",1.0),
(6,N,"She nods.",1.8),
(6,N,"Tom saw it. Two people went in. Only one came out.",7.0,"Nobody talks. The door shuts. The chain rattles through the handles. Her hand reaches forward, all by itself. She stops it. The padlock clicks. The last piece of the tent closes. (6 seconds)"),
(6,T,"There’s somebody in there! Open the door!",.9,"Dull, from behind the glass. He kicks at the window of the police car.","shouting, muffled"),
(6,N,"He’s been shouting for an hour. Nobody’s listening anymore.",.9),
# 7 SIX O'CLOCK
(7,N,"Six o’clock.",1.2),
(7,Y,"Hey! We’re in here!",2.2,"The hose next to you starts to hiss. You pound on the window. Outside, the truck roars. Nobody looks up."),
(7,N,"Your eyes burn. That’s chloropicrin, a tear gas. It’s only the warning.",1.0),
(7,N,"The sulfuryl fluoride comes next. And that one, you won’t even notice.",.6),
(7,N,"Downstairs, the air is still clear.",2.0,"You run down the stairs."),
(7,N,"And then you see the microphone.",3.6,"You throw yourself against the front door. The chain rattles. It doesn’t move. (3 seconds)"),
(7,Y,"Stop the gas! We’re in here!",3.6,"A memory, one second, the same picture as in the first minute: the men on the roof turn their heads. Then you press the button. A crackle. Nothing. You press it again. The chime. (3 seconds)"),
(7,N,"Outside, nobody looks at the school. They all look at Ms. Hale.",1.5),
(7,N,"The poison never came.",2.6,"The motor dies. The hissing stops. Silence. The chain falls. Every door opens, evening light, fresh air."),
(7,N,"Tom gets out of the police car. Ms. Hale gets in.",1.0),
(7,N,"They crowd into the hallway, and they all call her name.",.9),
(7,Y,"Lily, it’s over! It’s me! It’s Dad!",2.0,"The bench is hidden behind their legs. Somebody stumbles over Ms. Hale’s box and pushes it aside."),
(7,T,"You search, they move. All of you, out.",5.2,"Nothing. An officer lowers his radio. A worker looks at the floor. Nobody looks at you. (4 seconds)"),
(7,N,"The candy is for the one who hides. Every year.",8.0,"One by one, they leave. Tom turns off the light. He stands very still, with his eyes closed, exactly like the first time. He listens. (5 seconds) Then he places a wrapped candy on the floor. (2 seconds)"),
(7,T,"She isn’t lost. She’s waiting for something.",1.2),
# 8 THE WORD AGAIN
(8,Y,"And if you’re hiding, when can you answer me?",5.0,"Tom steps away and goes out, too. You are alone. The music stops. Only your own breath. (3 seconds) Then her bedroom door, this morning. Both voices are a memory, far away.","a memory, the same recording as this morning"),
(8,L,"When you say the word.",.6,None,"a memory, the same recording as this morning"),
(8,Y,"Blueberry.",5.0,"You walk back to the microphone. The loudspeaker crackles in the empty hallway. You close your eyes. The nine boxes with stars from this morning turn into the word.","your voice breaks"),
(8,L,"Daddy?",12.5,"Silence. Three seconds. Five seconds. Knock, knock, on hollow wood. Slowly the camera turns to the bench, where you sat and cried. A red sleeve. For the first time, you can read the old letters on it: LOST AND FOUND.","a small voice, from inside"),
(8,L,"You forgot the word.",3.0,"You run in and fall to your knees, just like this morning. The lid lifts, no wider than a hand.","not afraid, a little strict"),
(8,N,"You gave her that word to keep her safe.",2.5,"Cut to black."),
(8,N,"It almost killed her.",1.2),
]
SHORT=dict(speaker='',say="You picked her up. You just got here.",tag='',other=["That’s you, taking your daughter. You were stuck in traffic.","You picked up your daughter ten minutes ago. You just got here."])
NUM=[('4:30','four thirty'),('5:15','five fifteen'),('5:35','five thirty-five'),('5:50','five fifty'),('5:57','five fifty-seven'),('19 years','nineteen years')]
FX={13:'pa',24:'behind',26:'behind',28:'behind',30:'behind',109:'door',117:'pa',126:'memory',127:'memkid',128:'pa',129:'box',130:'box'}   # how a voice sounds: loudspeaker, behind the bedroom door, behind the car window, a memory, inside the bench
NUDGE=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nudge.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nudge.json')) else {}   # less than one picture of extra rest, so that lines that did not change keep their finished pictures
lines=[]
for n,x in enumerate(A,1):
    p,s,t,g=x[:4];v=t;g=round(g+NUDGE.get(str(n),0),6)
    for a,b in NUM: v=v.replace(a,b)
    l=dict(id=n,part=p,speaker=s,say=t,gap=g,shot=f's{n}')
    if len(x)>4 and x[4]: l['see']=x[4]
    if len(x)>5: l['tag']=x[5]
    if n in FX: l['fx']=FX[n]
    if t=='Blueberry.': l['spell']=1   # the nine boxes of the morning turn into its letters
    if v!=t: l['voice']=v[0].upper()+v[1:]
    lines.append(l)
d=os.path.dirname(os.path.abspath(__file__))
json.dump(dict(title="The school (working name)",twist="The man in the video is you, yesterday. Ms. Hale scared Lily away and lied. Lily hides in the bench you cried on and does not answer, because you taught her to wait for the word",clues=["4:30, right on time: you are never on time","The puddle on a dry day","Ms. Hale calls a child who has left","The red sleeve under the lid","You search, they move","Dust on Ms. Hale's knees","Voices can trick you","Nine boxes with stars in the subtitle, blueberries on her door sign and her lunch box","The screen shows the time, never the day","LOST AND FOUND, covered until the end","Her other hand is empty"],lines=lines,hook_short=SHORT),open(d+'/script.json','w'),ensure_ascii=False,indent=1)
w=[len(l['say'].split()) for l in lines];tot=sum(len(l.get('voice',l['say']).split()) for l in lines)
print(len(lines),'lines',tot,'spoken words, longest',max(w),[(l['id'],x) for l,x in zip(lines,w) if x>16]);print('says/asks:',[l['id'] for l in lines if not l['speaker'] and re.search(r'\b(says|asks|tells|whispers|answers)\b',l['say'])])
print('narrator',sum(len(l['say'].split()) for l in lines if not l['speaker']),'words, others',sum(len(l['say'].split()) for l in lines if l['speaker']),'| silent pictures over 2 s:',sum(1 for l in lines if l['gap']>=2),round(sum(l['gap'] for l in lines if l['gap']>=2)),'s')
t=0
for p in HEAD:
    q=[l for l in lines if l['part']==p];n=sum(len(l.get('voice',l['say']).split()) for l in q)/2.75+sum(l['gap'] for l in q);print(p,HEAD[p],f'{int(t//60)}:{int(t%60):02}',round(n),'s');t+=n
print('about',f'{int(t//60)}:{int(t%60):02}')
if len(sys.argv)>1:
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for p in HEAD:
        open(f'{o}/{p}.txt','w').write(HEAD[p]+'\n'+'\n'.join((f"[picture: {l['see']}]\n" if l.get('see') else '')+f"{l['speaker'] or 'NARRATOR'}{' ('+l['tag']+')' if l.get('tag') else ''}: {l['say']}" for l in lines if l['part']==p)+'\n')
