import json,re
V='/home/claude/animationchannel/channels/last-to-know/videos/009-early-wave/'
s=json.load(open('/root/work/st/script_old.json')); L={l['id']:l for l in s['lines']}
drop={'9','28','30','47'}; X=lambda i,t:L[i].__setitem__('say',t)
X('8','You found a suitcase under your bed. With the whole SKY in it.')
X('34','Your hoodie is dry. Only one green sleeve is dripping.')
X('38','You show Nina the suitcase. "Can it rain CHOCOLATE?" she asks.')
X('44','"Only over the pool," you say.')
X('50','Later, the pocket growls again. Somebody sewed it shut.')
X('57','Your town is one warm swimming pool.')
X('68','Up on a roof, all alone: Dad. He holds up a card with a sun.')
X('84','"And the goat?" you ask.')
X('85','"Just HUNGRY," says Dad.')
X('107','So he sews the wind in with the thunder.')
X('135','And the pocket is empty.')
X('140','"An honest weatherman? You\'re EXTREMELY hired!" says the lady.')
X('141','"The goat gets Mondays."')
for i,p in (('29',"suitcase|coach's hat"),): pass
L['135']['see']='prrrt; everybody looks at the goat; the open suitcase, the pocket torn and empty'
t=open(V+'shots.md').read().split('\n')
fixed={re.match(r'\d+',l)[0] for l in t if re.match(r'\d+[a-z] @-',l)}|{'2','33','1'}
for l in s['lines']:
    if l['id'] in fixed: continue
    if l['gap']>=.3: l['gap']=round(max(.2,l['gap']*.72),3)
for i,g in {'33':1.2,'34':.6,'65':1.15,'149':.7,'138':.65,'10':.3,'85':.15,'109':.55,'141':.2,'29':.3}.items(): L[i]['gap']=g
for i in ('11','52','60','64','79','106'): L[i]['gap']=round(L[i]['gap']+.13,3)
s['lines']=[l for l in s['lines'] if l['id'] not in drop]
for l in s['lines']:      # the counter words of a line that is gone go to the next one
    pass
json.dump(s,open(V+'script.json','w'),ensure_ascii=False,indent=1)
gone={'8b','30b','34b','38c','50b','57b','68b','84b','85b','107b','135d','140b','141a'}; out=[]
for l in t:
    m=re.match(r'(\d+[a-z])\b',l)
    if m:
        k=m[1]
        if k=='30a': l='29c @+0.05 | '+l.split('|')[1].strip(); out.append(l); continue
        if k in gone or re.match(r'\d+',k)[0] in drop: continue
        if k=='8c': l='8c @With | over the map in the suitcase: tiny clouds, a tiny sun, a tiny bird. Blue light on your face'
        if k=='68c': l='68c @Dad | close: Dad holds up the wet card, very straight'
        if k=='84a': l='84a | you hold up the map with the bitten corner'
        if k=='85a': l='85a | the kitchen: the goat, the corner of the map in its mouth, the bell rings'
        if k=='141b': l='141b | the goat eats the contract'
    out.append(l)
open(V+'shots.md','w').write('\n'.join(out))
def ed(f,a,b):
    q=open(V+'scenes/'+f).read()
    if b in q: return
    assert q.count(a)==1,(f,a[:60],q.count(a)); open(V+'scenes/'+f,'w').write(q.replace(a,b))
import glob
f38=[f for f in glob.glob(V+'scenes/*.js') if "shot('38b'" in open(f).read()][0].split('/')[-1]; f30=[f for f in glob.glob(V+'scenes/*.js') if "shot('30a'" in open(f).read() or "shot('29c'" in open(f).read()][0].split('/')[-1]
ed(f38,"NB(S,{mood:'happy',talk:l<1.2?voice(S):0},{mood:'sus',talk:l>1.2?voice(S):0})","NB(S,{mood:'happy',talk:voice(S)},{mood:'sus'})")
ed(f30,"shot('30a'","shot('29c'")
ed('a.js',"shot('2a',(S,l,d)=>{pool(S,{});D(S,960,960,{mood:moods(l,[0,'ok'],[.5,'proud']),look:[.1,0]})","shot('2a',(S,l,d)=>{LIVE(S,{mood:moods(l,[0,'ok'],[.5,'proud']),look:[.1,0]})")
q=open('/root/work/st/mk_sound.py').read(); i=q.index("X='''")+5; j=q.index("'''",i); rows=[]
for ln in q[i:j].split('\n'):
    r=[]
    for z in ln.split('|'):
        n,k,a,d=z.split(); k={'30a':'29c','8b':'8c'}.get(k,k)
        if k in gone or re.match(r'\d+',k)[0] in drop: continue
        r.append(' '.join((n,k,a,d)))
    if r: rows.append('|'.join(r))
q=q[:i]+'\n'.join(rows)+q[j:]
q=q.replace('"107b"','"107a"').replace('"34a","47b"','"34a","46b"')
open('/root/work/st/mk_sound.py','w').write(q)
