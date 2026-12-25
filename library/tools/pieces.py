"""Draws only a few shots again, with subtitles, as small films: python3 library/tools/pieces.py VIDEO s26b s104a
Leaves /tmp/piece_SHOT.mp4 and prints the first picture and the one after the last. How to put them into the film: skill render."""
import sys,base64,functools,http.server,threading,subprocess,json
from playwright.sync_api import sync_playwright
import os,glob
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));vid=os.path.basename(glob.glob(f'{R}/videos/{sys.argv[1]}*')[0]);T=json.load(open(f'{R}/videos/{vid}/timeline.json'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page();pg.goto(f'http://127.0.0.1:{srv.server_port}/library/video.html?v={vid}');pg.wait_for_function('window.ok',timeout=90000)
    for sid in sys.argv[2:]:
        q=[x for x in T if x['id']==sid][0];i,e=round(q['t0']*24),round(q['t1']*24)
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','10','-preset','fast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'/tmp/piece_{sid}.mp4'],stdin=subprocess.PIPE)
        for f in range(i,e): ff.stdin.write(base64.b64decode(pg.evaluate('t=>shot(t)',f/24+1e-4).split(',')[1]))
        ff.stdin.close();print(sid,i,e,e-i,ff.wait())
    b.close()
