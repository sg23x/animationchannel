"""Texts for the final recording, one take a person, the narrator in three blocks, the shouting of Mia and the rider apart from the quiet lines. Writes voice_takes.json: {take: {voice, who, ids, text}}. A direction is read by the model, not spoken."""
import json,os,sys
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
S=json.load(open(R+'/script.json'))['lines'];C=json.load(open(R+'/cast.json'))
D={2:'firm, quick',4:'warm, calm',5:'tense',9:'tense, slowly',11:'slowly, cold',13:'tense',15:'suspicious',16:'tense',18:'puzzled, slowly',19:'warm, calm',23:'sad, calm',26:'worried, slowly',29:'flat, short',32:'tense',33:'urgent',35:'tense',36:'urgent, tense',38:'tense, frustrated',41:'urgent',42:'quick',45:'tense',46:'flat',47:'sad, calm',51:'tired, then tense',52:'hopeful',53:'tense',55:'slowly, sad',57:'determined',59:'suspicious, slowly',60:'puzzled, slowly',62:'relieved',65:'warm',67:'proud, warm',76:'slowly, shaken',79:'slowly, bitter',81:'slowly',82:'urgent',83:'slowly, moved',86:'calm, quiet',
7:'desperate, shouting',14:'calm, firm',21:'warm, a little proud',25:'warm',31:'soft, gentle',40:'shouting',44:'firm, gentle',49:'confused',64:'relieved, warm',70:'nervous, hurried',84:'begging, crying',87:'afraid, low',91:'slowly, understanding',94:'broken, sad',
1:'small child, curious',3:'proud little child',6:'child screaming, frightened',12:'child shouting, crying',22:'happy little child',28:'child, upset',30:'small child, sad',39:'child spelling letters, slowly',43:'very small, frightened child',48:'puzzled child',50:'small, honest child',56:'small, sad child',61:'whispers',63:'hopeful child',68:'puzzled child',71:'child spelling, then curious',74:'child reading slowly',77:'tired child, yawning',85:'almost asleep, weak',96:'sleepy, soft child',
20:'busy, calm',24:'afraid, soft voice',27:'crying, desperate',75:'crying, screaming in fear',88:'empty, exhausted',89:'exhausted, low',90:'sad, low',92:'firm, tired',93:'sad',95:'warm, close to tears',
69:'screaming from far away',72:'out of breath, afraid',73:'shouting, urgent',78:'shouting, afraid',80:'screaming, panic'}
P={3:'Em... I... A... That’s me!',39:'En... Oh... Tee...',71:'Double-you... A... Ell... Daddy, who’s Walter?',85:'A... Em...',74:'NOT... the... pill.',48:'The phone said NOT, Daddy.'}
def one(l):
    i=l['id'];return (f"[{D[i]}] " if i in D else '')+(P.get(i) or text(l))
T={}
def take(n,who,f):
    L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and f(l)]
    T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join(one(l) for l in L))
for n,a,b in(('n1',1,3),('n2',4,6),('n3',7,10)): take(n,'NARRATOR',lambda l:a<=l['part']<=b)
for w in('YOU','MIA','ANNA','RIDER'): take(w.lower(),w,lambda l:True)
T['hook']=dict(voice=C['MIA']['eleven'],who='MIA',ids=['h1'],text='[small child, serious, curious] Daddy, did you steal me?')
T['short']=dict(voice=C['NARRATOR']['eleven'],who='NARRATOR',ids=['n1'],text='[tense] And a woman on a motorbike... follows you.')
# recorded once more, because they were not understood alone
T['mia2']=dict(voice=C['MIA']['eleven'],who='MIA',ids=[68],text='[puzzled child, clearly] Mine... are white.')
T['you2']=dict(voice=C['YOU']['eleven'],who='YOU',ids=[87],text='[afraid, clearly, slowly] Will she... wake up?')
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']),'characters')
print(sum(len(v['text']) for v in T.values()))
if '-v' in sys.argv:
    for k,v in T.items(): print('=====',k);print(v['text'])
