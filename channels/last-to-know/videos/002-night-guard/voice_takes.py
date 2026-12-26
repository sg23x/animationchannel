"""Texts for the final recording, one take a person (narrator in four blocks). Writes voice_takes.json: {take: {voice, ids, text}}. A direction is read by the model, not spoken."""
import json,os,sys
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
S=json.load(open(R+'/script.json'))['lines'];C=json.load(open(R+'/cast.json'))
D={4:'tense',10:'quietly',16:'slowly',20:'tense',29:'slowly',31:'whispers',34:'quietly',42:'slowly',49:'whispers',55:'slowly',60:'tense',65:'quietly',68:'slowly',71:'quietly',73:'slowly',77:'quietly',84:'slowly',85:'whispers',86:'quietly',88:'slowly',94:'slowly',95:'quietly',98:'whispers',99:'slowly',100:'tense',116:'slowly',118:'tense',119:'slowly',122:'whispers',130:'slowly',134:'tense',139:'quietly',141:'quietly',142:'slowly',
8:'friendly',14:'calm',15:'firmly',22:'calm',27:'cold',47:'suspicious',56:'firmly',58:'cold',64:'firmly',69:'calm',74:'friendly',80:'suspicious',97:'quietly',117:'cold',121:'friendly',123:'calm',125:'quietly',126:'cold',128:'calm',129:'amused',131:'shocked',
3:'urgent',36:'quietly',38:'tense',40:'worried',44:'worried',46:'frustrated',53:'determined',66:'quietly',67:'slowly',104:'sad',106:'firmly',111:'tense',133:'firmly',
12:'whispers',21:'whispers',39:'whispers',43:'whispers',45:'whispers',48:'whispers',81:'quietly',102:'sad',105:'worried',115:'whispers',124:'firmly',127:'calm',132:'calm'}
T={};
def take(n,who,f):
    L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and f(l)]
    T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join((f"[{D[l['id']]}] " if l['id'] in D else '')+text(l) for l in L))
take('n1','NARRATOR',lambda l:l['part'] in(1,2));take('n2','NARRATOR',lambda l:l['part'] in(3,4));take('n3','NARRATOR',lambda l:l['part']==5);take('n4','NARRATOR',lambda l:l['part'] in(6,7))
for w in('YOU','BOSS','RAY'): take(w.lower(),w,lambda l:True)
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']),'characters');print(v['text'])
print(sum(len(v['text']) for v in T.values()))
