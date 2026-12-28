#!/usr/bin/env python3
"""Counts whispers. Rule (owner, 25 December 2026): at most 2 whispered lines in a whole video, all people together, the narrator included.
python3 library/tools/whispers.py VIDEO          before recording: counts the directions in voice_takes.json and script.json. After recording: also hears every line in audio/final/
A whisper has no tone: the vocal cords do not swing. The share of loud moments with a tone is measured for each line, under 33 % is a whisper (video 2: real whispers 3 to 32 %, rough voices from 34 %, normal voices over 55 %). Ends with STOP when there are more than 2."""
import sys,os,json,glob,re,subprocess
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import where;from voicename import fname
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));d=where.find(sys.argv[1]);MAX=2;LIM=.33;DIR=where.channel(d).get('whispers',2);SR=16000
L=json.load(open(d+'/script.json'))['lines'];bad=[]
def tone(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32);n=640;h=160
    if len(x)<n*3: return 1.
    F=np.lib.stride_tricks.sliding_window_view(x,n)[::h];e=np.sqrt((F**2).mean(1));F=F[e>.25*np.percentile(e,95)];F=F-F.mean(1,keepdims=True);S=np.fft.rfft(F*np.hanning(n),2*n);a=np.fft.irfft(np.abs(S)**2)[:,:n];w=np.fft.irfft(np.abs(np.fft.rfft(np.hanning(n),2*n))**2)[:n];a=a/(a[:,:1]+1e-12)/(w/w[0]+1e-6)
    return float((a[:,SR//350:SR//65].max(1)>.55).mean())
t=[]
if os.path.exists(d+'/voice_takes.json'):
    for k,v in json.load(open(d+'/voice_takes.json')).items():
        for x in v['text'].split('\n\n'):
            if re.match(r'\s*\[[^\]]*(whisper|hush|under (his|her|my) breath)',x,re.I): t.append((v['who'],x.strip()[:80]))
else: t=[(l.get('speaker') or 'NARRATOR',l['say'][:80]) for l in L if re.search('whisper|hush',l.get('tag') or l.get('dir') or '',re.I)]
print(f'{len(t)} lines directed as a whisper, {DIR} allowed');[print('   ',*x) for x in t]
if len(t)>DIR: bad.append('directions')
if '-a' in sys.argv or glob.glob(d+'/audio/final/*'):
    C=json.load(open(d+'/cast.json'));M=[]
    for l in L:
        f=f'{d}/audio/final/{fname(l,C)}'
        if os.path.exists(f): M.append((tone(f),l))
    M.sort(key=lambda x:x[0]);W=[x for x in M if x[0]<LIM];print(f'{len(M)} recordings heard, {len(W)} of them sound like a whisper')
    for s,l in (M[:30] if '-a' in sys.argv else W): print(f"    {s*100:3.0f} % tone  {l['id']:3} {l.get('speaker') or 'NARRATOR':8} {l['say'][:70]}")
    if len(W)>MAX: bad.append('recordings')
sys.exit('STOP: too many whispers in the '+' and the '.join(bad)+'. Say them with a normal voice: slowly, tense, calm, cold.' if bad else None)
