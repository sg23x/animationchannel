#!/usr/bin/env python3
"""Pictures and films of the cartoon look (Last to Know since ltk-008). VIDEO = ltk-008
python3 library/toon/film.py VIDEO sheet OUT.jpg [ID ID@.5 …] [w=480 c=4 u=.15,.55,.92]   contact sheet: chosen shots (or all) at the moments u
python3 library/toon/film.py VIDEO strip OUT.jpg ID [n=12 w=320 c=6]                      one shot as a strip of n pictures
python3 library/toon/film.py VIDEO film DIR OUT.mp4 AUDIO.m4a                            the whole film, shot by shot, two workers, 60 pictures a second from ltk-009 on (fps=30 with cards=1: the quick rough film). Start again: goes on where it stopped. cards=1: the ROUGH film, a plain card where a picture is not drawn yet
python3 library/toon/film.py VIDEO redo DIR 12a 12b …                                   after a repair: throws away the drawn pieces of these pictures, then start "film" again. A tall film is quick: draw it again into a new folder
python3 library/toon/film.py VIDEO tall DIR OUT.mp4 AUDIO.m4a set=shorts_full [ig=1]      the tall film out of set/p1.json"""
import sys,os,json,base64,threading,http.server,functools,subprocess,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,R+'/library/tools');import where
def serve():
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
    S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=S.serve_forever,daemon=True).start();return S.server_port
def page(p,vid,q=''):
    b=p.chromium.launch(executable_path=where.chrome(),args=['--no-sandbox','--disable-background-networking','--disable-component-update','--disable-sync','--no-first-run']);g=b.new_page();bad=[]
    g.on('pageerror',lambda e:bad.append(str(e)[:400]));g.on('console',lambda m:bad.append(m.text[:400]) if m.type=='error' and '404' not in m.text else None)
    g.goto(f'http://127.0.0.1:{serve()}/library/toon/page.html?v={vid}{q}')
    try: g.wait_for_function('window.ok',timeout=60000)
    except Exception: sys.exit('STOP, the page did not start: '+' | '.join(bad[:4]))
    return b,g,bad
