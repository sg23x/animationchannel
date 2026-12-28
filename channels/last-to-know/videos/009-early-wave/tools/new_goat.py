"""29 December 2026, 00:57: the goat earns the job, Dad gets the snow, the whole rule. Run once, after new_open.py."""
import json,os,re
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
s=json.load(open(V+'script.json'));L=s['lines'];G={l['id']:l for l in L}
def new(i,part,say,see,gap,**k): return dict(id=i,part=part,speaker='',say=say,see=see,gap=gap,**k)
G['29'].update(say='"And tomorrow?" they ask the goat. They hold up two cards. A sun. And a boat.',see='the microphone, two hands with two cards')
G['38'].update(say='Everybody is angry at Dad. "You said SUN! The GOAT said BOAT!"',see='the town on a raft; the goat with the rest of the card')
G['52'].update(say='But now the wind won\'t stop. "You can\'t undo weather," says Dad. "You can only add more. And it ALL keeps going, until you shut the suitcase."',see='wind in the room, Dad explains, the open suitcase, the lid and the key')
G['156'].update(say='You let the cloud go. Perfect. But you forgot the WIND.',see='the snow cloud right over the little school; the wind takes it',gap=.45)
N={'29':[new('129','tuesday','"MEH." The goat eats the BOAT. Everybody laughs.','the goat eats the card with the boat',.45)],
 '156':[new('157','repair','The school gets ONE snowflake. Dad gets the rest.','the school, one snowflake; Dad in snow up to his chin',.5)]}
O=[]
for l in L: O.append(l);O+=N.get(l['id'],[])
G['55']['gap']=.65
s['lines']=O;json.dump(s,open(V+'script.json','w'),ensure_ascii=False,indent=1);print(len(O),'lines',sum(len(l['say'].split()) for l in O),'words')
R={'29':["29a | a microphone in front of the goat","29b @They | two hands hold up two cards: a sun and a boat, the goat looks from one to the other"],
'129':["129a | MEH","129b @The | the goat eats the card with the boat","129c @Everybody | everybody laughs"],
'38':["38a | the town on the roofs and on a raft, all look at one side","38b @You | two angry people, very close","38c @GOAT | the goat, half a boat card in its mouth"],
'52':["52a | the wind in your room","52b @You | Dad explains, hair to the side","52c @And | the open suitcase: wind, clouds and drops come out of it","52d @until | very close: the lid and the key"],
'156':["156a | the snow cloud exactly over the little school","156b @But | the wind takes it, far away"],
'157':["157a | the real school, one single snowflake","157b @Dad | your room: Dad in snow up to his chin, you look at him"]}
lines=open(V+'shots.md').read().split('\n');out=[];idof=lambda l:(re.match(r'^(\d+)[a-z]?(?:\s+@\S+)?\s*\|',l) or [None,None])[1];i=0
while i<len(lines):
    k=idof(lines[i])
    if k is None: out.append(lines[i]);i+=1;continue
    j=i
    while j<len(lines) and idof(lines[j])==k: j+=1
    out+=R.get(k,lines[i:j]);out+={'29':R['129'],'156':R['157']}.get(k,[]);i=j
open(V+'shots.md','w').write('\n'.join(out))
