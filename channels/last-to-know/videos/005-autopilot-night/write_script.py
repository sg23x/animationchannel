#!/usr/bin/env python3
"""Writes script.json. One tuple a line: part, speaker, words, rest before it, picture before or with it, direction. Video 5, The count.
python3 write_script.py [OUTDIR]   OUTDIR: one small text file for each part (only the spoken lines), for a blind listener"""
import json,os,re,sys
N,Y,G,R,K='','YOU','GUS','RUTH','GIRL'
HEAD={1:'THE CAGE',2:'FRIDAY',3:'NOBODY WILL COME',4:'RUTH',5:'THE MEAT',6:'THE KEY',7:'THE COUNT',8:'THE FOURTH',9:'A WEEK LATER'}
A=[
# 1 THE CAGE
(1,N,"Your grandfather just locked you in the lion cage.",0,"The barred door slams, Gus’s hand on it. Click. Straw, bars, low evening sun."),
(1,N,"He’s in here with you. So is a lion.",.4,"Five steps behind you: a big old lion, asleep."),
(1,Y,"Grandpa, what are you doing?",.5),
(1,G,"The young lions are out.",.5,None,"low"),
(1,G,"One click, it’s shut. Two clicks, it’s locked.",.8,"Now he turns the key in the door. The second click.","to himself, out of breath"),
(1,N,"Gus has been the lion keeper here for nineteen years.",.6),
(1,N,"You only came to bring him his dinner.",.4),
(1,Y,"And why are we in here?",.5),
(1,G,"It was the nearest door.",.4),
(1,N,"Outside, the path is empty.",.9,"Bars, a closed zoo, an ice cream cart, a hedge. Nothing moves."),
(1,N,"But there’s a steel hatch in the back wall.",.7,"A steel hatch behind the straw. In front of it, on the floor, a pile of meat."),
(1,N,"Every evening at seven, it goes up by itself. Four young lions come in to eat.",.4),
(1,N,"In here. Their meat is already on the floor.",.5),
(1,N,"It’s 6:35.",.7,"Not one bird sings. The shadow of the bars on the floor. It points at the hatch, not there yet."),
# 2 FRIDAY
(2,N,"Half an hour ago, you were both standing outside this door, and Gus was laughing.",1.4,"Birds, loud, everywhere."),
(2,K,"Is he dead?",1.6,"A little girl in a yellow cap. She looks at the painted sign: SULTAN, a roaring lion. Then at the real one, flat on the straw."),
(2,G,"Sultan? No, no. He’s only old.",.4,None,"warm"),
(2,N,"Behind the wall, the young ones growl and scratch. They’re hungry.",.8),
(2,N,"So Gus pulls his key along the bars, like every evening.",.5),
(2,G,"Now they’re waiting for his answer.",2.6,"He pulls his key along the bars. Rrrring. Behind the wall it is quiet at once.","warm, proud"),
(2,G,"When Sultan roars, they all lie down. Every time.",.5),
(2,N,"Sultan lifts his head. He looks at Gus. And he puts it down again.",1.0),
(2,N,"He hasn’t roared since winter.",.6),
(2,G,"So. How was school?",1.6,"Gus looks at the wall. His thumb taps his fingers, one after the other. Then he breaks his bread and gives you the bigger half.","warm"),
(2,N,"You finished school six years ago.",.6),
(2,N,"Then he goes to bring the young ones fresh straw.",.7,"The girl is gone, the gate is shut. He walks to the lion house, a brick house right next to the cage."),
(2,N,"Ten minutes later, he comes running.",4.2,"You wait at the bars. From the lion house, only a sound: a heavy door falls shut. One click. Two seconds of nothing. Then Gus runs towards you. His hand on your arm."),
# 3 NOBODY WILL COME
(3,Y,"How did they get out?",1.0,"In the cage."),
(3,Y,"Grandpa?",2.4,"He looks at the key in his hand. He closes his hand around it."),
(3,Y,"And what happens at seven?",.7),
(3,G,"Nothing. Nobody will come through there. All four are outside.",.5,None,"tense"),
(3,N,"You push against the hatch. Solid steel.",.7),
(3,N,"Your phone is in your jacket. And your jacket is out there, on the bench.",.7,"Ten steps away, on the bench on the path, the phone lights up in the pocket."),
(3,G,"Leave it.",.5,None,"firmly"),
(3,G,"Don’t move.",3.0,"You take one step back. Straw cracks. Right behind you, a yellow eye opens. Sultan looks at you.","quietly"),
(3,G,"He knows you. I think.",2.4,"Nobody breathes. The eye closes again.","quietly"),
(3,G,"I called Ruth on the radio. She’s on her way.",.6),
# 4 RUTH
(4,N,"And here she comes. Right down the middle of the path.",.9),
(4,N,"Ruth is the new animal doctor. She’s been here for three weeks.",.5,"She walks, not fast, a small gray case in her hand."),
(4,G,"Ruth! Get off the path!",.4,None,"shouting"),
(4,R,"Gus. There’s nothing out here.",.7,None,"calm, strict"),
(4,R,"I just came from the lion house. The door’s shut. They’re all asleep in the straw.",.5,"She wipes the dust off the small window of the lion house with her sleeve and looks in."),
(4,G,"I know what I saw! By the ice cream cart!",.5),
(4,R,"Last week, he saw your father on that bench.",.8,"She says it to you.","quietly, not mean"),
(4,N,"Your father died two years ago.",.8),
(4,N,"If Gus is right, you die out there.",1.0,None,"slowly"),
(4,N,"If Ruth is right, you die in here.",.6,None,"slowly"),
(4,N,"At seven, you’ll know.",.7),
(4,Y,"Then stop the hatch!",.6),
(4,R,"The clock for it is inside. With the lions.",.4),
(4,Y,"Then call somebody!",.4),
(4,R,"I have. They need half an hour. You have thirteen minutes.",.4),
(4,R,"Come out. Now.",.5,None,"firmly"),
(4,G,"Ask her what’s in the case.",.8,None,"cold"),
(4,R,"Sultan doesn’t eat. He doesn’t get up anymore.",2.0,"She opens it. A dart, a short pipe to blow it, and one needle."),
(4,R,"Tonight is his last night. The dart makes him sleep. Then the needle.",.6),
(4,G,"He’s only old.",.8,None,"quietly"),
(4,R,"I told Gus this afternoon. And now, suddenly, the lions are out.",.7),
(4,R,"Look at his hand.",1.3,"Gus looks at Sultan. His thumb taps his fingers, again and again.","quietly"),
# 5 THE MEAT
(5,N,"It’s 6:48. And you want to know.",1.0),
(5,N,"You throw a piece of their meat out on the path, as far as you can.",.5),
(5,N,"A hungry lion would come.",.8),
(5,R,"You see?",3.6,"The meat lies on the gravel, alone. Nothing comes. (3 seconds)"),
(5,G,"A lion that’s out doesn’t run around. It lies down and waits.",.6),
(5,G,"Listen. No birds.",.8,None,"tense"),
(5,N,"To prove him wrong, Ruth walks along the whole hedge. Past the cart, to the end.",2.0,"Silence. Not one bird."),
(5,N,"Nothing happens to her.",.8),
(5,Y,"What was that?",1.5,"Behind you, something hits the hatch. Hard. From the other side."),
(5,G,"The motor. It’s old.",.7),
(5,R,"Gus. Please. Let him come out.",1.3,"Ruth looks at the hatch. For the first time she looks afraid."),
(5,G,"Stay with me, Daniel.",1.0,"He holds on to your sleeve."),
(5,N,"You’re not Daniel. Daniel was your father.",1.0),
(5,G,"Did I just call you Daniel?",2.4),
(5,G,"Then maybe I’m wrong about the lions, too.",3.0,"You nod. He looks at his hand. It stops tapping.","slowly"),
# 6 THE KEY
(6,N,"6:56. You put your arm around him, like every Friday.",1.2),
(6,N,"And you take the key from his belt.",.6),
(6,N,"He feels it. He lets you.",1.0),
(6,N,"You open the door. One step. Two steps.",1.4,"The door swings in, a long creak. Gravel under your shoes."),
(6,N,"And nothing happens.",2.4,"Warm air. The empty path. Your own breath."),
(6,R,"Now you, Gus. Quick.",.7),
(6,N,"He takes your hand. One boot is already outside.",.8),
(6,N,"Then, behind him, Sultan breathes out. Long, and tired.",.9),
(6,G,"Not before I’ve counted them.",3.4,"He looks back at the old lion. He lets go of your hand. He throws the door shut from the inside. One click. He leans his back against it.","firmly"),
(6,R,"Gus! Four lions will come in there!",.4),
(6,G,"I hope so.",.6,None,"calm"),
(6,N,"You push. He’s seventy-one, and you can’t move him.",.7),
(6,N,"6:59. You turn around to Ruth for help.",.8),
(6,N,"And behind her, on the path, the meat is gone.",.8,None,"slowly"),
# 7 THE COUNT
(7,G,"Lock it! Or they’ll all get out!",3.4,"A motor hums. The hatch rattles up, so loud that you can hear it all over the zoo.","shouting"),
(7,N,"You turn the key.",.4,"Click."),
(7,N,"You just locked your grandfather in the lion cage.",1.2),
(7,N,"He walks back and stands next to Sultan.",1.4,"The hatch is open. Behind it, it is dark. Nothing. Then a shadow falls over the meat."),
(7,N,"The first one goes straight for the meat.",3.2),
(7,N,"Another one, right behind her.",1.0),
(7,N,"And a young male.",1.0),
(7,N,"So they were inside.",1.0),
(7,N,"But Gus isn’t looking at the lions. He’s looking at you.",4.6,"The hatch stands open. Behind it, only straw. Nobody. Then it falls shut. Bang. His thumb hangs over his last finger. There is nothing left to count."),
(7,G,"Three.",1.8,"Three fingers. No music from here on.","calm, slowly"),
(7,R,"I didn’t count them.",3.4,"Three seconds of nothing."),
(7,G,"I only saw one.",1.0),
(7,N,"The fourth is out here. With you.",1.2,None,"slowly"),
# 8 THE FOURTH
(8,N,"She’s standing next to the ice cream cart.",2.0,"Behind you, gravel. You turn around, very slowly."),
(8,N,"That noise was her dinner bell. She wants to go home.",.9),
(8,N,"And you’re standing in front of the door.",.5),
(8,R,"Don’t run. The dart takes minutes to work.",.9,None,"tense"),
(8,R,"If I hit her now, she’ll attack.",.4,None,"tense"),
(8,G,"No! Open it, and all four are out there!",1.3,"Your key goes to the lock.","shouting"),
(8,N,"Inside, the meat is finished. The young male is still hungry. And he looks at Gus.",1.8,"She is bigger now. She has come closer."),
(8,N,"All you have is the key. So you pull it along the bars.",1.0),
(8,N,"The young ones listen. But Sultan doesn’t move.",2.6,"Rrrring. Three heads go up."),
(8,N,"She’s so close now that you can hear her breathe.",1.0),
(8,N,"The young male takes a step. Behind Gus, there’s only the wall.",2.6,"Again. Rrrring. Longer."),
(8,G,"Come on, old man.",1.6,"Gus puts his hand on the old mane.","warm, low"),
(8,N,"And behind you, in the gravel, she lies down, too.",13.0,"Two seconds of nothing. A big paw presses into the straw. Gus’s eyes go up. On the wall, a shadow with a mane gets up. Sultan roars. The key trembles in your hand. The three lie down, one after the other. (12 seconds, no voice)","quietly"),
(8,R,"That one was for him.",2.6,"A soft sound. The case is open, the dart is gone."),
(8,R,"But he got up.",1.6,"Ruth looks at Sultan. He is still standing. She shuts the case, the needle still in it."),
(8,G,"One click.",6.0,"Her head sinks. It has got darker, the lamp is on. Now Gus stands outside, next to you. You pull the door shut. One click, alone. He listens to it.","slowly"),
(8,G,"That’s all I heard at the lion house tonight.",.8),
(8,G,"I was thinking of him. And I didn’t lock it.",.7,None,"ashamed"),
(8,G,"You do it.",3.6,"He holds out his hand for the key. He looks at that hand. Then he closes your fingers around the key.","quietly"),
# 9 A WEEK LATER
(9,N,"A week later. Friday.",4.4,"You turn the key. The second click. Black. Then sunshine. The lion key hangs on your belt."),
(9,G,"So. How was school?",.8,None,"warm"),
(9,Y,"Good. It was good.",.8,None,"warm"),
(9,K,"Does he ever do anything?",4.6,"Gus’s thumb taps his fingers. One, two, three, four. Behind the bars four young lions lie in the sun. In front of them Sultan, flat, eyes shut, exactly as last Friday. The girl in the yellow cap, her nose at the bars. She speaks. One second of nothing. Sultan opens one yellow eye. Cut."),
]
SHORT=dict(speaker='',say="Grandpa locked you in with a lion.",tag='',other=["The lions are out. Or behind you.","At seven, this cage fills with lions."])
NUM=[('6:35','six thirty-five'),('6:48','six forty-eight'),('6:56','six fifty-six'),('6:59','six fifty-nine')]
FX={}
P0=os.path.dirname(os.path.abspath(__file__));NUDGE=json.load(open(P0+'/nudge.json')) if os.path.exists(P0+'/nudge.json') else {}
lines=[]
for n,x in enumerate(A,1):
    p,s,t,g=x[:4];v=t;g=round(g+NUDGE.get(str(n),0),6)
    for a,b in NUM: v=v.replace(a,b)
    l=dict(id=n,part=p,speaker=s,say=t,gap=g,shot=f's{n}')
    if len(x)>4 and x[4]: l['see']=x[4]
    if len(x)>5: l['tag']=x[5]
    if n in FX: l['fx']=FX[n]
    if v!=t: l['voice']=v[0].upper()+v[1:]
    lines.append(l)
lines[-1]['tail']=5.0   # one eye opens, then the closing frame
json.dump(dict(title="The count (working name)",twist="Both were right. Gus saw one lion outside and thought all four were out, Ruth saw lions in the straw and did not count. Three come in, the fourth is outside with you, and you have just locked your grandfather in",clues=["One click is shut, two clicks are locked: at the lion house we hear only one","Gus's thumb counts to four","He does not say how they got out","The door is shut, Ruth never says locked","They are lying in the straw: she never says how many","I saw it","No birds","Something hits the hatch","The meat on the path is gone"],lines=lines,hook_short=SHORT),open(P0+'/script.json','w'),ensure_ascii=False,indent=1)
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
