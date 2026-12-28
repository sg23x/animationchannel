"""The sounds after "there are unnecessary sounds (like the one at 4:13)" (29 December 2026, 1:50 am).
Only what the viewer SEES making a noise, and only when it matters: weather, water, people, a door, a bell. One sound a picture at most. No ticks, no dings, no creaks, no swishes for moving hands. python3 mk_sound3.py"""
import json,os,re
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
X='''water 5a .25 -11|gasp 6a 0 -15|poof 108c 0 -14
rain 15b 0 -15|rain 16a 0 -16|bigthud 118a .85 -13
cheer 23a 0 -15|cheer 24a 0 -21|wind 26a 0 -20|cheer 27a 0 -17|bigthud 28b 0 -17|paper 129b .1 -12|cheer 129c 0 -16
flood 34b 0 -14|oars 37a .3 -18|bell 37a .1 -16|crowd 38a 0 -15|paper 39b .1 -13
wind 51a 0 -14|flood 51b 0 -17|wind 51c 0 -16|wind 52a 0 -16|wind 156b 0 -14|poof 157b .1 -10|growl 56a .3 -14
boom 57a .35 -8|rain 57a 0 -15|rain 57b 0 -16|wind 58a 0 -15|boom 58a 2.4 -10|wind 59a 0 -18|whoosh 59b .1 -13|wind 60a 0 -14|wind 61a 0 -16|wind 62a 0 -15|flood 62b 0 -16|growl 63a 0 -13|wind 64a 0 -20|wind 65a 0 -21
bigthud 67a .5 -9|clack 68a .5 -15|birds 69b 0 -18
paper 71b 1.0 -15|bell 82b 0 -18|clap 85b 0 -14|cheer 85b .1 -15|water 88a 0 -15'''
have={re.sub(r'^(toon|sfx|music)_|\.mp3$','',f) for f in os.listdir('/home/claude/animationchannel/library/sounds')}
T={q['id']:q['t1']-q['t0'] for q in json.load(open(V+'timeline.json'))};S=[];bad=set()
for q in re.split(r'[|\n]',X):
    n,i,a,d=q.split()
    if n not in have: bad.add(n);continue
    if i not in T: bad.add(i);continue
    if float(a)>T[i]+.3: bad.add(f'{n} {i} {a} after its picture ({T[i]:.1f})')
    S.append([n,i,float(a),float(d)])
print(len(S),'sounds, wrong:',bad)
# long calm pieces of music instead of 17 short ones; silence before the click and before the last line
M=[["toon_bounce","1a","18c",-32],["toon_bounce","19a","28b",-32],["toon_tiptoe","29a","39b",-32],["toon_heart","40a","50b",-33],["toon_bounce","51a","56a",-32],["toon_clock","57a","63a",-32],["toon_heart","64a","66b",-34],["toon_heart","69a","70b",-33],["toon_bounce","72a","81a",-32],["toon_heart","82a","86c",-33],["toon_bounce","87a","90b",-33]]
json.dump({"start":0.1,"tail":1.4,"sfx":S,"music":M},open(V+'sound.json','w'))
