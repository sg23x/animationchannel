"""Texts for the final recording, one take a person (narrator in four blocks). Writes voice_takes.json: {take: {voice, who, ids, text}}. A direction is read by the model, not spoken. No whispers at all in this video. The first line of n1 is hook_short: the first words of the version under 3 minutes (id 0)."""
import json,os,sys,re
R=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,R+'/../../../../library/tools')
from voicename import text
J=json.load(open(R+'/script.json'));S=J['lines'];C=json.load(open(R+'/cast.json'))
D={ # by shot
'o1':'firmly','o4':'tense','o6':'slowly','o8':'cold','o9':'curious',
'card1':'calm','a3':'sad','a6':'slowly','card2':'calm','b3':'tense','b6':'slowly',
'card3':'calm','c1':'tense','c3':'slowly','c6':'tense','c9':'calm','c11':'slowly',
'card4':'calm','d1':'cold','d4':'tense','d5':'slowly','d5c':'gently','d7':'cold',
'card5':'calm','e2':'warmly','e5':'slyly','e7b':'slowly','e9':'tense','e11':'slowly',
'card6':'calm','f1':'curious','f3':'tense','f7':'slowly','card7':'calm','g1':'tense','g3':'slowly','g8':'tense','g10':'slowly',
'card8':'calm','h3':'dry, almost smiling','h4':'tense','h5':'dry, almost smiling','h7':'curious','h11':'dry, almost smiling','h15':'slowly',
'card9':'slowly','i1':'cold','i4':'slowly','i6':'calm','i7':'slowly','i9':'calm','i12':'slowly',
'z4':'gently','z7':'gently','z9':'slowly','z11':'slowly',
# Konstantin
'e4':'dry, amused','e8':'warm, proud','f5':'plain, slowly'}
YR={'1986':'nineteen eighty-six','1987':'nineteen eighty-seven','1996':'nineteen ninety-six','2012':'twenty twelve','26th':'twenty-sixth'}
say=text
T={}
def take(n,who,f):
    L=[l for l in S if (l['speaker'] or 'NARRATOR')==who and f(l)]
    T[n]=dict(voice=C[who]['eleven'],who=who,ids=[l['id'] for l in L],text='\n\n'.join((f"[{D[l['shot']]}] " if l['shot'] in D else '')+say(l) for l in L))
P={'o':1,'a':1,'b':1,'c':2,'d':2,'e':2,'f':3,'g':3,'h':3,'i':4,'z':4}
def part(l): return (1 if l['door']<=2 else 2 if l['door']<=5 else 3 if l['door']<=8 else 4)
for k in(1,2,3,4): take(f'n{k}','NARRATOR',lambda l:part(l)==k)
# recorded alone, later than the rest (n1 begins with an older version of it, cut off by hand in final_words.json when it is split again)
T['hook']=dict(voice=C['NARRATOR']['eleven'],who='NARRATOR',ids=['h1'],text='[firm, quick] '+J['hook_short']['say'])
take('konstantin','KONSTANTIN',lambda l:True)
json.dump(T,open(R+'/voice_takes.json','w'),ensure_ascii=False,indent=1)
for k,v in T.items(): print('=====',k,v['voice'],len(v['ids']),'lines',len(v['text']),'characters')
print(sum(len(v['text']) for v in T.values()))
if '-v' in sys.argv:
    for k,v in T.items(): print('=====',k);print(v['text'])
