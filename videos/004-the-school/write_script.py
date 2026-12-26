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
(1,N,"Ms. Hale, her teacher, turns the screen around. The camera over the school door.",.5),
(1,N,"A man walks out. You only see his back.",.5,"The school video. The ground at the door is wet, there is a puddle. In the corner only the time, no date."),
(1,N,"Your green jacket. Your walk.",.6),
(1,N,"He’s holding your daughter’s hand.",.5,"Her other hand is empty."),
(1,N,"She’s wearing the yellow raincoat you buttoned up for her this morning.",.5),
(1,N,"At the door she jumps, like she always does.",.5),
(1,N,"The clock in the corner reads 4:30. Right on time.",.5),
(1,H,"See? Ten minutes ago.",.4),
(1,N,"Ten minutes ago, you were stuck in traffic with a dead phone.",.6),
(1,N,"Late, like almost every day.",.4),
(1,Y,"That’s not me. Call her!",.5),
(1,N,"Ms. Hale grabs the microphone.",.4),
(1,H,"Lily? Come to the front door, please.",.5,"Her voice comes out of every loudspeaker."),
(1,N,"It echoes down every hallway, all the way up to the men on the roof.",.5,"The whole school from outside. A huge striped tent already covers half of it. On the roof, the workers turn their heads."),
(1,N,"They’re pulling a tent over the school. Termites. At six, they turn on the gas.",.6),
(1,N,"Nobody comes.",1.0,"The empty hallway. A long bench."),
(1,N,"That’s her bench, right by the door. She waits for you there every day.",.6),
(1,N,"It’s just the two of you. Nobody else picks her up.",.6),
(1,N,"And now a man who looks just like you has Lily.",.6),
# 2 THE WORD
(2,N,"Two cops are on the corner, blocking the road for the gas truck.",.8),
(2,N,"You yell. They come running.",.4),
(2,N,"But one thing makes no sense. Lily would never go with a stranger.",.6),
(2,N,"This morning. Her bedroom door is shut.",1.0,"First sun in the hallway at home. You knock."),
(2,Y,"It’s me.",.8),
(2,L,"What’s the word?",.5),
(2,Y,"It’s Dad.",.5),
(2,L,"Dads don’t count. Voices can trick you.",.5),
(2,Y,"So when do you come out?",.5),
(2,L,"When you say the word.",.5),
(2,N,"You get down on your knees, and put your mouth to the keyhole.",.6),
(2,N,"You say it so quietly that nobody else in the world can hear it.",.5),
(2,N,"Two knocks. That means you got it right.",1.6,"We don’t hear the word. Then, from inside: knock, knock."),
(2,N,"The door opens, and she jumps into your arms.",.5),
(2,N,"You taught her that. No word, no Lily.",.7,"You button up her yellow raincoat."),
(2,N,"And nobody else knows it. Just the two of you.",.5),
(2,N,"So this man looks like you. He walks like you. And he knows the word.",.7),
# 3 TOM
(3,N,"One of the cops looks at the screen. Then at your jacket.",.9),
(3,Y,"I was stuck in traffic!",.5),
(3,N,"They search the school. Closets, desks, curtains.",.7),
(3,N,"An officer lifts the lid of the bench. Old coats.",.5,"A red coat lies in the pile. He lets the lid fall. Nothing hangs out."),
(3,N,"He goes upstairs. The hallway is empty.",.5,"One classroom door stands open, no wider than a hand. Quick light steps. A soft thump of wood."),
(3,H,"The lockers are empty, too. They cleared them out this morning.",1.2,"In the office. You, Ms. Hale and the principal look at the screen, with your backs to the hallway."),
(3,N,"You can’t stand still anymore. You sit down on Lily’s bench, and you cry.",.7,"Wide shot. A red sleeve now hangs out from under the lid. Nobody looks at it."),
(3,N,"Ms. Hale puts a hand on your shoulder. She’s shaking more than you are.",.9,"She has put down her box in front of the bench: class photos, a mug."),
(3,H,"This can’t happen again.",.6),
(3,N,"Again?",.7),
(3,N,"But an officer points at the screen. It only shows the time. Was this today?",.6),
(3,H,"Yes.",1.0,"The principal is watching her."),
(3,H,"And that’s all there is. They shut the cameras off for the gas.",.5),
(3,N,"Two minutes later, that picture is on every phone in town.",.7),
(3,N,"Then the light goes out at the end of the hallway.",1.0),
(3,N,"A man is standing there in the dark. Very still. His eyes are closed.",.7),
(3,N,"Tom, the janitor. He’s been here for 19 years.",.7),
(3,T,"She’s still in here. Every last day of school, one of them hides.",.6),
(3,T,"You search, they move.",.6),
(3,T,"Give me ten minutes. Alone, with the lights out.",.5),
(3,N,"On his cart hangs a green jacket. It looks just like yours.",.8),
(3,T,"That’s from the lost and found.",.6),
(3,N,"You lost one last winter. So you bought the same one again.",.6),
(3,N,"An officer checks his pockets. They’re full of candy.",.7),
(3,Y,"Don’t let him in there.",.8),
(3,N,"They put him in the police car. Just a few questions.",.6),
(3,T,"Then stop the gas!",.6),
(3,N,"They promise him one thing. Before six, they’ll check every room again.",.6),
# 4 THE GIRL IN YELLOW
(4,N,"5:15. A bus driver spotted a girl in yellow. With a man.",1.0),
(4,N,"You reach the station just as the bus pulls out.",.5),
(4,N,"You run alongside, and pound on the door until it opens.",.4),
(4,N,"It’s another girl.",.9,"A yellow sweater. She turns around."),
(4,N,"Her father pulls her behind him.",.6),
(4,N,"For a second, you’re the strange man in the green jacket.",.6),
(4,N,"5:35. Back at the school. They’ve checked every room again. Nobody.",1.0,"The tent now covers the whole school. The light in the hallway is striped, red and white."),
(4,N,"Only the front door is still open.",.5),
(4,N,"Ms. Hale comes out last. There’s dust on her knees.",.6),
(4,N,"She walks up to the officer. She opens her mouth.",.5),
(4,N,"Then the principal steps up next to her. And Ms. Hale turns to you instead.",.8),
(4,H,"Go home. Somebody has to be there when she comes back.",.6),
(4,N,"She’s right. But something bothers you. Lily’s stuffed rabbit.",.8),
(4,N,"She brought it for the last day of school. She never leaves without it.",.5),
(4,N,"But in the video, her other hand is empty.",.6),
(4,N,"So it must still be in there.",.5),
(4,N,"The police are out searching again. The workers are at the truck.",.7),
(4,N,"You go back inside. Alone. Past her bench.",.6),
(4,N,"Everybody thinks you’re on your way home.",.5),
(4,N,"Only Tom sees you, through the window of the police car.",.5),
# 5 THE LOCKER
(5,N,"5:50. The lockers are supposed to be empty.",1.0),
(5,N,"You try hers anyway. The combination is her birthday.",.5),
(5,N,"There’s the rabbit.",1.0),
(5,N,"And behind it hangs her yellow raincoat.",.9),
(5,N,"How did she walk out in it, if it’s hanging right here?",.8),
(5,N,"At the door, she jumped. Over a puddle.",.9,"The school video again. The puddle."),
(5,N,"Lily wears that coat rain or shine. But it didn’t rain today.",.6),
(5,N,"It rained yesterday.",.9),
(5,N,"4:30. Right on time. You’re never on time.",.8),
(5,N,"Except yesterday.",.9),
(5,N,"That man doesn’t just look like you. He is you.",1.0),
(5,N,"Somebody gasps. Ms. Hale is standing right behind you.",1.2),
(5,Y,"Where is she?",.7),
(5,H,"You were late again. I only wanted to drive her home.",.9),
(5,H,"I took her by the arm. She pulled away and ran.",.5),
(5,Y,"Why didn’t you just say that?",.6),
(5,H,"Last year, a boy got away from me. They gave me one last chance.",.7),
(5,H,"This school is all I have. I thought I’d find her in five minutes.",.6),
(5,Y,"What’s on today’s video?",.8),
(5,H,"Nobody walks out.",1.0),
# 6 THE NOD
(6,N,"5:57. Something crashes, right above you.",1.0),
(6,Y,"Lily?",.5),
(6,Y,"Go! Tell them she’s in here!",.5),
(6,N,"Ms. Hale runs for the door. You run up the stairs.",.4),
(6,Y,"Lily! It’s me! It’s Dad!",.5),
(6,N,"It’s only a hose. The workers pushed it in through the window.",.8,"A chair lies on the floor. The window is taped shut around the hose."),
(6,N,"Outside, they’re all back. The workers. The police. The principal.",.8),
(6,N,"Ms. Hale stops right in front of them.",.6),
(6,N,"Her first lie took one second.",.8),
(6,N,"Since then, the truth has gotten more expensive every minute.",.5),
(6,N,"An hour ago, it would have cost her her job. Now it means prison.",.6),
(6,N,"A worker points at the door. Is the building empty?",.8),
(6,N,"If she stops him now, somebody will want to know why.",.6),
(6,N,"And you’ll come out any second, with Lily in your arms. You have to.",.5),
(6,N,"She nods.",1.4),
(6,N,"The door shuts. The chain rattles.",1.0),
(6,N,"Her hand reaches forward, all by itself.",.8),
(6,N,"She stops it.",.9),
(6,N,"Tom saw it. Two people went in. Only one came out.",.9),
(6,N,"He kicks at the window. He’s been shouting for an hour.",.5),
(6,N,"Nobody’s listening anymore.",.6),
# 7 SIX O'CLOCK
(7,N,"Six o’clock. The hose next to you starts to hiss.",1.1),
(7,N,"You scream at the window. The truck is louder.",.5),
(7,N,"Your eyes burn. That’s just the warning.",.6),
(7,N,"The real gas comes next. And you can’t smell it.",.6),
(7,N,"You run down the stairs. The door won’t move.",.6),
(7,N,"And then you see the microphone.",.8),
(7,N,"When Ms. Hale called for Lily, even the men on the roof could hear it.",.7),
(7,Y,"Stop the gas! We’re in here!",.6),
(7,N,"In the yard, everybody turns around.",.9),
(7,N,"They don’t look at the school. They look at Ms. Hale.",.7),
(7,N,"The hissing stops. The real gas never started.",1.0),
(7,N,"The chain comes off.",.7,"A worker opens every door. Fresh air."),
(7,N,"An officer opens the police car. Tom gets out. Ms. Hale gets in.",.8),
(7,N,"They crowd into the hallway, around her bench, and they all call her name.",.7,"Somebody stumbles over Ms. Hale’s box and pushes it aside."),
(7,Y,"Lily, it’s over! It’s me! It’s Dad!",.6),
(7,N,"Nothing.",1.3),
(7,N,"You look at their faces. Nobody wants to say it out loud.",.7),
(7,T,"You search, they move. All of you, out.",.9),
(7,N,"This time, nobody argues.",.6),
(7,N,"He turns off the light. He stands very still. He closes his eyes.",.8),
(7,N,"He was never hiding anything. He was listening.",.8),
(7,N,"He places a wrapped candy on the floor. Every year, for the one who hides.",.8),
(7,T,"She isn’t lost. She’s waiting for something.",1.0),
# 8 THE WORD AGAIN
(8,N,"You’re alone.",2.0,"Tom steps away and goes out, too. The music stops. Only your own breath."),
(8,N,"All this time, you’ve been telling her it’s you.",1.2),
(8,L,"Voices can trick you.",1.2,"Her bedroom door, this morning. The voice is a memory, far away."),
(8,Y,"Blueberry.",4.0,"You walk back to the microphone. The loudspeaker crackles in the empty hallway. You close your eyes.","your voice breaks"),
(8,L,"Daddy?",12.5,"Silence. Three seconds. Five seconds. Knock, knock, on wood. Slowly the camera turns to the bench, where you sat and cried. A red sleeve. For the first time, you can read the old letters on it: LOST AND FOUND.","a small voice, from inside"),
(8,L,"You forgot the word.",3.0,"You run in and fall to your knees, just like this morning. The lid lifts, no wider than a hand.","not afraid, a little strict"),
(8,N,"You gave her that word to keep her safe.",2.5,"Cut to black."),
(8,N,"It almost killed her.",1.2),
]
SHORT=dict(speaker='',say="You picked her up. You just got here.",tag='',other=["That’s you, taking your daughter. You were stuck in traffic.","You picked up your daughter ten minutes ago. You just got here."])
NUM=[('4:30','four thirty'),('5:15','five fifteen'),('5:35','five thirty-five'),('5:50','five fifty'),('5:57','five fifty-seven'),('19 years','nineteen years')]
lines=[]
for n,x in enumerate(A,1):
    p,s,t,g=x[:4];v=t
    for a,b in NUM: v=v.replace(a,b)
    l=dict(id=n,part=p,speaker=s,say=t,gap=g,shot=f's{n}')
    if len(x)>4 and x[4]: l['see']=x[4]
    if len(x)>5: l['tag']=x[5]
    if v!=t: l['voice']=v[0].upper()+v[1:]
    lines.append(l)
