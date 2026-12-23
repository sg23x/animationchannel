# python3 library/tools/redo.py VIDEO SEG id id …  deletes the rendered pieces of those scenes, so `render.py work` draws them again
import os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import json
VID=sys.argv[1];sys.argv=sys.argv[1:]
T=json.load(open(f'{ROOT}/videos/{VID}/timeline.json'));S=sys.argv[1];n=0
for i in map(int,sys.argv[2:]):
    q=[q for q in T if q['id']==i][0];a,b=round(q['t0']*24),round(q['t1']*24)
    for f in os.listdir(S):
        if f.endswith('.mp4') and f[:6].isdigit() and a<=int(f[:6])<b: os.remove(S+'/'+f);n+=1
print('removed',n)