if __name__=='__main__':
    if len(sys.argv)<4: sys.exit(__doc__)
    a=[x for x in sys.argv[1:] if '=' not in x or '/' in x.split('=')[0]];O=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x and '/' not in x.split('=')[0]);d=where.find(a[0]);vid=where.rel(d);mode=a[1];FPS=int(O.get('fps',60 if where.since(d,'fps60') and not O.get('cards') else 30 if where.since(d,'fps60') else 24))
    if mode=='redo':
        T=json.load(open(d+'/timeline.json'));I=[q['id'] for q in T];L=a[3:];gone=[x for x in L if x not in I]
        if gone: sys.exit('STOP: no picture '+', '.join(gone))
        if I[-2] in L: L.append('close')   # the closing frame shows the last picture
        n=0
        for q in T:
            f=f"{a[2]}/{round(q['t0']*FPS):06d}.mp4"
            if q['id'] in L and os.path.exists(f): os.remove(f);n+=1
        print(n,'pieces thrown away. Now guard, then "film" again');sys.exit()
    from playwright.sync_api import sync_playwright
    if mode in('sheet','strip'):
        import cv2,numpy as np
        dec=lambda s:cv2.imdecode(np.frombuffer(base64.b64decode(s.split(',')[1]),np.uint8),1);T=O.get('set')
        with sync_playwright() as p:
            b,g,bad=page(p,vid,f'&tall={T}' if T else '');w=int(O.get('w',480 if mode=='sheet' else 320));c=int(O.get('c',4 if mode=='sheet' else 6));I=[]
            if T: E=g.evaluate('plan()')['end'];n=int(O.get('n',24));L=[(f'{E*(i+.5)/n:.1f}',f'shot({E*(i+.5)/n})') for i in range(n)] if len(a)<4 else [(x,f'shot({x})') for x in a[3:]]
            elif mode=='strip': n=int(O.get('n',12));L=[(f'{a[3]} {i+1}',f'still("{a[3]}",{(i+.02)/max(1,n-1) if n>1 else .5})') for i in range(n)]
            else:
                U=[float(x) for x in O.get('u','.15,.55,.92').split(',')];ids=a[3:] or [i for i in g.evaluate('TL') if i!='close'];L=[]
                for x in ids: i,_,u=x.partition('@');L+=[(f'{i}@{v:g}',f'still("{i}",{v})') for v in ([float(u)] if u else U)]
            for n,q in L:
                try: im=dec(g.evaluate(q))
                except Exception as e: print('ERR picture',n,':',str(e).split('\n')[0][:300],'| the file:',next((x.strip()[:160] for x in str(e).split('\n') if '/scenes/' in x),'library'));bad.append(n);continue
                im=cv2.resize(im,(w,int(im.shape[0]*w/im.shape[1])),interpolation=cv2.INTER_AREA);H=im.shape[0];cv2.rectangle(im,(0,H-21),(9+9*len(n),H),(0,0,0),-1);cv2.putText(im,n,(4,H-6),0,.5,(255,255,255),1,cv2.LINE_AA);I.append(im)
            while len(I)%c: I.append(I[-1]*0+40)
            cv2.imwrite(a[2],np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,86]);print(len(L),'pictures',a[2]);[print('ERR',x) for x in bad[:6]];b.close()
        sys.exit(1 if bad else 0)
    D,out=a[2],a[3];wk=O.get('worker');os.makedirs(D,exist_ok=True);S=O.get('set');ig=int(O.get('ig',0))
    if mode=='film':
        T=json.load(open(d+'/timeline.json'));L=[(round(q['t0']*FPS),round(q['t1']*FPS),q['id']) for q in T]
    else:
        P=json.load(open(f'{d}/{S}/p1.json'));C=sorted({round(s['p0']*FPS) for s in P['shots']}|{round(P['card']*FPS),round(P['end']*FPS)});L=[(x,y,'p') for x,y in zip(C,C[1:])]
    if wk is None:
        import guard
        r=guard.state(d,int(O.get('cards',0)))
        if r: sys.exit('STOP: '+r)
        for f in glob.glob(D+'/*.lock')+glob.glob(D+'/*.t.mp4'): os.remove(f)
        for k in range(3):
            [p.wait() for p in [subprocess.Popen([sys.executable,__file__]+sys.argv[1:]+[f'worker={i}']) for i in range(2)]];miss=[i for i,_,_ in L if not os.path.exists(f'{D}/{i:06d}.mp4')]
            if not miss: break
            for f in glob.glob(D+'/*.lock'): os.remove(f)
        if miss: sys.exit(f'STOP: {len(miss)} pieces missing')
        open(D+'/list.txt','w').write(''.join(f"file '{i:06d}.mp4'\n" for i,_,_ in L));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',D+'/list.txt','-i',a[4],'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',out],check=True)
        n=subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip().strip(',');print('FILM DONE' if int(n)==L[-1][1] else 'BAD: frames',out,n,'of',L[-1][1],flush=True);sys.exit()
    with sync_playwright() as p:
        b,g,bad=page(p,vid,f'&tall={S}' if S else '')
        for i,e,s in (L if wk=='0' else L[::-1]):
            k=f'{D}/{i:06d}'
            if os.path.exists(k+'.mp4'): continue
            try: os.close(os.open(k+'.lock',os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
            ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-g',str(FPS*2),'-bf','0','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','24000',k+'.t.mp4'],stdin=subprocess.PIPE)
            for f in range(i,e): ff.stdin.write(base64.b64decode(g.evaluate(f'shot({f/FPS+1e-4},{ig})').split(',')[1]))
            ff.stdin.close();assert ff.wait()==0
            if bad: print('PAGE ERROR',s,bad[:3],flush=True);sys.exit(1)
            os.rename(k+'.t.mp4',k+'.mp4');os.remove(k+'.lock')
        b.close()
