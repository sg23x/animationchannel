"""Texts for the final recording, one take a person (narrator in four blocks). Writes voice_takes.json: {take: {voice, who, ids, text}}. A direction is read by the model, not spoken. No whispers at all in this video."""
import json,os,sys
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
S=json.load(open(R+'/script.json'))['lines'];C=json.load(open(R+'/cast.json'))
D={ # narrator
1:'firmly',2:'tense',3:'slowly',6:'slowly',8:'sad',10:'calm',13:'cold',14:'tense',16:'slowly',18:'cold',
23:'calm',25:'suspicious',28:'tense',32:'cold',35:'tense',37:'slowly',39:'slowly',41:'firmly',45:'slowly',47:'firmly',
50:'calm',52:'tense',56:'urgent',57:'slowly',59:'tense',61:'slowly',63:'cold',66:'tense',68:'calm',70:'cold',
71:'firmly',73:'cold',75:'suspicious',77:'slowly',84:'tense',86:'urgent',89:'urgent',92:'slowly',94:'suspicious',96:'slowly',98:'cold',
100:'calm',101:'slowly',105:'suspicious',107:'slowly',109:'firmly',111:'slowly',117:'tense',119:'calm',121:'tense',123:'cold',124:'slowly',
127:'slowly',129:'tense',131:'firmly',134:'slowly',139:'calm',142:'gently',143:'slowly',147:'gently',148:'slowly',150:'slowly',
# YOU
17:'shouting with joy, out of breath',81:'tense',102:'worried',104:'firmly',113:'shocked',116:'firmly',132:'cold',133:'calm',138:'sad',144:'reading slowly, voice breaking',146:'crying softly, smiling',
# JUNE
20:'delighted',29:'friendly',30:'serious',33:'worried',49:'casual',74:'kindly',83:'sweetly',99:'pitying',130:'cold',135:'bitter',136:'slowly',137:'angry',
# COLE
24:'calm',44:'firmly',76:'low, urgent',78:'frustrated',79:'slowly',82:'cold',90:'shouting',106:'frustrated',108:'firmly',112:'grim',114:'calm',115:'cold',
# BUCK
22:'laughing, loud',42:'loud',43:'sly',48:'friendly',69:'out of breath',87:'ashamed'}
T={}
def take(n,who,f):
    L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and f(l)]
    T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join((f"[{D[l['id']]}] " if l['id'] in D else '')+text(l) for l in L))
for n,a,b in(('n1',1,40),('n2',41,85),('n3',86,125),('n4',126,150)): take(n,'NARRATOR',lambda l:a<=l['id']<=b)
for w in('YOU','JUNE','COLE','BUCK'): take(w.lower(),w,lambda l:True)
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']),'characters')
print(sum(len(v['text']) for v in T.values()))
if '-v' in sys.argv:
    for k,v in T.items(): print('=====',k);print(v['text'])
