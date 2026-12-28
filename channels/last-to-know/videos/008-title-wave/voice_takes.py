"""Texts for the final recording: one narrator, six takes. Writes voice_takes.json {take: {voice, who, ids, text}}. A direction in [ ] is read by the model, not spoken."""
import json,os
R=os.path.dirname(os.path.abspath(__file__));S=json.load(open(R+'/script.json'))['lines'];V='zfc8CJQpe8Kqyl0vvCzo'
D={1:'excited, quick storyteller',2:'dry, amused',4:'delighted old man',5:'low, mysterious, then cheerful',6:'amused, quick',7:'dry',8:'warm, amused',10:'curious, slower',11:'innocent old man, then dry',
12:'cheerful, quick',13:'bossy little girl',15:'low, slowly',16:'dry, quick',17:'warm',19:'soft, slowly',20:'cheerful',21:'cheerful, quick',23:'mock serious',24:'like a sports commentator, tense',26:'tense',27:'whimsical, slowly',28:'quick, amused',29:'dry',
30:'quick, playful',31:'amused',33:'dry',34:'like a sports commentator',36:'tired, amused',37:'casual',38:'dry',39:'quick, impressed',40:'casual',41:'innocent',42:'thoughtful',43:'polite old gentleman',
44:'cheerful, quick',46:'smug',47:'amused',48:'dry',49:'tense',51:'slowly, tense, amused',52:'hurt, polite',53:'quiet and serious',54:'cheerful, innocent',57:'quick, amused',58:'warm, naive',
59:'like a boxing announcer',60:'bored kid',61:'dry',62:'quick, excited',64:'casual, then dry',65:'slowly, tense',66:'very slowly',67:'dry',68:'casual',69:'thin, shaken voice',70:'mysterious, calm',71:'amused',72:'effortful',73:'flat',74:'dry',75:'cheerful',76:'casual',77:'amused',78:'innocent kid',79:'serious, slowly',80:'quiet',81:'slowly, warm',
82:'warm, quick',83:'dry',84:'warm',85:'curious kid, then thoughtful',86:'quieter',87:'slowly',89:'dry, slowly',90:'cheerful, quick',91:'worried',92:'forced cheerful',93:'cheerful',94:'casual',95:'slower',96:'kind kid, thoughtful',97:'quick',98:'slowly',99:'innocent kid',100:'soft, relieved old man',101:'amused, warm',
102:'proud, calm',103:'serious',104:'tired, sad, slowly',106:'soft, sad',107:'quick, like a sports commentator',109:'quick, tense',110:'surprised, slowly',111:'low',112:'serious',113:'slowly, shocked',114:'soft',115:'slowly',116:'very soft, slowly',
117:'old man, honest, calm',118:'old man, a little ashamed',120:'warm, moved',121:'small voice',122:'hurt, quiet',123:'old man, very warm',124:'quiet',125:'calm, tense',127:'tense, quick',128:'soft, slowly',129:'warm, gentle',130:'gentle kid',131:'slowly, tense',132:'silly, soft',133:'laughing',
134:'gruff, moved, then amused',135:'soft, moved, slowly',136:'careful old man, then dry',137:'dry, warm',138:'soft, slowly',139:'cheerful, quick',140:'mysterious, amused',141:'polite',142:'sleepy, calm',143:'alarmed',144:'smug kid',145:'dry',146:'sleepy, satisfied',147:'mysterious, amused, slowly'}
P={102:'You have won... six hundred and twenty-six times.',132:'“Peekaboo,” he says.'}
KEEP={1,4,5,8,10,11,12,15,16,19,21,24,27,28,30,33,34,36,38,39,43,46,49,51,52,53,54,57,59,61,64,65,68,69,70,73,75,78,79,81,82,85,87,89,90,92,95,98,100,102,104,106,107,110,113,115,116,117,120,122,123,125,128,130,131,133,134,135,137,139,142,143,144,146,147}   # one direction every second or third line, more makes the voice jump
D={k:v for k,v in D.items() if k in KEEP}
T={}
O=[l['id'] for l in S]
D.update({1007:'dry, amused',1020:'serious, slowly',1331:'old man, amazed, close to tears',148:'sleepy, satisfied',1381:'dry, a little mysterious'})
for n,a,b in(('a','1','29'),('b','30','58'),('c','59','81'),('d','82','106'),('e','107','1331'),('f','134','148')):   # from line to line in the order of the film
    L=S[O.index(a):O.index(b)+1];T[n]=dict(voice=V,who='NARRATOR',ids=[l['id'] for l in L],text='\n\n'.join((f"[{D[int(l['id'])]}] " if int(l['id']) in D else '')+l['say'].replace(' HIM',' him') for l in L))
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print(k,len(v['ids']),'lines',len(v['text']),'characters')
print(sum(len(v['text']) for v in T.values()))
