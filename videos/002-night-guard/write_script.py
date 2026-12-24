"""Writes script.json, second version. One tuple a line: part, speaker, words, old picture (scene of the first film) or a card (new picture, still to be drawn), gap before, voice text if different."""
import json
N,Y,B,R,O='','YOU','BOSS','RAY','NORA'
L=[
# 1 the phone
(1,N,'Your new job has 7 rules. You just broke rule 5.',1),
(1,N,'Never answer the lobby phone. It’s 5:02 in the morning, and you answered.',2),
(1,R,'Don’t hang up. Look at the door.',3),
(1,N,'A man is standing behind the glass, with a phone at his ear.',4),
(1,N,'The name on his shirt is Ray. He’s the day guard, and he’s an hour early.',5),
(1,N,'Rule 7 is taped to your desk. Never let the day guard in.',6),
(1,N,'Then the radio on your belt clicks.',7),
(1,B,'Everything all right down there? Who was that?',7),
(1,N,'That’s your boss. You put the phone down. But you don’t hang up.',8),
(1,N,'You’ve never seen him. He hired you by phone, and he never asked your name.',9),
(1,Y,'It’s the day guard. He’s at the door.',10),
(1,B,'Ray? I fired him two weeks ago.','7b'),
(1,B,'He followed a woman from the fourth floor. Her name is Nora.',12),
(1,B,'He waited for her at night. Do not let him in.',14),
(1,N,'Behind the glass, Ray shakes his head. As if he heard every word.',15),
# 2 locked in
(2,N,'His hand closes around the door handle.',16),
(2,N,'You need to make sure it’s locked. So you walk over.',17),
(2,N,'He pulls. You push. It doesn’t move.',18),
(2,N,'But there’s no keyhole on your side. You can’t get out either.',19),
(2,Y,'Why can’t I open this door?',10),
(2,B,'All doors open at six. The police will be there at six, too.',21),
(2,N,'Six o’clock. That’s 55 minutes.',22),
(2,N,'You reach for your cell phone. Rule 2: leave your phone at home.',20),
(2,N,'Rule 6: switch the cameras off at midnight. Nobody sees this but you.',13),
(2,N,'Ray knocks on the glass. Up close, he looks like he’s been crying.',23),
(2,B,'Don’t look at him. And keep the jacket on. It’s cold down there.',25),
(2,N,'Rule 1: wear the jacket. It was hanging on your chair when you came.',26),
(2,N,'Ray breathes on the glass, until it turns white.',27),
(2,N,'Then he starts to write. Backwards, so you can read it.',28),
(2,N,'One word. Leave.',29),
(2,N,'He points at you. Then at something behind you.',30),
(2,N,'You turn around. There’s only the elevator.',31),
(2,N,'When you turn back, the word is still there. Ray is gone.',32),
# 3 the voice on the desk
(3,N,'Then you hear a small voice. It isn’t the radio.',33),
(3,R,'Are you still there? Pick up.',33),
(3,N,'The phone. He never hung up. You get down behind the desk.',34),
(3,R,'Listen to me. That building has never had a night guard.',35),
(3,Y,'My boss warned me about you. You followed Nora.',36),
(3,R,'Nora is my friend. Is she still up there?',40),
(3,N,'You know her door. Rule 4: every hour, try the last door on floor 4.',38),
(3,N,'It’s always locked. But there’s always light under it.',39),
(3,Y,'Yes. She’s working late.',42),
(3,R,'No. She calls me every night when she gets home. Tonight she didn’t.',41),
(3,Y,'Then call the police.',47),
(3,R,'I did. They told me to wait until morning.',40),
(3,B,'You’re very quiet down there. Is he talking to you?',43),
(3,Y,'No.',44),
(3,N,'It’s your first lie to your boss.',44),
(3,B,'Good. Then sign the log.','7b'),
(3,N,'Rule 3: sign the log every hour. Your name is on the page seven times.',45),
(3,N,'You look for the guard before you. There isn’t one.',46),
(3,R,'They changed the lock on the front door. But I have a key to the basement.',49),
(3,N,'And then the line goes dead.',50),
# 4 the basement
(4,N,'For a minute, there’s nothing. Then footsteps. Right under your feet.',51),
(4,B,'He’s in the basement. Go down and lock that door.',52),
(4,N,'You could hide. You could sit under the desk and wait for six.',53),
(4,B,'If he gets to Nora, that’s on you.','7b'),
(4,N,'So you go. The light on the stairs only works halfway down.',54),
(4,N,'Your shoes are loud on the concrete. He hears you. He starts to run.',56),
(4,N,'You’re both running to the same door.',57),
(4,N,'It’s open, about as wide as your hand.',58),
(4,N,'You throw your shoulder against it.',59),
(4,B,'Now. Lock it.',60),
(4,N,'On the other side, the footsteps stop. Then two soft knocks.',61),
(4,R,'Just tell me one thing.',62),
(4,R,'Whose jacket are you wearing?',62),
(4,N,'You look down. It’s too big for you. It always was.',63),
(4,B,'He’ll say anything. Think of Nora.',60),
(4,N,'You think of her door, and that thin line of light.',65),
(4,N,'And you turn the lock.',66),
(4,N,'You wait for him to shout. He doesn’t.',67),
# 5 the card
(5,N,'5:44. The building is quiet again.',68),
(5,B,'Good work. Sit down. Keep the jacket on.',69),
(5,N,'You sit. Sixteen more minutes, and it’s over.',70),
(5,N,'The jacket again. Why does he care about a jacket?',71),
(5,N,'You feel along the inside. There’s something flat in the pocket.',72),
(5,N,'It’s a key card, with a woman’s face on it. Nora. Floor 4.',73),
(5,N,'You take the elevator up.',74),
(5,B,'I can hear the elevator. Where are you going?',74),
(5,Y,'Rule 4. Her door.',74),
(5,N,'Seven times tonight, you tried this handle. This time, you knock.',75),
(5,N,'Nothing. You hold her card to the lock, and it turns green.',76),
(5,N,'A desk lamp. A cup of coffee. And behind the desk, a woman’s shoe.',77),
(5,N,'Her foot is still in it.',78),
(5,N,'And now you understand the rules.',79),
(5,N,'Sign the log. That’s your name, seven times.',83),
(5,N,'Try her door. Those are your fingerprints.',84),
(5,N,'Wear the jacket. That’s her card in your pocket.',85),
(5,N,'No phone, and no cameras. Nobody can prove that it wasn’t you.',86),
(5,N,'And the only man who could help you is locked in the basement. By you.',87),
(5,N,'You weren’t hired to guard this building.',88),
(5,N,'You were hired to be found in it.',89),
# 6 the plan
(6,N,'Then the shoe moves.',90),
(6,N,'She’s breathing. Her hand closes around your sleeve.',91),
(6,B,'What’s taking so long down there?',82),
(6,N,'Nora’s eyes open. She isn’t looking at you. She’s looking at the radio.',('Nora on the floor, eyes open, staring at the red light on your belt',91)),
(6,O,'That’s him.',('Nora on the floor, eyes open, staring at the red light on your belt',91)),
(6,N,'Your boss did this to her.',82),
(6,N,'Down there. He always says down there. He’s been above you all night.',89),
(6,N,'5:50. You run down to the basement, and you turn the lock back.',93),
(6,N,'Ray could have left the way he came. He stayed.',94),
(6,Y,'Nora is alive. Fourth floor. Go.',94),
(6,R,'There’s no signal down here. I’ll call the police from her office.',95),
(6,N,'The street is right there. You could be gone in a minute.',97),
(6,N,'But your name is in that book. And he would just go home.',97),
(6,N,'So you go back to the desk. And you wait for the phone.',70),
(6,N,'It rings. Rule 5, one more time. You answer.',1),
(6,R,'I have the police on my other phone. They can hear you. They need eight minutes.',('Nora’s office: Ray holds her desk phone and his cell phone together',77)),
(6,N,'You don’t hang up. You hide the phone behind the log book.',8),
(6,N,'Now Ray and the police can hear every word in this room.',109),
(6,N,'You only need your boss to say it. So you press the button.',100),
(6,Y,'I found Nora’s card. It was in my jacket.',100),
(6,N,'For a moment, there’s only static.','7b'),
(6,B,'Stay right there. I’m coming down.','7b'),
# 7 the man
(7,N,'5:57. The light above the elevator goes on.',31),
(7,N,'The doors open. A man in a long dark coat steps out.',('The elevator doors open: a man in a long dark coat, no face yet, only the outline',31)),
(7,N,'He’s holding a radio. He lifts it to his mouth.',('Close: the radio in his hand, his mouth just above it',31)),
(7,B,'Everything all right down there?',('He speaks into his radio, and looks straight at you',31)),
(7,N,'And the same words come out of your belt.',7),
(7,B,'Did you try her door, like I told you?',('Now we see his face for the first time, across the desk',105)),
(7,Y,'Seven times.',('You from behind, he stands on the other side of the desk',105)),
(7,Y,'She’s dead. What did you do to her?',('You from behind, he stands on the other side of the desk',105)),
(7,B,'She worked for me. This morning, she was going to testify against me.',('His face, close. Calm, almost friendly',105)),
(7,B,'So I stopped her.',('His face, close. Calm, almost friendly',105)),
(7,B,'But your hands are on her door. And your name is in the book.',('His finger taps on the log book. The phone is hidden right behind it',105)),
(7,B,'At six, the police find you both. Who do you think they’ll believe?',('He leans over the desk',105)),
(7,N,'Then he sees the red phone. The hook is empty.',('The red phone: empty hook, and the cord runs behind the log book',99)),
(7,B,'What did you do?',('His smile is gone',105)),
(7,Y,'I broke rule 5.',('You from behind, he stands on the other side of the desk',105)),
(7,R,'We heard all of it. And so did the police.',109),
(7,N,'He runs to the door. But it’s locked.',('The man in the coat pulls at the glass door with both hands',18)),
(7,N,'All doors open at six. He made sure of that.',('The clock above the desk: one minute to six',22)),
(7,N,'Blue light fills the lobby.',('The man at the door, seen from behind, black against blue police light',111)),
(7,N,'And at six o’clock, every lock in the building opens at once.',111),
(7,N,'They bring Nora down. Ray is holding her hand the whole way.',112),
(7,N,'Nine o’clock, she’ll be in court.',112),
(7,N,'Somebody takes the rules off your desk, and turns the page over.',('A hand takes the sheet with the rules off the desk and turns it over',6)),
(7,N,'There’s one more rule on the back. In your boss’s handwriting.',('The back of the sheet: one line, written by hand',6)),
(7,N,'Rule 8. Pick someone nobody will miss.',('RULE 8: PICK SOMEONE NOBODY WILL MISS',6)),
]
# silence before a line; everything else: 0.45, or 0.6 when the speaker changes
GAP={}
def g(start,v):
    k=[i for i,l in enumerate(L) if l[2].startswith(start)];assert k,start
    for i in k[-1:]: GAP[i]=v
