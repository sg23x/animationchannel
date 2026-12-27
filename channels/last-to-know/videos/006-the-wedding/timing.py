"""when every shot begins. a shot = the pause before its line + the line. writes timeline3d.json"""
import json,os;R=os.path.dirname(os.path.abspath(__file__));L=json.load(open(R+'/script.json'))['lines'];D=json.load(open(R+'/durations.json'));t=0;o=[]
X={1:.9,8:.5,13:1.2,17:1.0,31:.5,45:.6,56:.4,66:.6,70:1.2,76:.8,80:1.0,86:.6,90:.8,93:2.2};X61=.3                                     # rest after a line where the picture needs it
for l in L:
    g=l['gap'];d=D[str(l['id'])];e=X.get(l['id'],.12);f0=round(t*24);n=max(round((t+g+d+e)*24)-f0,20);o.append(dict(id=l['id'],shot=l['shot'],f0=f0,n=n,say=round(f0/24+(g if l['id']>1 else .75),3),dur=d,speaker=l['speaker'],text=l['say']));t=(f0+n)/24+(.75 if l['id']==1 else 0)
    if l['id']==1: o[-1]['n']+=18
json.dump(o,open(R+'/timeline3d.json','w'),indent=0);print(round(t/60,2),'min',round(t*24),'pictures');print([(x['id'],x['n']) for x in o])
