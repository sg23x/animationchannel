"""Texts for the final recording, one take a person (narrator in three blocks). Writes voice_takes.json: {take: {voice, who, ids, text}}. A direction is read by the model, not spoken. No whispers at all. Directions hang on the first words of a line, so that numbers may move."""
import json,os,sys
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
S=json.load(open(R+'/script.json'))['lines'];C=json.load(open(R+'/cast.json'))
D={'NARRATOR':{'Your grandfather just':'firmly','Gus has been':'calm','Outside, the path':'suspicious','Every evening at seven':'slowly','It’s 6:35':'tense','Half an hour ago':'warm, calm','Behind the wall, the':'low','Sultan lifts':'slowly','He hasn’t roared':'sad','You finished school':'gently','Ten minutes later':'urgent',
'You push against':'tense','And here she comes':'suspicious','Your father died':'sad','If Gus is right':'cold, slowly','If Ruth is right':'cold, slowly','At seven, you’ll':'cold','It’s 6:48':'tense','A hungry lion':'slowly','To prove him wrong':'calm','You’re not Daniel':'gently, sad',
'6:56. You put':'gently','He feels it':'slowly','You open the door':'tense','And nothing happens':'relieved','Then, behind him':'slowly','You push. He':'tense','And behind her':'slowly, cold','You turn the key':'tense','You just locked':'shocked, slowly','The first one':'tense','Another one':'tense','So they were':'slowly','But Gus isn’t':'suspicious','The fourth is':'slowly, cold',
'She’s standing':'slowly, very calm','That noise was':'tense','Inside, the meat':'tense','All you have':'urgent','The young ones':'tense','She’s so close':'slowly, afraid','The young male takes':'tense','And behind you, in':'slowly, amazed','A week later':'warm, calm'},
'YOU':{'Grandpa, what are':'confused','And why are':'confused','How did they':'tense','Grandpa?':'worried','And what happens':'tense','Then stop':'urgent','Then call':'urgent','What was that':'startled','Good. It was':'warm, gently'},
'GUS':{'The young lions are':'out of breath, afraid','One click':'to himself, tense','It was the':'grim','Sultan? No':'warm, chuckling','Now they’re':'proud, warm','So. How was school':'warm, cheerful','Nothing. Nobody':'tense','Leave it':'firmly','Don’t move':'tense, low','He knows you':'low, unsure','I called Ruth':'calm','Ruth! Get off':'shouting','I know what':'angry','Ask her':'cold','He’s only old':'sad','A lion that’s':'serious','Listen. No':'tense','The motor':'nervous','Stay with me':'pleading, gently','Did I just':'confused, sad','Then maybe':'slowly, sad','Not before':'firmly','I hope so':'calm','Lock it':'shouting','Three.':'calm, slowly','I only saw':'ashamed, slowly','No! Open it':'shouting','Come on, old':'warm, pleading','One click.':'slowly','I was thinking':'ashamed','You do it':'gently'},
'RUTH':{'Gus. There’s':'calm, strict','I just came':'calm','Last week':'low, not unkind','The clock for':'serious','I have. They':'serious, quick','Come out':'firmly','Sultan doesn’t':'serious','Tonight is':'calm, sad','I told Gus':'serious','Look at his':'low, sad','You see':'calm','Gus. Please':'worried, pleading','Now you':'urgent','Gus! Four':'shouting, afraid','I didn’t count':'shocked, slowly','Don’t run':'tense, slowly','If I hit':'tense','That one was':'calm','But he got':'surprised, soft'},
'GIRL':{'Is he dead':'curious little girl','Does he ever':'curious, a little bored'}}
def tag(l):
    b=max((k for k in D[l['speaker'] or 'NARRATOR'] if l['say'].startswith(k)),key=len,default=None);return f"[{D[l['speaker'] or 'NARRATOR'][b]}] " if b else ''
T={}
def take(n,who,f):
    L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and f(l)]
    T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join(tag(l)+text(l) for l in L))
for n,a,b in(('n1',1,3),('n2',4,6),('n3',7,9)): take(n,'NARRATOR',lambda l:a<=l['part']<=b)
for w in('YOU','GUS','RUTH','GIRL'): take(w.lower(),w,lambda l:True)
H=json.load(open(R+'/script.json'))['hook_short'];T['hook']=dict(voice=C['NARRATOR']['eleven'],who='NARRATOR',ids=['h1'],text='[clear, firm] Grandpa locked you in... with a lion.')
# only for the short version (owner's note, 27 December 2026): nine clear sentences instead of pieces of the long film
DS={'n1': 'calm', 'n2': 'warm, calm', 'n3': 'sad', 'n4': 'slowly, tense', 'n5': 'tense', 'n6': 'worried', 'n7': 'slowly, amazed', 'n8': 'calm, serious', 'n9': 'warm, calm'}
X=json.load(open(R+'/script.json'))['short_lines'];T['short']=dict(voice=C['NARRATOR']['eleven'],who='NARRATOR',ids=[l['id'] for l in X],text='\n\n'.join(f"[{DS[l['id']]}] "+text(l) for l in X))
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']),'characters')
print(sum(len(v['text']) for v in T.values()))
used={k for k in D for l in S for q in D[k] if (l['speaker'] or 'NARRATOR')==k and l['say'].startswith(q)}
for k in D:
    for q in D[k]:
        if not any((l['speaker'] or 'NARRATOR')==k and l['say'].startswith(q) for l in S): print('no line starts with',k,q)
if '-v' in sys.argv:
    for k,v in T.items(): print('=====',k);print(v['text'])
