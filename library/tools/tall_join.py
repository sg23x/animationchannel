#!/usr/bin/env python3
"""python3 library/tools/tall_join.py VIDEO FILM OUTDIR
FILM is the one silent file from the Render room (tall job): part 1, its last card for YouTube, its last card for Instagram, part 2 … This cuts it at those places without a new encode, adds the sound and writes
"Part 1 YouTube.mp4", "Part 1 Instagram.mp4" and so on."""
import sys,os,json,glob,subprocess,tempfile,shutil,where
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));v,film,out=sys.argv[1:4];D=where.find(v)+'/'+os.environ.get('SET','shorts');os.makedirs(out,exist_ok=True)
run=lambda *a:subprocess.run(a,check=True);probe=lambda f,*a:subprocess.run(['ffprobe','-v','error','-select_streams','v',*a,'-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',')
P=[json.load(open(f)) for f in sorted(glob.glob(D+'/p?.json'))];cut=[];n=0;USE=[]
for p in P:   # pieces of one part, and which of them make the YouTube and the Instagram file
    c,e=round(p['card']*24),round(p['end']*24);o=len(cut);q=p.get('cue')
    if q: a,b=(round(x*24) for x in q);L=(a,b-a,c-b,e-c,e-c,b-a);USE.append(([o,o+1,o+2,o+3],[o,o+5,o+2,o+4]))
    else: L=(c,e-c,e-c);USE.append(([o,o+1],[o,o+2]))
    for x in L: n+=x;cut.append(n)
have=int(probe(film,'-count_packets','-show_entries','stream=nb_read_packets'));assert have==n,f'STOP: the film has {have} frames, {n} are needed'
with tempfile.TemporaryDirectory() as t:
    run('ffmpeg','-v','error','-i',film,'-map','0:v','-c','copy','-f','segment','-segment_frames',','.join(map(str,cut[:-1])),'-reset_timestamps','1','-segment_format','mp4',t+'/%02d.mp4')
    S=sorted(glob.glob(t+'/*.mp4'));assert len(S)==len(cut),f'STOP: {len(S)} pieces instead of {len(cut)}: a cut is not on a key picture'
    for i,p in enumerate(P):
        for k,name in((0,'YouTube'),(1,'Instagram')):
            if os.environ.get('ONLY',name)!=name: continue   # ONLY=YouTube or ONLY=Instagram: just the file that is uploaded (teaser: YouTube, version under 3 minutes: Instagram)
            open(t+'/l.txt','w').write(''.join(f"file '{S[j]}'\n" for j in USE[i][k]));o=f"{out}/{'Part '+str(p['n']) if p['of']>1 else 'Teaser' if os.environ.get('SET')=='teaser' else 'Full story'} {name}.mp4"
            run('ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',t+'/l.txt','-i',f"{D}/p{p['n']}.wav",'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-t',f"{p['end']+.02:.4f}",'-movflags','+faststart',o)
            # small enough for the upload: YouTube about 16 Mbit, Instagram under 104,857,600 bytes. The check below hears and sees these files, not the ones before
            z=min(16000,int((100e6 if name=='Instagram' else 1e12)*8/p['end']/1000-200))
            if os.path.getsize(o)*8/p['end']/1000>z+300:
                q=['ffmpeg','-y','-v','error','-i',o];e=['-c:v','libx264','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-b:v',f'{z}k','-maxrate',f'{int(z*1.6)}k','-bufsize',f'{z*3}k','-g','48']
                if name=='YouTube': run(*q,'-c:v','libx264','-preset','fast','-b:v',f'{z}k','-maxrate',f'{int(z*1.6)}k','-bufsize',f'{z*3}k',*e[4:14],'-g','48','-map','0:v','-map','0:a','-c:a','copy','-movflags','+faststart',t+'/s.mp4')   # no size limit there: one pass, a third of the time
                else: run(*q,*e,'-pass','1','-passlogfile',t+'/pl','-an','-f','mp4','/dev/null');run(*q,*e,'-pass','2','-passlogfile',t+'/pl','-map','0:v','-map','0:a','-c:a','copy' if name=='YouTube' else 'aac',*([] if name=='YouTube' else ['-b:a','160k']),'-movflags','+faststart',t+'/s.mp4')
                shutil.move(t+'/s.mp4',o)
            if name=='Instagram': assert os.path.getsize(o)<104857600,'STOP: the Instagram file is too big'
            f=int(probe(o,'-count_packets','-show_entries','stream=nb_read_packets'));assert f==round(p['end']*24),(o,f);print(o,f,'frames',round(p['end'],1),'s',round(os.path.getsize(o)/1e6,1),'MB')
# HARD RULE (owner, 26 December 2026): no poor cut, no sound cut off. In a channel with the automatic check (channel.json, "short_check"; since 27 December 2026 only Nine Doors Deep): without this pass the files do not leave this machine.
F=[f"{out}/{'Part '+str(p['n']) if p['of']>1 else 'Teaser' if os.environ.get('SET')=='teaser' else 'Full story'} {n}.mp4" for p in P for n in('YouTube','Instagram')]
if where.since(D.split('/shorts')[0],'short_check') and subprocess.run([sys.executable,R+'/library/tools/short_check.py',v,*F],env={**os.environ,'SET':os.path.basename(D)}).returncode:
    for f in F: os.replace(f,f[:-4]+' FAULTY.mp4')
    sys.exit('STOP: the short version has faults, see above. The files are now named FAULTY. Fix, plan again, draw again.')
