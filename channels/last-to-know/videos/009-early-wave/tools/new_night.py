"""29 December 2026, 01:07: the suitcase is shut on Monday evening, reasons on Thursday, the honest weatherman. Run once, after new_goat.py."""
import json,os,re
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
s=json.load(open(V+'script.json'));L=s['lines'];G={l['id']:l for l in L}
G['32'].update(say='Forget the test. First, you help Dad. He said SUN? He gets sun.')
G['52'].update(say='But now the wind won\'t stop. "You can\'t undo weather," says Dad. "You can only add more. Or SHUT it."',see='wind in the room, Dad explains, the lid and the key')
G['55'].update(say='So you add a little sun, to melt Dad. And a little rain, to cool the sun. And a little more of EVERYTHING.',see='the little sun over Dad in the snow; your hands on the map, faster and faster')
G['85'].update(say='"Finally! An HONEST weatherman!" And the whole town claps for DAD.')
G['86'].update(say='Then the goat comes back. By bus. From now on, it works on Mondays.')
O=[]
for l in L:
    O.append(l)
    if l['id']=='18': O.append(dict(id='118',part='monday',speaker='',say='At night, you shut the suitcase. And the rain stops.',see='your hands shut the suitcase; the town at night, the rain stops',gap=.6))
s['lines']=O;json.dump(s,open(V+'script.json','w'),ensure_ascii=False,indent=1);print(len(O),'lines',sum(len(l['say'].split()) for l in O),'words')
R={'52':["52a | the wind in your room","52b @You | Dad explains, hair to the side","52c @Or | very close: the lid and the key"],
'55':["55a | you hold the little sun over Dad, the snow around him melts","55b @And | rain on the map","55c @And:2 | everything at once"],
'85':["85a | two people from the town, very close, happy","85b @And | the whole town claps","85c @for | Dad does not know where to look"],
'86':["86a @-0.3 | a bus stops","86b @By | the door is open: the goat","86c @From | the studio: Dad and the goat side by side"]}
A={'18':["118a | night, your room: your two hands shut the suitcase","118b @And | the town at night, the rain stops, the moon comes out"]}
lines=open(V+'shots.md').read().split('\n');out=[];idof=lambda l:(re.match(r'^(\d+)[a-z]?(?:\s+@\S+)?\s*\|',l) or [None,None])[1];i=0
while i<len(lines):
    k=idof(lines[i])
    if k is None: out.append(lines[i]);i+=1;continue
    j=i
    while j<len(lines) and idof(lines[j])==k: j+=1
    out+=R.get(k,lines[i:j]);out+=A.get(k,[]);i=j
open(V+'shots.md','w').write('\n'.join(out))
