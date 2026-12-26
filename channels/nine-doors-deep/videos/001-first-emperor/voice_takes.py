"""Texts for the final recording: narrator in five blocks, Sima Qian alone. Writes voice_takes.json: {take: {voice, ids, text}}. A direction in [ ] is read by the model, not spoken. No whispers."""
import json,os,sys
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
S=json.load(open(R+'/script.json'))['lines'];C=json.load(open(R+'/cast.json'))
D={1:'calm',3:'slowly',5:'cold',6:'firmly',9:'slowly',11:'calm',13:'firmly',15:'intrigued',16:'slowly',
17:'firmly',19:'awed',22:'calm',25:'amused',26:'cold',28:'tense',30:'tense',32:'slowly',
33:'firmly',34:'calm',35:'cold',38:'intrigued',39:'slowly',42:'calm',45:'firmly',46:'dry',47:'intrigued',
48:'firmly',51:'tense',53:'awed',55:'slowly',56:'intrigued',58:'slowly',59:'firmly',
61:'firmly',63:'calm',66:'calm',68:'firmly',70:'tense',72:'cold',73:'firmly',
74:'firmly',76:'calm',78:'tense',80:'dry',82:'slowly',83:'tense',87:'calm',88:'cold',
90:'firmly',91:'tense',93:'slowly',95:'firmly',98:'tense',99:'intrigued',102:'calm',103:'slowly',104:'tense',107:'cold',
108:'firmly',109:'intrigued',111:'awed',113:'slowly',115:'calm',118:'firmly',121:'cold',122:'intrigued',124:'slowly',125:'tense',126:'cold',
127:'firmly',128:'calm',130:'slowly',132:'sad',133:'calm',135:'firmly',136:'slowly',138:'awed',139:'cold',140:'dry',141:'slowly',
142:'firmly',144:'calm',146:'tense',149:'slowly',150:'awed',153:'cold',155:'sad',157:'calm',158:'firmly',160:'cold',162:'slowly',164:'cold',165:'calm',167:'slowly',168:'firmly',169:'slowly',
170:'calm',172:'slowly',173:'calm',174:'warm',175:'cold',
65:'calm',84:'slowly',86:'cold',92:'firmly',110:'slowly',171:'awed'}
T={}
def take(n,who,f):
    L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and f(l)]
    T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join((f"[{D[l['id']]}] " if l['id'] in D else '')+text(l) for l in L))
for n,a,b in(('n1',0,1),('n2',2,4),('n3',5,6),('n4',7,8),('n5',9,10)): take(n,'NARRATOR',lambda l:a<=l['door']<=b)
take('sima','SIMA QIAN',lambda l:True)
assert sorted(i for t in T.values() for i in t['ids'])==[l['id'] for l in S]
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']),'characters');print(v['text'])
print(sum(len(v['text']) for v in T.values()))
