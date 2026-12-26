#!/usr/bin/env python3
"""WHEN HE IS NOT AT HIS MAC (owner, 27 December 2026: after his yes to the rough film nothing waits for him; the Mac is only the quicker way while he is there). Draws the Shorts film in the cloud, in pieces, about 35 minutes. Can be started again, it goes on where it stopped.
python3 library/tools/tall_cloud.py VIDEO DIR OUT.mp4 "why not the Mac" """
import sys,os,base64,functools,http.server,threading,subprocess,json,glob,time,where
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));v,D,out,yes=sys.argv[1:5];w=sys.argv[5] if len(sys.argv)>5 else None;os.makedirs(D,exist_ok=True);vid=where.rel(where.find(v))
if not yes.strip(): sys.exit('STOP: say why the Mac cannot do it')
if w is None:
    for f in glob.glob(D+'/*.lock')+glob.glob(D+'/*.t.mp4'): os.remove(f)
    for r in range(3):
        P=[subprocess.Popen([sys.executable,__file__,v,D,out,yes,str(i)]) for i in range(2)];[p.wait() for p in P];L=json.load(open(D+'/pieces.json'))
        if not L: sys.exit('STOP: nothing to draw, is SET=shorts_full missing?')
        miss=[i for i,n in L if not os.path.exists(f'{D}/{i:05d}.mp4')]
        if not miss: break
        for f in glob.glob(D+'/*.lock'): os.remove(f)
    if miss: sys.exit(f'STOP: {len(miss)} pieces missing')
    if not L: sys.exit('STOP: no plan found, is SET right?')
    open(D+'/list.txt','w').write(''.join(f"file '{i:05d}.mp4'\n" for i,_ in L));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',D+'/list.txt','-c','copy','-movflags','+faststart',out],check=True);print('FILM DONE',out,flush=True);sys.exit()
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page();pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:400],flush=True));pg.on('console',lambda m:print('LOG',m.text[:400],flush=True) if m.type=='error' and '404' not in m.text else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/library/tall.html?v={vid}&set={os.environ.get("SET","shorts")}');pg.wait_for_function('window.ok',timeout=90000);G=pg.evaluate('G()');C=sorted(set(G['cut'])|{0,G['n']});L=[]
    for a,e in zip(C,C[1:]):
        while a<e: n=min(e-a,48);L.append([a,n]);a+=n
    if w=='0': json.dump(L,open(D+'/pieces.json','w'))
    for i,n in (L if w=='0' else L[::-1]):
        k=f'{D}/{i:05d}'
        if os.path.exists(k+'.mp4'): continue
        try: os.close(os.open(k+'.lock',os.O_CREAT|os.O_EXCL))
        except FileExistsError: continue
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','veryfast','-g','48','-bf','0','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','24000',k+'.t.mp4'],stdin=subprocess.PIPE)
        for f in range(n): ff.stdin.write(base64.b64decode(pg.evaluate('i=>nth(i)',i+f).split(',')[1]))
        ff.stdin.close();assert ff.wait()==0;os.rename(k+'.t.mp4',k+'.mp4');os.remove(k+'.lock')
    b.close()
