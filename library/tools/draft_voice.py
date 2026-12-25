#!/usr/bin/env python3
"""Free draft voices for a video, 0 ElevenLabs credits. python3 library/tools/draft_voice.py VIDEO [ids...]
Reads script.json (speaker, say) and cast.json, writes one recording for every line into audio/draft/, skips what is there. About as fast as real time on two cores.
The voice model (Kokoro, 350 MB) is not in git: it is downloaded from GitHub to ~/freevoice the first time (seconds)."""
import sys,os,json,glob,re,subprocess
from voicename import text,fname
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));M=os.path.expanduser('~/freevoice');U='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
os.makedirs(M,exist_ok=True)
for f in('kokoro-v1.0.onnx','voices-v1.0.bin'):
    if not os.path.exists(f'{M}/{f}'): subprocess.run(['curl','-sfL','-o',f'{M}/{f}.part',U+f],check=True);os.rename(f'{M}/{f}.part',f'{M}/{f}')
try: from kokoro_onnx import Kokoro
except ImportError: subprocess.run([sys.executable,'-m','pip','install','-q','--break-system-packages','kokoro-onnx','soundfile'],check=True);from kokoro_onnx import Kokoro
import soundfile as sf
if len(sys.argv)<2: sys.exit(__doc__)
d=glob.glob(f'{R}/videos/{sys.argv[1]}*')[0];cast=json.load(open(d+'/cast.json'));k=Kokoro(f'{M}/kokoro-v1.0.onnx',f'{M}/voices-v1.0.bin');os.makedirs(d+'/audio/draft',exist_ok=True);tot=0
for l in json.load(open(d+'/script.json'))['lines']:
    if sys.argv[2:] and str(l['id']) not in sys.argv[2:]: continue
    c=cast[l.get('speaker') or 'NARRATOR'];o=f"{d}/audio/draft/{fname(l,cast)}"
    if os.path.exists(o): continue   # same words, same voice: never twice
    a,sr=k.create(text(l),voice=c['free'],speed=c.get('speed',1),lang='en-gb' if c['free'][0]=='b' else 'en-us');sf.write(o,a,sr);tot+=len(a)/sr   # b…: a British voice, needs British sounds
print('draft voice:',round(tot/60,1),'min of speech in',d+'/audio/draft')
