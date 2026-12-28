"""29 December 2026, 00:52: new opening, a reason for Monday, Dad's math test, the idea of Thursday. Run once."""
import json,os
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
s=json.load(open(V+'script.json'));L=s['lines'];G={l['id']:l for l in L}
def new(i,part,say,see,gap,**k): return dict(id=i,part=part,speaker='',say=say,see=see,gap=gap,**k)
G['1'].update(say='On live TV, your dad says: "SUNNY!" In your bed, you squeeze one tiny cloud.',see='live TV: Dad with the sun card, the giant hand with a cloud is already above him; you in bed squeeze the tiny cloud');G['1'].pop('keep',0)
G['5'].update(see='the giant hand squeezes the cloud over his head; his wet face',gap=.14)
G['9'].update(say='It all starts with a suitcase under your bed. With the whole SKY in it.',gap=.5);G['9'].pop('keep',0)
G['10'].update(say='As long as it is open, YOU make the weather.',see='the little key in the lock; your finger pushes a tiny cloud, outside a big one moves',gap=.4)
G['12'].update(gap=.6)
G['15'].update(say='You squeeze EVERY cloud. Your sleeve is all wet.',gap=.4);cnt=G['15'].pop('count')
G['23'].update(say='"NO SCHOOL!" shouts every kid in town. It works! On Friday, you just do that again.',see='all the kids, arms up; the calendar: snow for Friday')
G['54'].update(say='Then you have an idea. "What if it only snows on the SCHOOL?"',see='you, a tiny snow cloud in your hand; the little school on the map',gap=.55)
G['55'].update(say='So you add a little sun. And a little rain. And a little more of EVERYTHING.',see='your hands, faster and faster',gap=.5)
N={'6':[new('107','hook','Your dad is the weatherman. He was never wrong. Until YOU.','you next to the TV with your wet dad on it',.45),new('108','hook','You only want to miss ONE test at school. But in two days, a GOAT will have his job.','the test; the goat with a tie in his chair',.45)],
 '14':[new('115','monday','Today is Monday. You have four days to learn how to close a school. So today, you practice.','the calendar, Monday to Friday; you, sleeves up',.75,count=cnt)],
 '49':[new('149','thursday','"What did YOU do with it?"','you, big eyes',.55),new('150','thursday','"I made it snow. For eleven days."','long ago: the little boy, the street deep in snow',.45),new('151','thursday','"Why?"','you',.4),new('152','thursday','Dad looks at you. "Math test."','Dad, very close',.4)],
 '54':[new('155','repair','"Can you hit it?" asks Dad.','Dad looks at the tiny school',.45),new('156','repair','You can NOT.','the wind blows the snow cloud past the school, over the whole town',.4)]}
O=[]
for l in L:
    if l['id'] in('2','3','4','7','8','11'): continue
    O.append(l);O+=N.get(l['id'],[])
s['lines']=O;json.dump(s,open(V+'script.json','w'),ensure_ascii=False,indent=1)
print(len(O),'lines',sum(len(l['say'].split()) for l in O),'words')