for a,v in [('One word. Leave',.9),('When you turn back',.8),('Then you hear a small',.9),('And then the line',.6),('For a minute',1.2),('Just tell me one',.9),('Whose jacket',.9),('You look down',1.0),('And you turn the lock',.9),('You wait for him',1.0),('5:44',1.4),('Her foot is',1.0),('And now you under',1.1),('You weren’t hired',1.3),('You were hired',.8),('Then the shoe',1.8),('What’s taking so',1.0),('That’s him',1.0),('Down there. He always',.8),('Ray could have',.7),('So I stopped',.9),('She’s dead',.8),('Your boss did',1.2),('It rings. Rule',1.0),('Stay right there',1.3),('5:57',1.4),('And the same words',.6),('Then he sees the red',1.0),('I broke rule 5',.9),('We heard all',1.2),('Blue light',.9),('And at six',.8),('Somebody takes',1.4),('Rule 8',1.4)]: g(a,v)
SAY={'5:02':'five oh two','5:44':'Five forty-four','5:50':'Five fifty','5:57':'Five fifty-seven',' 7 ':' seven ','rule 5':'rule five','Rule 5':'Rule five','Rule 7':'Rule seven','Rule 2':'Rule two','Rule 6':'Rule six','Rule 1':'Rule one','Rule 4':'Rule four','Rule 3':'Rule three','Rule 8':'Rule eight','floor 4':'floor four','Floor 4':'Floor four','55':'fifty-five'}
out=[]
for i,(p,s,t,pic) in enumerate(L):
    v=t
    for a,b in SAY.items(): v=v.replace(a,b)
    d=dict(id=i+1,part=p,speaker=s,say=t,gap=GAP.get(i,.6 if i and L[i-1][1]!=s else .45))
    if v!=t: d['voice']=v
    if s==B: d['fx']='radio' if p<7 else 'radio+' if t.startswith('Everything all') else ''
    elif s==R: d['fx']='door' if p==4 else '' if t.startswith('There’s no signal') else 'phone'
    if isinstance(pic,tuple): d['new']=pic[0];d['base']=pic[1]
    else: d['old']=pic
    out.append(d)
W=sum(len(l['say'].split()) for l in out)
json.dump({'title':'Your new job has 7 rules. You just broke rule 5','twist':'You were not hired to guard the building but to be found in it. The boss on the radio did it, and he walks into your open phone line','clues':['Ray writes LEAVE, not OPEN','The boss says "down there": he is above you','Ray points at the elevator: that is where the boss will come from','The boss tells you three times to keep the jacket on','There is no guard before you in the log','He never asked your name, but you sign it every hour'],'lines':out,'shorts':[]},open('script.json','w'),ensure_ascii=False,indent=1)
import re
print(len(out),'lines',W,'words | speakers',{k or 'narrator':sum(l['speaker']==k for l in out) for k in(N,Y,B,R,O)},'| new pictures',len({l['new'] for l in out if 'new' in l}),'on',sum('new' in l for l in out),'lines')
print('speaking verbs:',[l['id'] for l in out if not l['speaker'] and re.search(r'\b(says?|asks?|tells?|answers|whispers?)\b',l['say'])],'| too long:',[ (l['id'],len(l['say'].split())) for l in out if len(l['say'].split())>16])
