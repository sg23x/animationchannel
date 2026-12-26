# writes sound.json from the words of the film. python3 make_sound.py   (after cut.py has written timeline.json once)
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)));TL={q['id']:q for q in json.load(open('timeline.json'))};S=json.load(open('script.json'))['lines'];LN={l['id']:l['say'] for l in S};X=[];k=lambda s:re.sub('[^a-z0-9]','',s.lower())
def word(sh,w,n=0):
    q=TL[sh];W=[x for s in q['subs'] for x in s['w']];m=[i for i,x in enumerate(W) if k(x['t'])==k(w)];assert m,(sh,w);i=m[min(n,len(m)-1)];c=0
    for id in q['lines']:
        L=len(LN[id].split())
        if i<c+L: return id,W[i]['s']-W[c]['s']
        c+=L
def s(sh,w,name,g=-12,d=0,len=None,n=0,end=0):
    if sh not in TL: print('no shot',sh);return
    id,o=word(sh,w,n) if w else (TL[sh]['lines'][0],0);e=dict(line=LN[id],s=name,g=g,d=round((0 if end else o)+d-.04,2));len and e.update(len=len);end and e.update({'from':'end'});X.append(e)
CARD=['one','two','three','four','five','six','seven','eight']
for i in range(1,9): s(f'card{i}','','gong',-10,-1.12);s(f'card{i}','','stone',-18,-.25)
s('card9','','boom',-9,-1.4);s('card9','','wind',-21,-1.3,4)
# opening
s('o1','','sub',-17,-.5,6);s('o1','nobody','boom',-14,-.1);s('o2','','drip',-20,.8);s('o4','','boom',-13,.0,end=1);s('o5','','clock',-21,-.3,4.5);s('o6','','hum',-29,-.2,4);s('o6','','clock',-25,0,4);s('o7','back','latch',-15,.5);s('o8','','wind',-20,-.3,5);s('o8','','boom',-11,.0,end=1);s('o9','','drill',-22,-.2,4.4);s('o10','','lamp',-9,-.25)
for i in range(9): s('o11','nine','drum',-20 if i<8 else -11,-.05+i*.16)
# 1, 2
s('a1','','wind',-19,-.3,5);s('a2','','field',-25,-.1,4);s('a3','buses','idle',-19,-.3,4);s('a4','','tires',-24,0,2.5);s('a5','','wind',-20,-.2,5);s('a5','','boom',-12,.0,end=1)
s('b1','','plate',-21,.3);s('b1','sarcophagus','stone',-19);s('b2','taller','whoosh',-18);s('b3','push','stone',-14,-.2);s('b4','keep','boom',-13);s('b5','shut','slam',-3,.35);s('b5','sky','wind',-26,.3,2)
# 3
s('c1','','steps',-15,-.2,3.4);s('c1','','drip',-19,1.2);s('c1','picture','steps',-17,.3,3);s('c2','','steps',-16,-.3,1.4);s('c2','waits','drip',-19,.5);s('c4','','drip',-14,.1);s('c4','flooded','water',-20,0,3);s('c5','three','water',-17,0,3);s('c6','','water',-16,-.2,3);s('c7','','handle',-13,-.5);s('c7','hear','river',-16,.2,3.4);s('c8','','boom',-14,.0,end=1);s('c9','walk','wind',-22,-.2,3)
s('c10','more','drum',-14);s('c11','','field',-25,0,3);s('c11b','','field',-26,0,4);s('c11b','car','keys',-18,.1);s('c12','','pen',-19,.6,2);s('c13','','clock',-23,1.8,3);s('c14','picks','receiver',-11);s('c14','calls','dial',-19,-.1,1.4);s('c15','','clock',-24,0,5)
s('c16','','hum',-24,-.3,4);s('c16b','','hum',-20,-.2,5);s('c17','','hum',-20,-.2,4);s('c17','dead','linedead',-5,.25);s('c17b','','boom',-2,.02,end=1);s('c17b','','crash',-9,.06,end=1);s('c18','','steps',-21,-.6,4);s('c18','','wind',-23,-.5,5);s('c19','','meter1',-15,-.6)
# 4
s('d1','','steps',-18,-.3,1.8);s('d2','','meter1',-22,.3);s('d3','','meter1',-13,-.2);s('d5','needle','meter2',-12,-.6,3);s('d5','end','meter3',-13,0,2);s('d6','','steps',-16,.3,3);s('d6','','meter1',-17,.4);s('d8','hatch','wind',-19,-.3,2.4);s('d9','needle','meter2',-11,-.7,1.3);s('d9','end','meter3',-9,-.1,3.6);s('d9','eleven','boom',-13);s('d10','supper','plate',-19);s('d10','','clock',-24,0,5);s('d10','peeling','heart',-13,-.2,2.4);s('d11','','meter1',-21,.2);s('d12','','heart',-14,0,2.8)
# 5
s('e3','','pen',-18,.2,2);s('e6','','tin',-17,.4);s('e7','checkpoint','tin',-15,-.6);s('e7','checkpoint','tin',-17,-.2);s('e8','','steps',-19,-.4,3.4);s('e9','','breath',-13,-.2);s('e9','mountains','stone',-19);s('e10','','plate',-20,.9);s('e10','','meter1',-22,-.4,1.2);s('e11','','steps',-16,-.3,1.4);s('e12','wall','glove',-13,.2);s('e12','exploded','boom',-13)
# 6
s('f2','','paper',-18);s('f3','helicopter','idle',-14,-.4,3);s('f4','','idle',-17,-.1,3);s('f5','','idle',-20,0,3);s('f6','drill','drill',-19,.5,4.2);s('f8','','drill',-13,-1.0,2.4);s('f8','breaks','crumble',-9,0);s('f8','breaks','boom',-9,.1);s('f9','look','lamp',-13,.5)
s('f14','further','whoosh',-18,-.1);s('f15','','steps',-15,.1,2.4)
# 7
s('g1','','steps',-16,-.3,3);s('g1','else','sub',-15,0,5);s('g2','','fire',-21,0,4);s('g2','melted','sizzle',-15);s('g3','','sizzle',-19);s('g3','concrete','crumble',-14);s('g4','','river',-19,0,4.6);s('g4','','stone',-15,.4);s('g5','','steps',-20,0,2.6);s('g5','roentgens','meter2',-15,-.4,3);s('g6','burn','sizzle',-22,-.2);s('g7','','heart',-15,0,2);s('g8','','steps',-16,-.3,1.4);s('g8','lifts','lamp',-13,.4)
s('g9','','shimmer',-22,-.6);s('g9','elephants','boom',-10,-.05);s('g11','camera','stone',-24);s('g13','','breath',-14,.4);s('g14','','clock',-17,.2,5)
# 8
s('h1','','stone',-22);s('h2','','drill',-13,-.3,2.4);s('h3','','steps',-19,.2,3);s('h3','rifle','bolt',-10,.1);s('h4b','','breath',-13,.4);s('h5','','shot',-1,.3,end=1);s('h6','chip','tin',-15,.15);s('h8','','latch',-12,-.4);s('h9','','meter1',-18,0);s('h11','','latch',-16,.3);s('h12','','clock',-14,.3,4);s('h13','','latch',-9,-.5);s('h15','glue','peel',-10,.6);s('h16','','crumble',-13,.8);s('h16','itself','crumble',-15,.1);s('h17','','wind',-20,0,4)
# 9
s('i1','','steps',-15,-1.0,1.2);s('i2','','wind',-23,-.3,5);s('i3','','pen',-19,.2,2);s('i5','','wind',-22,-.2,5);s('i6','','steps',-17,.2,2.2);s('i7','','wind',-22,-.4,4);s('i8','','wind',-18,-.3,5);s('i10','break','crumble',-12);s('i11','dust','crumble',-19);s('i14','war','boom',-13,-.1);s('i16','','drip',-18,1.0);s('i16','found','drip',-20,.7)
# the end
s('z1','','hum',-31,-.6,6);s('z1','','clock',-24,-.8,7);s('z4','back','latch',-14,.7);s('z6','','clock',-28,0,6);s('z8','','wind',-23,-1.6,7)
M=lambda a,b,m,g,**q:dict(**{'from':a,'to':b,'m':m,'g':g},**q)
mus=[M(0,'April 1986. Another','dark',-37),M('And when scientists','Door one','deep',-35,e=-1.2),M('You walk through','Say you get through','still',-36,d=-.4),
 M('May 1986, before','The world says','dark',-36),M('But there is one more','That night, the reactor','still',-35,d=-.3),M('1986. Two men go','It was more than','dark',-37),
 M('But the man in the white','Another doorway','deep',-36),M('There had been one','Summer 1988','dark',-36,e=-.8),M('You go down. Something',"1987. A young",'dark',-34),M("They call it the",'Back then, nobody knows','still',-35,d=.4),
 M('First, they send','You cover','dark',-37),M('Here is the picture','But look at the stone','deep',-35),M('You go on without','You came in after','still',-35),M('She asked him','In the end, they','still',-37,d=-.3,e=-1.2,fo=2.5)]
json.dump(dict(sfx=X,music=mus),open('sound.json','w'),ensure_ascii=False,indent=0);print(len(X),'sounds',len(mus),'music')
