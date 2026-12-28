import json,hashlib,os
L=json.load(open('/home/claude/animationchannel/channels/last-to-know/videos/009-early-wave/script.json'))['lines']
t=0;T={}
for l in L:
    t+=l['gap']; T.setdefault(l['part'],t); t+=len(l['say'].split())/2.9
S=[('The first 45 seconds',['hook','rule','promise']),('Monday',['want','monday','practice','goat']),('Tuesday',['tuesday']),('Tuesday night',['night']),('Wednesday',['wednesday','raft']),('Wednesday night: the trap',['trap','fight']),('The pocket',['pocket','choice']),('Thursday',['thursday','quiet']),('Friday',['friday','storm','boom','live']),('Saturday',['saturday']),('Monday again',['last'])]
B={'14':'View from the top of the tower. The pool is as small as a stamp. A bird flies past, below you. Two seconds of wind.',
'55':'Sound: clack, clack, clack.','74':'Dark. Clack, clack, clack. Closer and closer.','90':'The old night. BOOM.','92':'BOOM.','94':'Two silent seconds: the whole small hand around his thumb.',
'97':'Four seconds. Nobody speaks.','126':'BOOM.','129':'BOOM.','132':'BOOM.','135':'Prrrt. Everybody looks at the goat.','148':'SPLASH.'}
A={'5':'He sees a green sleeve in the sky.','28':'It sets the hat down on a dog.','32':'It stays in the sky, crooked, until Friday.','39':'Dad wears wooden slippers. He looks at the sleeve a little too long.',
'66':'The goat wears the same tie as Dad. It eats the microphone.','71':'You do not laugh. From your window comes the growl.','77':'It is four in the morning. Outside it is bright day.',
'83':'Every time Dad lifts the sun, it is day. Down: night. Far away in town, the mailman sits up in bed, lies down, sits up.','88':'','125':'Your whole hand is around his thumb, like back then. He puts the needle down.',
'137':'He smiles. For the first time on TV.','141':'The goat eats the contract.','145':'Now we see the real tower. Floor five ends at Dad\'s tie.','152':'It keeps chewing.'}
os.makedirs('/root/work/st/doc',exist_ok=True)
for k,(h,P) in enumerate(S,1):
    x=int(T[P[0]]); out=[f'## {h} · {x//60}:{x%60:02d}']
    for l in L:
        if l['part'] in P:
            if B.get(l['id']): out.append(f"*{B[l['id']]}*")
            out.append(l['say'])
            if A.get(l['id']): out.append(f"*{A[l['id']]}*")
    f=f'/root/work/st/doc/{k}.md'; open(f,'w',encoding='utf-8').write('\n\n'.join(out)); b=open(f,'rb').read()
    print(k,h,len(b),hashlib.sha256(b).hexdigest())
