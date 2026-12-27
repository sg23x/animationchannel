#!/usr/bin/env python3
"""Writes script.json. One tuple a line: part, speaker, words, rest before it, picture before or with it, direction. Video 6, The wedding.
python3 write_script.py [OUTDIR]   OUTDIR: one small text file for each part (only the spoken lines), for a blind listener"""
import json,os,re,sys
N,Y,D,M,O='','YOU','DANIEL','MAYA','OWEN'
A=[
# 1 EXCEPT YOURS
(1,N,"Every phone at your wedding buzzes at once.",0,"47 heads go down, row after row. The buzz starts before the voice."),
(1,N,"Except yours.",.3,"Your phone on the small table. Dark."),
(1,N,"All 47 guests read the same message.",.5),
(1,N,"Then nobody looks at you.",.6,"Heads come up. Every one of them turns away."),
(1,Y,"What does it say?",1.0),
(1,N,"It’s 4:50. The wedding should have started twenty minutes ago.",2.2,"Only wind. A ribbon on a chair. "+"The clock on the small tower."),
(1,N,"Your groom is gone. And so is your sister.",.5,"The empty place beside you. An empty chair in the front row."),
(1,N,"In the front row, an old woman turns her phone face down.",.8,"A tear falls on the back of the phone."),
# 2 TEN MINUTES AGO
(2,N,"Ten minutes ago, this deck above the sea was full of laughter.",1.2,"Music, warm light. Everybody laughs."),
(2,N,"Your sister Maya pulls your groom along on the long white cloth, like a sled.",.4,"Maya in green, the cloth over her shoulder. Daniel sits on it in his good suit like on a sled."),
(2,N,"Then a wasp lands on your flowers.",.8,"Daniel sees it first."),
(2,D,"Don’t move.",.5,None,"calm, low"),
(2,N,"But you’re already gone.",.3,"The dress in both hands, the shoes fly over the grass. Everybody laughs."),
(2,D,"Six years, and she still runs from a wasp.",1.8,None,"warm, laughing"),
(2,D,"But when she’s angry? She won’t leave until she’s won.",.6,"You are back beside him, arms crossed.","warm"),
(2,N,"He squeezes your hand three times. Your sign. I’m right here.",.8,"Three squeezes, close."),
(2,N,"And your ring slips out of his fingers, down to the beach.",.8,"It bounces once on the railing and falls out of sight. Far below, the sea."),
(2,M,"I’ll get it! Don’t start without me!",.6,"She runs down the steps to the beach.","laughing"),
(2,N,"Then his phone buzzes. It’s from Maya.",1.0),
(2,M,"Come down. Alone.",.6,"The two words on his screen. His smile goes.","flat, quiet"),
(2,D,"I’ll be right back.",.8,"He does not look at you.","quietly"),
# 3 IT RINGS ONCE
(3,N,"That was eight minutes ago.",1.2,"The altar again. Silence, the empty place."),
(3,O,"What is it? What’s wrong?",.6,"Owen beside you, with his little book. The old woman only shakes her head."),
(3,N,"Owen is your father’s oldest friend. He’s marrying the two of you. He has no phone.",.5),
(3,N,"So you call your sister.",.6,"The phone at your ear. It rings once. A click."),
(3,N,"She hangs up on you.",1.8),
(3,N,"You give Owen your phone. A wedding dress has no pockets.",.8),
(3,N,"You’ll go and find them yourself.",.4,"Your hands take the dress."),
# 4 OVER THE RAILING
(4,N,"And then, behind the altar, a hand comes over the railing.",1.0,"From the outside. Fingers, then a second hand."),
(4,N,"From the outside. There’s nothing out there but air.",.6,"A face, white as paper. Daniel."),
(4,N,"His shirt is torn. He’s barefoot. And one foot is bleeding.",1.0,"The bare foot on the boards."),
(4,Y,"Daniel? Where’s Maya?",.6),
(4,D,"She can’t come.",1.0,None,"out of breath"),
(4,N,"He takes both your wrists.",.6),
(4,D,"Stay with me. Please. Until five o’clock.",.5,None,"tense"),
(4,Y,"And what happens at five?",.7),
(4,D,"At five, you can leave me. If you want.",1.2),
# 5 YES
(5,N,"4:52. He still hasn’t let go of you.",1.2,"The clock. Maya’s empty chair."),
(5,Y,"You and my sister?",.7),
(5,D,"Yes.",3.2,"You start to turn to the steps. He looks down. Your heel lifts off the cloth. He looks at you."),
(5,Y,"When did you first kiss her?",3.6,"Your heel comes down again. You cross your arms. He breathes out, quietly.","cold"),
(5,D,"On your birthday. After dinner.",1.2,"He looks at the clock."),
(5,N,"And he squeezes your hand. Three times.",1.0,"Three squeezes, close. You pull it away."),
(5,N,"4:54. The old woman reads the message again. Her screen has huge letters.",1.0,"Six steps away. Her thumb covers most of it."),
(5,N,"You can only read three words. Don’t tell her.",.6,"DON’T TELL HER"),
(5,D,"Don’t read it. Look at me.",.6,None,"tense"),
(5,D,"At five, I’ll read it to you. Then you can hate me.",.5),
# 6 YOUR BIRTHDAY
(6,N,"4:56. You think back to that birthday.",1.6,"His mouth moves, no sound."),
(6,N,"You blow out the candles. Daniel is right beside you.",.8,"Your own eyes: a cake, candles, his arm around you, warm light."),
(6,N,"And Maya is singing.",1.0,"Happy voices, one of them thin and tinny."),
(6,N,"From a laptop. In Canada.",1.2,"The candles go out. Behind the smoke a laptop on the table: Maya on the screen, snow in her window."),
(6,N,"He’s lying. But nobody lies to look guilty.",.8),
(6,N,"Unless he did something worse.",1.0,"The torn shirt. The blood. Maya’s empty chair."),
(6,Y,"What did you do to her?",1.6),
(6,Y,"Daniel. Where is my sister?",2.5,"He says nothing. Your crossed arms fall. Your hands take the dress."),
(6,Y,"If anyone here is my friend, stand up!",1.2,"You turn to the 47.","loud"),
(6,N,"Nobody stands up.",4.0,"Four seconds. The wind. An old hand holds on to a chair. A tear falls on it."),
(6,D,"Look at me. Only three more minutes.",.8,"He takes your wrists again.","begging"),
(6,D,"No!",1.0,"You tear yourself loose.","loud"),
(6,N,"And you run for that phone.",.2,"The dress, the shoes. One step."),
# 7 THE MESSAGE
(7,M,"Don’t move!",2.6,"On the second step the floor breaks under your shoe. You are on your knees. Through the hole: rocks, the sea, and far out on the sand Maya, both arms up.","shouting, far away"),
(7,N,"Your foot is through the floor. And far below, on the beach, there’s Maya.",1.0),
(7,N,"One beam still holds you. A storm cracked it. Every step makes it worse.",.8,"Cracked wood. Splinters fall a long way."),
(7,N,"The old woman turns her phone around. It’s from Maya.",1.0,"She holds it up to you with both hands. Behind it, far below, Maya with a phone at her ear."),
(7,M,"The deck is breaking under her.",.8,"The words on the screen, line after line.","fast, out of breath, wind"),
(7,M,"If anyone stands up, she falls.",.6,"A board breaks off and falls.","fast, out of breath"),
(7,M,"If she knows, she’ll run. Don’t tell her.",1.0,None,"fast, out of breath"),
(7,M,"Keep her there until five. Help is coming.",.5,None,"fast, out of breath"),
(7,N,"Scared, you run. Angry, you stay.",3.5,"47 people. Every one of them holds on to the chair. The wasp, one second. Your heel, coming down. His breath."),
(7,N,"So he made you angry.",1.4,"His face."),
# 8 THE CLOTH
(8,N,"Far away, a siren. But the crack won’t wait until five.",1.6,"The crack runs on, board after board."),
(8,N,"Everything in you wants to run. This time, you lie down.",.9,"Your hands on the white cloth. Owen in front of you, Daniel behind you."),
(8,Y,"Flat on the cloth. Like on thin ice.",.6),
(8,Y,"All of you! Don’t stand up. Pull!",.8,None,"loud"),
(8,N,"The ones at the aisle take the cloth. The others hold on to them.",.8,"Hands on cloth. Hands on arms. One chain."),
(8,N,"47 people pull. And all three of you move.",.6,"Chair legs go by, left and right."),
(8,N,"Owen is on the grass. Safe.",1.4,"Owen’s shoes on the grass."),
(8,N,"Then the cloth tears. Daniel is on the wrong piece.",1.8,"A long, ugly sound first. "+"The gap between you grows. You take both his wrists."),
(8,Y,"Stay with me. Please.",.8,None,"firmly"),
(8,N,"They pull you. You pull him.",1.0,"Through the hole Maya, much closer than before, her arms up. Then, behind his bare feet, the altar leans, and is gone."),
# 9 FIVE O'CLOCK
(9,N,"Then there’s grass under your hands.",5.0,"Only breathing."),
(9,N,"And only now, the first guest stands up. Then all of them.",1.2),
(9,N,"The clock strikes five.",1.4,"Five strokes begin. A red rescue truck stops on the grass."),
(9,N,"Down on the beach, two black shoes stand side by side in the sand.",1.0),
(9,N,"He was down there. He was safe.",1.0),
(9,N,"But he knew you’d come looking for him. So he climbed up to you.",.8,"The steep rocks, the railing far above."),
(9,D,"It’s five. You can leave me now.",1.2,None,"tired, warm"),
(9,N,"You squeeze his hand. Three times.",1.0,"Three squeezes, close."),
(9,N,"The altar lies on the beach now. Right where Maya stood.",1.6,"No green dress anywhere."),
(9,Y,"Maya?",1.0,"47 people turn to the sea. Wind. No answer."),
(9,N,"And every phone at your wedding buzzes at once.",2.2,"The buzz first. 47 heads go down."),
(9,N,"Yours too.",.6,"In Owen’s jacket. A photo: Maya, laughing, full of sand, the ring on her thumb."),
(9,M,"Found the ring. Nobody move.",.8,"The words under the photo.","laughing"),
]
L=[]
for i,a in enumerate(A,1):
    a=list(a)+[None]*(6-len(a));q=dict(id=i,part=a[0],speaker=a[1],say=a[2],gap=a[3],shot=f's{i}')
    if a[4]: q['see']=a[4]
    if a[5]: q['tag']=a[5]
    v=q['say']
    for x,y in (('4:50','four fifty'),('4:52','four fifty-two'),('4:54','four fifty-four'),('4:56','four fifty-six'),('47','forty-seven')): v=v.replace(x,y)
    if v!=q['say']: q['voice']=v[0].upper()+v[1:]
    L.append(q)
