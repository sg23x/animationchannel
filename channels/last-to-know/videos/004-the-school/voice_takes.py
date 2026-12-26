"""Texts for the final recording, one take a person (narrator in four blocks). Writes voice_takes.json: {take: {voice, who, ids, text}}. A direction is read by the model, not spoken. No whispers at all. Lines 126 and 127 are the recordings of 27 and 28 (a memory), they are not recorded again."""
import json,os,sys
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
S=json.load(open(R+'/script.json'))['lines'];C=json.load(open(R+'/cast.json'))
D={ # narrator
2:'firmly',4:'tense',5:'slowly',7:'warm',8:'suspicious',10:'cold',15:'calm',16:'gently',18:'tense',
21:'suspicious',22:'warm, calm',29:'warm, calm',31:'gently, smiling',33:'cold',36:'calm',38:'sad',41:'suspicious',
45:'calm',49:'suspicious',51:'slowly',54:'firmly',56:'calm',59:'slowly',60:'cold',63:'slowly',65:'suspicious',67:'tense',69:'slowly',
71:'tense',73:'calm',75:'tense',77:'slowly',80:'slowly',82:'slowly',83:'cold',95:'urgent',99:'calm',101:'cold',104:'slowly',106:'slowly',107:'cold',
108:'tense',110:'sad',111:'slowly',113:'tense',114:'cold',116:'slowly',118:'calm',119:'slowly',121:'sad',124:'gently',131:'gently',132:'slowly',
# YOU
12:'urgent',20:'shouting, desperate',23:'warm, smiling',27:'playful',34:'desperate',53:'angry',58:'shouting',84:'cold',89:'broken',92:'confused',94:'shocked',96:'calling',97:'shouting',98:'shouting, desperate',112:'shouting',117:'coughing, shouting',122:'calling, out of breath',128:'slowly, voice breaking',
# LILY
24:'a seven-year-old girl, strict but playful',26:'proud',28:'serious',30:'happy, giggling',129:'a small voice, unsure',130:'a little strict, not afraid',
# MS. HALE
1:'surprised, friendly',9:'nervous',13:'friendly, on a loudspeaker',37:'too quickly, nervous',39:'to herself, afraid',42:'nervous, too quickly',66:'softly, guilty',85:'defensive, upset',87:'voice shaking',88:'crying',90:'ashamed',93:'flat, empty',
# TOM
46:'slow, calm, friendly',48:'serious',50:'slow, calm',55:'shouting, desperate',109:'shouting, desperate',123:'firmly, calm',125:'gently, slowly'}
T={}
def take(n,who,f):
    L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and l['id'] not in(126,127) and f(l)]
    T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join((f"[{D[l['id']]}] " if l['id'] in D else '')+text(l) for l in L))
for n,a,b in(('n1',1,34),('n2',35,70),('n3',71,107),('n4',108,132)): take(n,'NARRATOR',lambda l:a<=l['id']<=b)
for w in('YOU','LILY','MS. HALE','TOM'): take(w.lower().replace('ms. ',''),w,lambda l:True)
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']),'characters')
print(sum(len(v['text']) for v in T.values()))
if '-v' in sys.argv:
    for k,v in T.items(): print('=====',k);print(v['text'])
