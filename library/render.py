"""python3 render.py stills out.jpg VIDEO 12@.3 12@.9 …   (id@how far through, 0..1; env w=640 c=3)
python3 render.py film out.mp4 VIDEO t0 t1            (24 fps, silent)
python3 render.py work DIR VIDEO f0 f1            (fills DIR with small pieces of frames f0..f1; run two at once)
python3 render.py subs BAR.mp4 VIDEO                (the subtitle bar alone; lay it over the film at y 942)
python3 render.py join OUT.mp4 VIDEO DIR            (joins the pieces, checks none is missing)"""
import sys,base64,subprocess,os,time,http.server,threading,functools
from playwright.sync_api import sync_playwright
import cv2,numpy as np
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); mode,out,vid=sys.argv[1:4]
import json,glob,shutil
def pieces(f0=0,f1=10**9):
    C=[]
    for q in json.load(open(f'{ROOT}/videos/{vid}/timeline.json')):
        i,e=round(q['t0']*24),round(q['t1']*24)
        while i<e:
            n=min(e-i,-(-(e-i)//2) if 60<e-i<96 else 60)
            if f0<=i<f1: C.append((i,n,q['id']))
            i+=n
    return C
ENC=['-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
if mode=='join':
    d=sys.argv[4];C=pieces();miss=[c for c in C if not os.path.exists(f'{d}/{c[0]:06d}.mp4')]
    if miss: print('MISSING',len(miss),miss[:12]);sys.exit(1)
    bad=[]
    for i,n,s in C:
        r=subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'{d}/{i:06d}.mp4'],capture_output=True,text=True).stdout.strip().strip(',')
        if r!=str(n): bad.append((i,n,r,s))
    if bad: print('BAD',bad);sys.exit(1)
    open(d+'/list.txt','w').write(''.join(f"file '{os.path.abspath(d)}/{i:06d}.mp4'\n" for i,_,_ in C));subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',d+'/list.txt','-c','copy','-movflags','+faststart',out],check=True);print('joined',len(C),'pieces',sum(c[1] for c in C),'frames');sys.exit()
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page()
    pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:400])); pg.on('console',lambda m:print('LOG',m.text[:500]) if m.type=='error' and '404' not in m.text else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/library/video.html?v={vid}'); pg.wait_for_function('window.ok',timeout=90000)
    dec=lambda s:base64.b64decode(s.split(',')[1])
    if mode=='stills':
        w=int(os.environ.get('w',800)); full=os.environ.get('full'); ims=[]
        for a in sys.argv[4:]:
            i,u=a.split('@'); t0=time.time()
            try: im=cv2.imdecode(np.frombuffer(dec(pg.evaluate('([i,u])=>still(i,u)',[int(i),float(u)])),np.uint8),1)
            except Exception as e: print('ERR',a,str(e)[:300]); im=np.zeros((1080,1920,3),np.uint8)
            if not full: im=im[138:942]
            im=cv2.resize(im,(w,int(im.shape[0]*w/1920)),interpolation=cv2.INTER_AREA); cv2.rectangle(im,(0,0),(92,26),(0,0,0),-1); cv2.putText(im,a,(4,19),0,.55,(255,255,255),1,cv2.LINE_AA); ims.append(im); print(a,round(time.time()-t0,2),'s')
        c=int(os.environ.get('c',2 if len(ims)>1 else 1))
        while len(ims)%c: ims.append(ims[-1]*0)
        cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)]),[1,88])
    elif mode=='subs':   # the lower bar alone, 1920x138
        n=round(json.load(open(f'{ROOT}/videos/{vid}/timeline.json'))[-1]['t1']*24);ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','12','-preset','ultrafast',out],stdin=subprocess.PIPE)
        last=None
        for f in range(n): ff.stdin.write(dec(pg.evaluate('t=>bar(t)',f/24+1e-4)))
        ff.stdin.close();assert ff.wait()==0;print('subs',n,'frames')
    elif mode=='work':
        os.makedirs(out,exist_ok=True);tot=0;T=time.time()
        for i,n,sid in pieces(int(sys.argv[4]),int(sys.argv[5])):
            k=f'{out}/{i:06d}'
            if os.path.exists(k+'.mp4'): continue
            try: os.mkdir(k+'.lock')
            except FileExistsError: continue
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-']+ENC+[k+'.t.mp4'],stdin=subprocess.PIPE)
            for f in range(n): ff.stdin.write(dec(pg.evaluate('t=>shot(t)',(i+f)/24+1e-4)))
            ff.stdin.close();assert ff.wait()==0;os.replace(k+'.t.mp4',k+'.mp4');os.rmdir(k+'.lock');tot+=n;print(sid,i,n,round((time.time()-T)/tot,2),'s/frame',flush=True)
    else:
        t0,t1,fps=float(sys.argv[4]),float(sys.argv[5]),24; tmp=out.replace('.mp4','_t.mp4')
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(fps),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-g','48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE); a=time.time(); n=round((t1-t0)*fps)
        for f in range(n):
            ff.stdin.write(dec(pg.evaluate('t=>shot(t)',t0+f/fps)))
            if f%240==239: print(f+1,'/',n,round(time.time()-a),'s',flush=True)
        ff.stdin.close(); assert ff.wait()==0; os.replace(tmp,out); print(out,round(time.time()-a,1),'s',flush=True)
    b.close()