json.dump(dict(title='The wedding (working name)',twist='The deck is breaking under you. The guests stay seated to hold you up, the groom invents an affair so that you stand still',clues=['Nobody ever gets up','You run from the wasp and stay for the fight','Barefoot, torn shirt, blood','Three squeezes with the Yes','He looks at the clock','Maya hangs up','The old hand on the chair','Maya pulls Daniel on the cloth'],lines=L,short_lines=[dict(id='n1',speaker='',say='Your groom knows what it says. He won’t tell you.')],shorts=dict(s1='Every phone … Until five',s2='Don’t read it … KEEP HER THERE',s3='You and my sister … worse'),hook_short=dict(speaker='',say='Everyone at your wedding got the same text.',tag='',other=['Stay with me. Please. Until five.','Don’t read it. Look at me.'])),open('script.json','w'),ensure_ascii=False,indent=1)
w=[len(q['say'].split()) for q in L];print(len(L),'lines',sum(w),'words, longest',max(w),'| narrator',sum(len(q['say'].split()) for q in L if not q['speaker']),'| rests',round(sum(q['gap'] for q in L)),'s | about',round((sum(w)/2.55+sum(q['gap'] for q in L))/60,1),'min')
for q in L:
    if len(q['say'].split())>16: print('LONG',q['id'],q['say'])
if len(sys.argv)>1:
    os.makedirs(sys.argv[1],exist_ok=True)
    for p in range(1,10): open(f'{sys.argv[1]}/{p}.txt','w').write('\n'.join((q['speaker']+': ' if q['speaker'] else '')+q['say'] for q in L if q['part']==p)+'\n')