d=os.path.dirname(os.path.abspath(__file__))
json.dump(dict(title="The school (working name)",twist="The man in the video is you, yesterday. Ms. Hale scared Lily away and lied. Lily hides in the bench you cried on and does not answer, because you taught her to wait for the word",clues=["4:30, right on time: you are never on time","The puddle on a dry day","Ms. Hale calls a child who has left","The red sleeve under the lid","You search, they move","Dust on Ms. Hale's knees","Voices can trick you","Two knocks","LOST AND FOUND, covered until the end","Her other hand is empty"],lines=lines,hook_short=SHORT),open(d+'/script.json','w'),ensure_ascii=False,indent=1)
w=[len(l['say'].split()) for l in lines];tot=sum(len(l.get('voice',l['say']).split()) for l in lines)
print(len(lines),'lines',tot,'spoken words, longest',max(w),[(l['id'],x) for l,x in zip(lines,w) if x>16]);print('says/asks:',[l['id'] for l in lines if not l['speaker'] and re.search(r'\b(says|asks|tells|whispers|answers)\b',l['say'])])
t=0
for p in HEAD:
    q=[l for l in lines if l['part']==p];n=sum(len(l.get('voice',l['say']).split()) for l in q)/2.75+sum(l['gap'] for l in q);print(p,HEAD[p],f'{int(t//60)}:{int(t%60):02}',round(n),'s');t+=n
print('about',f'{int(t//60)}:{int(t%60):02}')
if len(sys.argv)>1:
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for p in HEAD:
        open(f'{o}/{p}.txt','w').write(HEAD[p]+'\n'+'\n'.join((f"[picture: {l['see']}]\n" if l.get('see') else '')+f"{l['speaker'] or 'NARRATOR'}{' ('+l['tag']+')' if l.get('tag') else ''}: {l['say']}" for l in lines if l['part']==p)+'\n')
