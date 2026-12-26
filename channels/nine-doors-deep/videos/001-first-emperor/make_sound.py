# writes sound.json from the words of the film. python3 make_sound.py   (after cut.py has written timeline.json once)
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)));TL={q['id']:q for q in json.load(open('timeline.json'))};S=json.load(open('script.json'))['lines'];LN={l['id']:l['say'] for l in S};X=[];k=lambda s:re.sub('[^a-z0-9]','',s.lower())
def word(sh,w,n=0):
    q=TL[sh];W=[x for s in q['subs'] for x in s['w']];m=[i for i,x in enumerate(W) if k(x['t'])==k(w)];assert m,(sh,w);i=m[min(n,len(m)-1)];c=0
    for id in q['lines']:
        L=len(LN[id].split())
        if i<c+L: return id,W[i]['s']-W[c]['s']
        c+=L
def s(sh,w,name,g=-12,d=0,len=None,n=0):
    id,o=word(sh,w,n) if w else (TL[sh]['lines'][0],0);e=dict(line=LN[id],s=name,g=g,d=round(o+d-.04,2));len and e.update(len=len);X.append(e)
CARD=['one','two','three','four','five','six','seven','eight']
for i in range(1,9): s(f'card{i}','','gong',-9,-1.12);s(f'card{i}','','stone',-17,-.25)
s('card9','','boom',-9,-1.4);s('card9','','wind',-20,-1.3,4)
s('o1','','wind',-24,-.5,5);s('o1','','crickets',-27,-.5,2.6);s('o1','inside','boom',-9,-.1);s('o3','','drip',-15,.6);s('o3','opened','drip',-17,.2);s('o4','','sweep',-20,0);s('o4','find','ping',-22);s('o4b','','wind',-22,-.1,2.4);s('o5','','lamp',-10,.2)
for i in range(9): s('o6','nine','drum',-19 if i<8 else -10,-.1+i*.2)
s('o7','','wind',-20,-.2,5);s('o7','stops','boom',-11);s('o8','digging','dig',-13,-.6);s('o8','digging','dig',-13,.25);s('o8','grave','dig',-13,.2)
for i in range(6): s('o9','conquered','drum',-15,.05+i*.36)
s('o9','china','gong',-14,-.05);s('o10','first','boom',-10);s('o11','','pen',-17,0,2.3);s('o11','sky','shimmer',-19,-.2);s('o11','rivers','whoosh',-19,-.3);s('o11','traps','twang',-9,.15)
s('a1','light','whoosh',-20,-.4);s('a1','face','boom',-9);s('a2','thousands','boom',-9);s('a3','terracotta','drum',-12);s('a4','forgotten','whoosh',-20)
s('a5','','field',-25,0,4.2);s('a5','1974','dig',-12);s('a5','farmers','dig',-12);s('a5','dug','dig',-12,.2);s('a6','found','crumble',-16,-.3);s('a6','army','boom',-10,.1)
s('a7','real','shimmer',-22);s('a7','real','shimmer',-24,.1,n=1);s('a7','one','tin',-22);s('a7','forty','drum',-10);s('a8','sharp','shimmer',-17,-.4);s('a9','walk','steps',-17,-1.0,3.2)
s('a10','broken','crumble',-17);s('a11','arms','plate',-24);s('a11','heads','plate',-24);s('a11','fire','fire',-19,-.6,1.6);s('a12','','fire',-15,-.2,3.9);s('a12','angry','drum',-8)
s('b1','','fire',-24,-.2,4);
for i in range(5): s('b1','','drum',-16,.3+i*.8)
s('b2','xiang','drum',-11);s('b2','archaeologists','paper',-15);s('b2','prime','plate',-13);s('b2','prime','drum',-10);s('b3','with','dig',-14,-.1);s('b3','three','drum',-12);s('b3','three','dig',-14,.35);s('b3','thousand','drum',-10)
s('b4b','people','dig',-15);s('b4b','people','dig',-15,.55);s('b4b','built','dig',-15,.4);s('b5','fifty','whoosh',-18);s('b5','longer','whoosh',-18);s('b6','two','drum',-12);s('b7','','drip',-16,.5);s('b8','three','drum',-11);s('b8c','forget','dig',-10,-.1);s('b8c','look','sweep',-17,-.4)
s('c1','2002','sweep',-18);s('c1','scanned','sweep',-19);s('c1','just','sweep',-20);s('c2','something','riser',-20,-.8);s('c3','','boom',-8,-.1);s('c3','building','shimmer',-20)
for i in range(9): s('c4','nine','drum',-19+i*.8,-.25+i*.165)
s('c6','buried','crumble',-12,-.4);s('c6','buried','stone',-14,-.2);s('c7','why','boom',-11,-.1);s('c7b','','pen',-20,.2,2);s('c7b','people','pen',-16,-.05,.6);s('c8','soul','shimmer',-15,-.3);s('c9','under','whoosh',-15,-.2)
s('d1','','drip',-13,.2);s('d1','should','drip',-13);s('d1','water','water',-19,-.8,2);s('d2','','lamp',-22);s('d2','wrote','pen',-16,-.2,3);s('d3','three','drip',-12);s('d3','layers','drip',-12);s('d3','water','drip',-12)
s('d4','','river',-22,-.2,4.6);s('d5','','river',-26,0,3);s('d5','raised','stone',-13);s('d5','moved','drum',-24);s('d5','','steps',-27,.2,5);s('d5','wall','stone',-15,.4);s('d6','','water',-25,0,4.4);s('d6','dug','dig',-19,-.2);s('d6','ditch','dig',-20,.1);s('d6','packed','stone',-16,-.1);s('d8','dig','dig',-10,-.1);s('d8','new','dig',-10,.1);s('d8','right','dig',-11);s('d8','through','dig',-11,.1);s('d8','water','water',-12,-.1,2);s('d9','drown','river',-17,.4,3.4);s('d10','real','shimmer',-19,-.1)
s('e1','','drip',-18,.8);s('e2','','paper',-18,-.2);s('e2','never','drum',-9,-.1);s('e3b','','fire',-18,-.2,2.6);s('e3b','nobody','breath',-14,-.2);s('e4','his','plate',-16,.3);s('e5','','flies',-22,.4,3.2);s('e6','','flies',-20,-.1,4.4);s('e5','','steps',-22,-.1,3.4);s('e6','','steps',-22,-.1,3.6);s('e8','','steps',-24,0,2);s('e9','closed','stone',-10,-.5);s('e9','door','slam',-13,.32)
s('e10','let','stone',-13,-.2,1.6);s('e10','fall','slam',-3,.36);s('e10','fall','boom',-6,.36);s('e10','fall','crumble',-17,.5);s('e12','','pen',-18,-.2,2.6);s('e13','built','steps',-20,-1.9,2)
s('f1','','heart',-11,-.2,1.5);s('f2','shoot','twang',-11);s('f3','thread','ping',-24);s('f3','they','twang',-6,-.02);s('f3','they','twang',-9,.1);s('f3','shoot','twang',-11,.02);s('f3','long','paper',-20,-.3);s('f4','army','crumble',-14,-.4);s('f4','crossbows','drum',-11)
for i in range(6): s('f4','more','tin',-25,.1+i*.24)
s('f5','fit','bolt',-15,.2);s('f5','lock','latch',-10,.12);s('f7','','heart',-15,-.2,3.0);s('f8','wood','handle',-17);s('f8','string','twang',-16);s('f9','rotted','crumble',-12,-.4);s('f12','step','heart',-10,-1.2,1.3);s('f12','step','steps',-9,.05,.5);s('f14','deep','breath',-9,-.5);s('f14','mistake','riser',-15,-1.6);s('f14','mistake','boom',-8,.1)
s('g1','','shimmer',-17,-.2);s('g1','moves','river',-24,-.4,2);s('g2','','fire',-29,0,3);s('g2','liquid','shimmer',-20);s('g2','machine','stone',-18,-.8);s('g3','forever','shimmer',-17,-.3);s('g4','killed','boom',-8);s('g5','','paper',-17,-.1);s('g5b','tested','glass',-24);s('g5b','soil','shimmer',-22);s('g5c','mercury','sizzle',-22);s('g6','laser','sweep',-13,-.2);s('g6','normal','riser',-20,-1.2)
s('g7','','hum',-24,0,3);s('g7','leaking','sizzle',-18,-.2);s('g8','','breath',-14,.2);s('g8','poison','heart',-11,-.3,1.8);s('g9','','plate',-24,.15);s('g9','good','shimmer',-17);s('g9','never','latch',-14);s('g10','everything','shimmer',-18)
s('g11','hold','breath',-14,-.2);s('g11','cross','steps',-12,.3,.45);s('g11','stone','steps',-12,.3,.45);s('g11','stone','steps',-12,.3,.45,n=1);s('g11','danger','heart',-12,0,2)
s('h3','painted','shimmer',-18,-.3);s('h4','air','wind',-17,-.9,2.4);s('h4','minutes','crumble',-13,-.1);s('h4','paint','crumble',-10,.1);s('h5','gone','plate',-20);s('h5','coffee','receiver',-18);s('h6','behind','whoosh',-20,-.3);s('h6','silk','shimmer',-19);s('h7','fall','crumble',-10,-.7);s('h7','apart','wind',-20,-.4,2)
s('h8b','dangerous','heart',-13,-.3,2);s('h9','breath','breath',-12,.1);s('h9','light','lamp',-10);s('h10','','stone',-13,-.1);s('h10','last','whoosh',-13,-.5);s('h10','last','boom',-9,.1);s('h11b','somebody','boom',-9,-.2)
s('i1','','wind',-20,-.2,3.4);s('i2','','field',-26,0,5);s('i4','yes','plate',-9,-.05);s('i4','yes','drum',-12,-.03);s('i5','dig','dig',-17);s('i5','for','dig',-17,.3);s('i5b','stone','stone',-17,-.6);s('i5b','locked','stone',-17);s('i6','','whoosh',-18,-.2);s('i7','three','shimmer',-17);s('i8','die','crumble',-13,.2);s('i8','knows','crumble',-16)
s('i9','','drip',-15,.3);s('i9','ends','drip',-16);s('i9','room','drip',-16);s('i9','leaks','drip',-15,.25);s('i9','falls','crumble',-15);s('i13','','chair',-19,.5);s('i13b','next','pen',-14,.1,.7);s('i13b','never','drum',-10);s('i14','rule','plate',-15)
for a in('no','opening',"emperors'"): s('i14',a,'drum',-13)
s('i10','about','fire',-24,0,6.4);s('i10','stormed','crash',-15);s('i10','young','drum',-12);s('i11','','fire',-10,-.2,3.8);s('i12','door','stone',-14,-.6);s('i12','door','slam',-14,.6)
for a in('clay','water','poison'): s('i15',a,'drum',-15,.15)
s('i15','promise','shimmer',-16);s('i17','ninth','stone',-13);s('i17','in','slam',-7,.35);s('z1','','boom',-11);s('z2','','shimmer',-18);s('z3','','drip',-15,.8);s('z3','moved','drip',-17,.4);s('z4','shut','stone',-15,-.6);s('z5','','wind',-22,-.2,5);s('z6','','boom',-8,-.12);s('z6','too','gong',-9,1.35)
M=lambda a,b,m,g,**q:dict(**{'from':a,'to':b,'m':m,'g':g},**q)
mus=[M(0,'Door one','deep',-33,d=0,e=-1.2),M('Door one','Somebody came here','dark',-35,d=-.5),M('Somebody came here','Archaeologists call','drums',-29),M('Archaeologists call','And old books say he','dark',-36),M('And old books say he','Look at what','drums',-30),M('Look at what','Door three','deep',-34,e=-1.0),
 M('Door three','Door four','still',-32,d=-.5,e=-1),M('Door four','Door five','deep',-34,d=-.5,e=-1),M('Door five','When the treasure','dark',-35,d=-.5),M('When the treasure','Nobody knows if','still',-31),M('Nobody knows if','Probably.','dark',-34,e=-.1,fo=.4),
 M('Door seven','It sounds like a fairy','still',-31,d=-.5),M('It sounds like a fairy',"But here's the",'dark',-35),M("But here's the",'Door eight','deep',-33,e=-1),M('Door eight','Somebody did','dark',-34,d=-.5,e=-.3,fo=.3),
 M('Door nine','They dig for','still',-32,d=-.8),M('They dig for','And then it starts','deep',-32),M('And then it starts','And Wanli?','still',-31),M('About ten years','He had been safe','drums',-28,fo=.8),M('That rule still','So, as far as anybody knows','still',-32),M('So, as far as anybody knows','end','deep',-31,d=-.3)]
# added for the final pictures (26 December 2026)
s('o2','','whoosh',-23,.85);s('o2','','whoosh',-23,1.85);s('o3','nobody','glove',-15,.1);s('o7','stops','breath',-15,.5);s('d10','digging','dig',-12,-.1);s('e2','came','lamp',-13,.35);s('e3','','fire',-27,0,4)
s('h11','','heart',-14,.2,2.6);s('i3','','paper',-17,.3);s('i3','others','chair',-13,-.1);s('b6','searched','dig',-14,-.1);s('b6','old','dig',-15,.1);s('b7','','breath',-15,.1)
s('d4','mountain','boom',-17,.05);s('d4','rain','boom',-19,-.05);s('f3','for','whoosh',-19,.1);s('h8','now','stone',-14,.35);s('h8','now','slam',-15,.95)
json.dump(dict(sfx=X,music=mus),open('sound.json','w'),ensure_ascii=False,indent=0);print(len(X),'sounds',len(mus),'music')
