#!/usr/bin/env python3
"""ONLY WHEN HIS MAC IS NOT CONNECTED (owner, 25 December 2026: "Always on mac if mac available. If not then proceed with cloud"). Draws a long film of the NEW look in the cloud, scene by scene, about 20 minutes, then adds the sound. Start again: it goes on where it stopped.
python3 library/tools/cloud_film.py VIDEO DIR OUT.mp4 "why not the Mac" """
import sys,os,base64,functools,http.server,threading,subprocess,json,glob,time
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if len(sys.argv)<5 or len(sys.argv[4].strip())<2: sys.exit('STOP: say why the Mac cannot do it')
v,D,out,yes=sys.argv[1:5];w=sys.argv[5] if len(sys.argv)>5 else None;os.makedirs(D,exist_ok=True);P0=glob.glob(f'{R}/videos/{v}*')[0];vid=os.path.basename(P0)
T=json.load(open(P0+'/timeline.json'));L=[(round(q['t0']*24),round(q['t1']*24),q['id']) for q in T]
if w is None:
    g=subprocess.run([sys.executable,R+'/library/tools/guard.py',v,'ok?'],capture_output=True,text=True);print((g.stdout+g.stderr).strip()[-300:])
    if g.returncode: sys.exit('STOP: the guard has not passed this film')
    open(D+'/yes.txt','w').write(yes)
    for f in glob.glob(D+'/*.lock')+glob.glob(D+'/*.t.mp4'): os.remove(f)
    for r in range(3):
        [p.wait() for p in [subprocess.Popen([sys.executable,__file__,v,D,out,yes,str(i)]) for i in range(2)]];miss=[i for i,_,_ in L if not os.path.exists(f'{D}/{i:06d}.mp4')]
        if not miss: break
        for f in glob.glob(D+'/*.lock'): os.remove(f)
    if miss: sys.exit(f'STOP: {len(miss)} pieces missing')
    open(D+'/list.txt','w').write(''.join(f"file '{i:06d}.mp4'\n" for i,_,_ in L));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',D+'/list.txt','-i',P0+'/audio/mix.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',out],check=True)
    n=subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip().strip(',');print('FILM DONE' if int(n)==L[-1][1] else 'BAD: frames',out,n,'of',L[-1][1],flush=True);sys.exit()
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page();bad=[];pg.on('pageerror',lambda e:bad.append(str(e)[:300]));pg.on('console',lambda m:bad.append(m.text[:300]) if m.type=='error' and '404' not in m.text else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/library/video.html?v={vid}');pg.wait_for_function('window.ok',timeout=90000)
    for i,e,s in (L if w=='0' else L[::-1]):
        k=f'{D}/{i:06d}'
        if os.path.exists(k+'.mp4'): continue
        try: os.close(os.open(k+'.lock',os.O_CREAT|os.O_EXCL))
        except FileExistsError: continue
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-g','48','-bf','0','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','24000',k+'.t.mp4'],stdin=subprocess.PIPE)
        for f in range(i,e): ff.stdin.write(base64.b64decode(pg.evaluate('t=>shot(t)',f/24+1e-4).split(',')[1]))
        ff.stdin.close();assert ff.wait()==0
        if bad: print('PAGE ERROR',s,bad[:3],flush=True);sys.exit(1)
        os.rename(k+'.t.mp4',k+'.mp4');os.remove(k+'.lock')
    b.close()
