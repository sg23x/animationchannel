"""Texts for the final recording, one take a person (narrator in four blocks). Writes voice_takes.json: {take: {voice, who, ids, text}}. A direction is read by the model, not spoken. No whispers at all."""
import json,os,sys
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
J=json.load(open(R+'/script.json'));S=J['lines'];C=json.load(open(R+'/cast.json'))
N={1:'firm, quick',4:'slowly',7:'low',9:'warm, light',11:'tense',16:'warm',19:'suspicious',22:'low',26:'slowly, cold',28:'determined',29:'slowly, tense',31:'tense',38:'tense',43:'slowly',44:'low, suspicious',45:'slowly, cold',48:'calm',50:'softly, puzzled',51:'slowly, cold',52:'tense',57:'slowly, heavy',60:'urgent',62:'shocked, slowly',63:'tense',64:'slowly',69:'slowly',70:'gently, amazed',71:'urgent',72:'slowly, firm',75:'tense',77:'relieved',78:'tense',80:'tense, slowly',81:'quietly relieved',83:'slowly',84:'slowly, sad',86:'gently',88:'gently',89:'slowly, afraid',91:'calm, slowly',92:'warm'}
D={'YOU':{5:'confused, nervous',32:'worried',36:'suspicious',39:'hurt, slowly',41:'cold, angry',54:'cold, slowly',55:'afraid, firm',56:'shouting, desperate',73:'determined, tense',74:'shouting',79:'firmly, pleading',90:'afraid, calling'},
'DANIEL':{12:'calm, low',14:'warm, laughing',15:'warm, amused',21:'tense',33:'out of breath',35:'tense, pleading',37:'sad',40:'ashamed, after a pause',42:'ashamed, low',46:'tense',47:'pleading',58:'begging',59:'shouting',87:'exhausted, warm'},
'MAYA':{18:'laughing, calling out',20:'flat, serious',61:'screaming, far away',65:'out of breath, urgent',66:'urgent',67:'urgent, pleading',68:'out of breath',93:'laughing, happy'},'OWEN':{23:'worried, gentle'}}
def one(l):
    t=(N if not l['speaker'] else D[l['speaker']]).get(l['id']);return (f'[{t}] ' if t else '')+text(l)
T={}
def take(n,who,f): L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and f(l)];T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join(map(one,L)))
for n,a,b in(('n1',1,2),('n2',3,5),('n3',6,7),('n4',8,9)): take(n,'NARRATOR',lambda l:a<=l['part']<=b)
for w in('YOU','DANIEL','MAYA','OWEN'): take(w.lower(),w,lambda l:True)
h=J['hook_short'];T['hook']=dict(voice=C['NARRATOR']['eleven'],who='NARRATOR',ids=['h1','n1'],text='[firm, quick] '+h['say']+'\n\n[low, slowly] '+J['short_lines'][0]['say'])
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']))
print(sum(len(v['text']) for v in T.values()))
if '-v' in sys.argv:
    for k,v in T.items(): print('=====',k);print(v['text'])
