"""Texts for the final recording. Ben dazed and Ben awake apart, Dr. Webb friendly, confessing and in the water apart, the narrator in three blocks. Writes voice_takes.json: {take: {voice, who, ids, text}}. A direction is read by the model, not spoken."""
import json,os,sys
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
S=json.load(open(R+'/script.json'))['lines'];C=json.load(open(R+'/cast.json'))
D={2:'firm, quick',8:'tense',10:'suspicious',15:'calm',16:'tense',17:'slowly, tense',18:'low, calm',20:'flat',22:'warm, then tense',23:'determined',30:'tense, held back',34:'slowly, cold',36:'tense',37:'slowly',39:'urgent, tense',42:'calm, doubtful',49:'slowly',52:'flat, calm',56:'surprised, slowly',64:'cold, quick',71:'slowly, understanding',72:'slowly, bitter',73:'urgent',77:'tense, quick',78:'slowly, cold',84:'amazed, soft voice',87:'slowly, moved',89:'calm',91:'warm, moved',92:'tense, calm',
1:'dreamy, cheerful, slurred, like after an operation',11:'low, serious, awake',25:'giggling, slurred',27:'slowly, dreamy, slurred',29:'dreamy, slurred',31:'puzzled, slurred',33:'dreamy, half asleep',35:'dreamy, calm, half asleep',
53:'confused, just woke up',55:'embarrassed',57:'warm, shy',58:'warm, smiling',60:'calm',61:'afraid',63:'confused',65:'slowly, understanding, shocked',75:'tired',76:'slowly, then shocked',94:'worried, tender',
3:'laughing, amused',4:'laughing',7:'light, then suddenly worried',13:'worried, sisterly',24:'warm, pretending to be calm',26:'holding back fear',28:'tense, soft voice',32:'calm, pretending',38:'breaking, close to tears',40:'worried',43:'urgent',45:'desperate',47:'determined',50:'close to tears, grateful',51:'breaking, crying',54:'cold',59:'cold, urgent',62:'desperate',74:'urgent',81:'shouting',83:'crying, shouting',85:'shouting, urgent',95:'soft, ashamed, loving',
5:'friendly, tired',6:'friendly, warm',19:'serious, calm',21:'surprised, then kind',41:'friendly, amused',44:'slowly, shaken',46:'low, slowly',48:'firmly, quick',
66:'broken, close to tears, talking to a sleeping man',67:'broken, ashamed',68:'broken, desperate',69:'broken, bitter',70:'broken, begging',
79:'shouting, desperate',80:'shouting, out of breath',82:'broken, exhausted',86:'through his teeth, straining',90:'exhausted, urgent',93:'broken, calm, ashamed',
12:'teenage boy, annoyed, smiling',14:'teenage boy, laughing, proud',88:'weak, hoarse, cold, close to tears'}
P={}
def one(l):
    i=l['id'];return (f"[{D[i]}] " if i in D else '')+(P.get(i) or text(l))
T={}
def take(n,who,f):
    L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and f(l)]
    T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join(one(l) for l in L))
for n,a,b in(('n1',1,3),('n2',4,7),('n3',8,10)): take(n,'NARRATOR',lambda l:a<=l['part']<=b)
take('you1','YOU',lambda l:l['part']<=6);take('you2','YOU',lambda l:l['part']>6)
take('ben1','BEN',lambda l:l['part']<=6);take('ben2','BEN',lambda l:l['part']>6)
take('webb1','DR. WEBB',lambda l:l['part']<=6);take('webb2','DR. WEBB',lambda l:l['part']==8);take('webb3','DR. WEBB',lambda l:l['part']>8)
take('leo','LEO',lambda l:True)
T['hook']=dict(voice=C['BEN']['eleven'],who='BEN',ids=['h1'],text='[dreamy, slurred, like after an operation] The boy is cold. Don\'t tell my wife.')
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']),'characters')
print(sum(len(v['text']) for v in T.values()))
if '-v' in sys.argv:
    for k,v in T.items(): print('=====',k);print(v['text'])
