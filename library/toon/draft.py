#!/usr/bin/env python3
"""Cartoon look: the free draft voice of the narrator, 0 ElevenLabs credits.  python3 library/toon/draft.py VIDEO [voice] [speed]
Reads script.json (id, say, voice hint "read" if the ear needs other letters), writes audio/draft/ID.wav, only lines that are new or changed (audio/draft/lines.json remembers). Voice: Kokoro in ~/freevoice, see library/tools/draft_voice.py."""
import sys,os,json,re
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path.insert(0,R+'/library/tools');import where
import soundfile as sf
from kokoro_onnx import Kokoro
d=where.find(sys.argv[1]);v=sys.argv[2] if len(sys.argv)>2 else 'am_puck';sp=float(sys.argv[3]) if len(sys.argv)>3 else 1.12;D=d+'/audio/draft';os.makedirs(D,exist_ok=True)
f=D+'/lines.json';old=json.load(open(f)) if os.path.exists(f) else {};M=os.path.expanduser('~/freevoice');k=None;tot=n=0
for l in json.load(open(d+'/script.json'))['lines']:
    t=re.sub(r'\b([A-Z]{3,})\b',lambda m:m[1].lower() if m[1] not in('NASA','FBI') else m[1],l.get('read') or l['say']);s=f'{v}|{sp}|{t}';i=str(l['id'])
    if old.get(i)==s and os.path.exists(f'{D}/{i}.wav'): continue
    k=k or Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');a,sr=k.create(t,voice=v,speed=sp,lang='en-us');sf.write(f'{D}/{i}.wav',a,sr);old[i]=s;tot+=len(a)/sr;n+=1;json.dump(old,open(f,'w'),indent=0,ensure_ascii=False)
print(f'draft voice: {n} lines new, {tot/60:.1f} min')
