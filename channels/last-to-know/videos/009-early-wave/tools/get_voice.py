"""From a saved status file of ElevenLabs: downloads the takes, 6 % quicker, writes final_words.json, cuts them into lines, adds the kept lines of the first story. python3 get_voice.py STATUS.json"""
import json,re,sys,os,subprocess,shutil,difflib
V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';R='/home/claude/animationchannel/';OLD='/root/work/st/audio_first/final/'
d=json.load(open(sys.argv[1]));S=json.load(open(V+'sounds.json'))['takes'];T=json.load(open(V+'voice_takes.json'));K={v['generation']:k for k,v in S.items()}
os.makedirs(V+'audio/raw',exist_ok=True);W={};nm=lambda w:re.sub(r"[^a-z0-9]","",w.lower())
print('all completed',d['all_completed'])
for m in d['media']:
    k=K[m['generation_id']]
    if k not in T: continue
    raw=V+f'audio/raw/final_{k}.mp3'
    if not os.path.exists(raw) or os.path.getsize(raw)<9000: subprocess.run(['curl','-s','-o',raw,m['url']],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-af','rubberband=tempo=1.06:pitchq=quality','-b:a','192k',V+f'audio/final_{k}.mp3'],check=True)
    ws=[w for w in m['words'] if w.get('type','word')=='word' and w['text'].strip()] if 'type' in m['words'][0] else [w for w in m['words'] if (w.get('text') or w.get('word','')).strip()]
    W[k]=[[ (w.get('text') or w.get('word')),round(w['start']/1.06,3),round(w['end']/1.06,3)] for w in ws]
    sc=re.sub(r"\[[^\]]*\]","",T[k]['text']).split(); hd=[]; z=0
    for w in W[k]:
        if w[0].startswith('['): z=1
        if not z: hd.append(w[0])
        if w[0].endswith(']'): z=0
    sm=difflib.SequenceMatcher(None,[nm(x) for x in sc],[nm(x) for x in hd]); print(k,len(sc),len(hd),[(sc[a:b],hd[x:y]) for o,a,b,x,y in sm.get_opcodes() if o!='equal'],m['duration_secs'])
json.dump(W,open(V+'final_words.json','w'),ensure_ascii=False)
