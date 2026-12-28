#!/usr/bin/env python3
"""AFTER HIS NOTES: draw only what changed. Draws three moments of every shot new, compares them with the piece of the last film and copies the unchanged pieces into the new folder (24 instead of 43 minutes, 29 December 2026: "hurry up").
python3 library/toon/reuse.py VIDEO OLDDIR NEWDIR 0 & python3 library/toon/reuse.py VIDEO OLDDIR NEWDIR 1 ; wait      then guard, then film.py VIDEO film NEWDIR …
The times of the last film come from the last commit of timeline.json: commit after every film. A change that lasts only for a moment (a blink) is not seen: name such a shot with film.py redo."""
import sys,os,json,base64,io,subprocess,numpy as np,shutil,re
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path[:0]=[R+'/library/tools',R+'/library/toon'];import film,where
from playwright.sync_api import sync_playwright
d=where.find(sys.argv[1]);T=json.load(open(d+'/timeline.json'));O=json.loads(subprocess.run(['git','-C',R,'show','HEAD:'+where.rel(d).rstrip('/')+'/timeline.json'],capture_output=True,text=True).stdout or '[]')
A=os.path.expanduser(sys.argv[2]).rstrip('/')+'/';B=os.path.expanduser(sys.argv[3]).rstrip('/')+'/';os.makedirs(B,exist_ok=True);w=int(sys.argv[4])
o={q['id']:q for q in O};keep=[];new=[]
with sync_playwright() as p:
    b,g,bad=film.page(p,where.rel(d))
    for n,q in enumerate(T):
        if n%2!=w: continue
        i,e=round(q['t0']*60),round(q['t1']*60);f=f'{A}{i:06d}.mp4';same=q['id'] in o and round(o[q['id']]['t0']*60)==i and round(o[q['id']]['t1']*60)==e and os.path.exists(f) and q['id'] not in('close',)
        worst=0
        if same:
            for u in(.12,.5,.88):
                k=int((e-i-1)*u);im=np.asarray(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f'shot({(i+k)/60+1e-4},0)').split(',')[1]))).convert('RGB').resize((480,270),Image.BILINEAR)).astype(np.int16)
                r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'select=eq(n\\,{k}),scale=480:270:flags=bilinear','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
                D=np.abs(im-np.frombuffer(r,np.uint8).reshape(270,480,3).astype(np.int16)).mean(2);worst=max(worst,D.reshape(27,10,48,10).mean((1,3)).max())
                if worst>14: break
        (keep if same and worst<=14 else new).append((q['id'],round(float(worst),1)))
        if same and worst<=14: shutil.copy(f,f'{B}{i:06d}.mp4')
    b.close()
print('KEEP',len(keep),' '.join(f'{a}:{x}' for a,x in keep));print('NEW',len(new),' '.join(a for a,x in new))
