import json,os
L=json.load(open('/home/claude/animationchannel/channels/last-to-know/videos/009-early-wave/script.json'))['lines']
t=0;T={}
for l in L:
    t+=l['gap']; T.setdefault(l['part'],t); t+=len(l['say'].split())/3.3
S=[('The first 40 seconds',['hook','rule','promise']),('Monday',['want','monday','practice']),('Tuesday',['tuesday']),('Tuesday night',['night']),('Wednesday',['wednesday','raft']),('Wednesday night: the trap',['trap','fight']),('The pocket',['pocket','choice']),('Thursday',['thursday','quiet']),('Friday',['friday','storm','boom','live']),('Saturday',['saturday']),('Monday again',['last'])]
B={'You are nine.':'View from the top of the tower. The pool is as small as a stamp. A bird flies past, below you. Two seconds of wind.','Something walks through':'Sound: clack, clack, clack.','Your door opens.':'Dark. Clack, clack, clack. Closer and closer.','"What was that?"':'The old night. BOOM.','"AGAIN?"':'BOOM.','"You held my thumb':'Two silent seconds: the whole small hand around his thumb.','"And if it opens':'Four seconds. Nobody speaks.','You put on the gloves.':'Silence. You look at the tower. You look at Dad.','Everybody screams.':'BOOM.','"Again?" asks':'BOOM.','"That\'s the goat, sitting':'BOOM.','And the pocket is empty.':'Prrrt. Everybody looks at the goat.','It takes one second.':'SPLASH.'}
A={'Everybody looks at the wet man.':'He sees a green sleeve in the sky.','You stir a cloud':'It sets the hat down on a dog.','Fine. Then a rainbow':'It stays in the sky, crooked, until Friday.','Your hoodie is dry.':'Dad wears wooden slippers. He looks at the sleeve a little too long.','Ten minutes later':'Snow lies on the crooked rainbow, too.','The whole town sits':'The raft is tied to the rainbow.','"Instead, on Friday':'The goat wears the same tie as Dad. It eats the microphone.','Everybody laughs. This':'You do not laugh. From your window comes the growl.','In pajamas':'It is four in the morning. Outside it is bright day.','"You could have TOLD me that you have':'Every time Dad lifts the sun, it is day. Down: night. Far away in town, the mailman sits up in bed, lies down, sits up.','So you add wind.':'The widest view of the town: hundreds of hats in one sky, the coach runs after his.','"But you\'re here."':'Your whole hand is around his thumb, like back then. He puts the needle down.','"I have absolutely':'He smiles. For the first time on TV.','"Then you are EXTREMELY':'The goat eats the contract.','You look at the tower. You really':'Now we see the real tower: five small steps. Floor five ends at Dad\'s tie. The little bird stands underneath.','And one cloud rains.':'It keeps chewing.','"Just one,"':'He pulls his arm out of the suitcase. Outside, a giant hand with a wet ORANGE sleeve goes back up into the sky. Below, the goat chews. Clack.'}
used=set()
def note(D,say):
    for k,v in D.items():
        if say.startswith(k): used.add(k); return v
os.makedirs('/root/work/st/doc',exist_ok=True); R=[]
for k,(h,P) in enumerate(S,1):
    x=int(T[P[0]]); out=[f'## {h} · {x//60}:{x%60:02d}']
    for l in L:
        if l['part'] in P:
            b=note(B,l['say']); a=note(A,l['say'])
            if b: out.append(f'*{b}*')
            out.append(l['say'])
            if a: out.append(f'*{a}*')
    R.append('\n\n'.join(out))
print('unused:',[k for k in {**A,**B} if k not in used])
json.dump(R,open('/root/work/st/doc/all.json','w'),ensure_ascii=False)
open('/root/work/st/doc/all.md','w',encoding='utf-8').write('\n\n'.join(R))
