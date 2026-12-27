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
s('o1','','hum',-24,-.9,4);s('o1','still','firedoor',-13,-.75);s('o2','','drip',-21,.8);s('o2','','plate',-22,.2);s('o3','leaves','latch',-14,.5);s('o4','','boom',-3,.05,end=1);s('o4','','crash',-10,.10,end=1);s('o5','','steps',-20,-.6,4);s('o5','','wind',-22,-.5,6)
for i in range(9): s('o6','nine','drum',-20 if i<8 else -11,-.05+i*.16)
s('o7','','paper',-14,-.45);s('o8','','clock',-17,-.2,5);s('o9','','sub',-18,-.4,5);s('o10','','lamp',-9,-.35)
# 1, 2
s('a1','','wind',-19,-.3,5);s('a2','buses','idle',-18,-.5,4);s('a3','','idle',-20,-.2,4);s('a4','','tires',-23,0,3);s('a5','','wind',-19,-.4,4);s('a6','reactor','boom',-12,.0,end=1)
s('b1','','whoosh',-19,.3);s('b2','','wind',-21,-.2,4);s('b2','rolled','stone',-19,-.3);s('b3','built','boom',-14,.1,n=1);s('b4','lets','firedoor',-15,-.1);s('b4','shut','slam',-3,.30);s('b6','','wind',-27,.2,1.6);s('b6','footsteps','steps',-12,-.2,2.4)
# 3
s('c1','','lamp',-11,-.3);s('c1','','steps',-15,.6,3);s('c2','','drip',-19,.9);s('c3','','steps',-16,-.2,3);s('c4','','steps',-16,-.5,1.2);s('c4','waits','drip',-19,.5);s('c5','','drip',-14,.1);s('c5','flooded','water',-19,-.6,3);s('c6','explode','boom',-15,.0);s('c7','','water',-15,-.1,3.4);s('c7','water','handle',-13,-.4);s('c8','heard','river',-15,.2,3.4);s('c9','died','boom',-15,.1);s('c9','lived','wind',-20,-.4,3);s('c11','','meter1',-17,-.5)
# 4
s('d1','','drip',-20,.3);s('d2','','steps',-19,0,4);s('d3','','meter2',-12,-.5,2.4);s('d3','stopped','drum',-14);s('d4','','steps',-16,-.1,3);s('d4','until','meter3',-12,-.2,2.6);s('d5','','plate',-18,-.3);s('d5','scratched','clock',-22,-1,4);s('d5','peeling','heart',-12,-.2,2.4);s('d6','','meter1',-11,-.7,3);s('d7','','meter1',-16,-.2,2.6);s('d7','','heart',-15,.2,2.4)
# 5
s('e1','','steps',-16,.2,3);s('e2','','drip',-20,1);s('e3','','wind',-23,0,4);s('e5','meters','tin',-14,-.1);s('e5','gate','tin',-16,0);s('e6','','steps',-19,-.2,2.4);s('e7','','wind',-20,-.4,4);s('e7b','ninety','boom',-14,-.05);s('e8','','steps',-18,-.3,3.4);s('e9','','meter1',-13,-.6,3.4);s('e10','','steps',-16,-.5,1.2);s('e10','waits','drip',-19,.4);s('e11','wall','glove',-13,.2)
# 6
s('f1','reactor','boom',-15,.0);s('f2','drilled','drill',-18,-.3,3.6);s('f3','','drill',-12,-1.0,1.8);s('f3','','crumble',-10,.02,end=1);s('f3','','boom',-10,.05,end=1);s('f4','eye','breath',-14,-.2);s('f7','','sub',-16,-.3,4);s('f9','','boom',-14,-.05);s('f9','feet','sub',-14,-.4,4)
# 7
s('g1','','steps',-15,-.3,3);s('g2','','sub',-15,-.3,4);s('g3','melted','sizzle',-14);s('g3','','fire',-20,0,5);s('g3','lava','river',-20,-.5,2);s('g5','','steps',-19,-.4,1.6);s('g5','','meter2',-17,.2,4);s('g6','burn','sizzle',-20,-.2);s('g7','','heart',-14,-.2,2.2);s('g8','','steps',-16,-.4,1.2);s('g8','lifts','lamp',-12,.5)
s('g9','','shimmer',-21,-2.4);s('g9','','meter2',-20,-3.2,5);s('g10','elephants','boom',-9,-.05);s('g11','','paper',-20,.2);s('g11','','meter3',-19,-.3,5)
# 8: the meter under all of it
s('h1','','meter2',-24,-.2,5);s('h2','','stone',-21,-.2);s('h2','drill','drill',-14,-.1,2.4);s('h3','','steps',-19,-.3,2.4);s('h3','rifle','bolt',-10,.1);s('h4','ears','breath',-13,.0);s('h5','','shot',-1,-2.05);s('h5','piece','tin',-15,.0);s('h6','','crumble',-15,-.1);s('h6','','meter2',-22,0,5);s('h6','breathe','breath',-12,-.1)
s('h7','','sub',-19,-.4,3);s('h8','','paper',-14,-.35);s('h9','','meter1',-20,0,4);s('h10','','steps',-18,-.2,4);s('h11','','clock',-15,.2,3.4);s('h11','selfie','latch',-8,.75);s('h13','','steps',-19,-.2,4);s('h15','never','drum',-13,.0);s('h16','','wind',-20,-.1,4)
# 9
s('i1','','steps',-15,-4.3,1.2);s('i1','','meter2',-13,-3.0,4);s('i1','','drip',-20,-1.4);s('i2','','lamp',-14,.9);s('i4','','sub',-17,-.6,5);s('i6','','wind',-21,-.3,5);s('i7','','clock',-13,-.9,3);s('i8','','stone',-19,-.1);s('i9','','wind',-20,-.2,5);s('i9','drone','boom',-13,.1);s('i10','','wind',-22,-.2,4);s('i12','','wind',-20,-.4,5);s('i12','','meter1',-21,0,4)
# the end
s('z1','','wind',-22,-.5,4);s('z4','','hum',-31,-.6,6);s('z4','','clock',-25,-.8,6);s('z2','','knock2',-15,-.95);s('z6','','clock',-28,0,6);s('z8','','glove',-20,1.6);s('z9','','thump',-15,-.45);s('z10','','latch',-16,-.55);s('z11','','wind',-23,-2.0,9)
# music: the four pieces of all channels. None in the six silent seconds, at the stone, at the empty doorway and before the last line
M=lambda a,b,m,g,**q:dict(**{'from':a,'to':b,'m':m,'g':g},**q)
mus=[M(0,"You're going in. For",'dread',-36),M('First, a whole city','That was the last','unease',-36,d=-.4),M('You switch on your torch','For years, people said','dread',-36),M('In 1986, a colleague','And then your own','unease',-37),
 M('His name is Konstantin','When I went inside','dread',-37),M('Behind this wall was','And then the drill','unease',-36),M('You go down. Behind','One more doorway. Konstantin','dread',-35),M("You know this room",'He takes aim','confront',-37,d=.2),
 M('And the man in the photo','He came out, every','unease',-37),M('The plan is to take',"That's why nobody",'dread',-37),M('On his last evening','Ten years later, he','mother',-36,d=-.5,e=-1.0,fo=2.5)]
json.dump(dict(sfx=X,music=mus),open('sound.json','w'),ensure_ascii=False,indent=0);print(len(X),'sounds',len(mus),'music')
