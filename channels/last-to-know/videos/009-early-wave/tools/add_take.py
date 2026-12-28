"""One more take into the finished voice: python3 add_take.py STATUS.json LETTER NODE CREDITS id id … (the ids in the order they are spoken). Keeps every other line."""
import json,sys,subprocess,os
R='/home/claude/animationchannel/';V=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';f,k,node,cr=sys.argv[1:5];ids=sys.argv[5:]
m=json.load(open(f))['media'][0]
s=json.load(open(V+'sounds.json'));s['takes'][k]={'node':node,'generation':m['generation_id']};s['credits']+=int(cr);json.dump(s,open(V+'sounds.json','w'),ensure_ascii=False,indent=1)
NEW={k:dict(ids=ids,text=m['prompt'],voice='zfc8CJQpe8Kqyl0vvCzo',who='NARRATOR')}
old=json.load(open(V+'voice_takes.json'));json.dump(NEW,open(V+'voice_takes.json','w'),ensure_ascii=False);fw=json.load(open(V+'final_words.json'));w0=json.load(open(V+'words.json'))
for c in(['python3',V+'tools/get_voice.py',f],['python3','library/tools/split_voice.py','ltk-009']):
    r=subprocess.run(c,cwd=R,env={**os.environ,'PMAX':'.52'},capture_output=True,text=True);print(r.stdout,r.stderr[-400:])
w1=json.load(open(V+'words.json'));n1=json.load(open(V+'final_words.json'))
json.dump({**w0,**w1},open(V+'words.json','w'));json.dump({**fw,**n1},open(V+'final_words.json','w'),ensure_ascii=False);json.dump({**old,**NEW},open(V+'voice_takes.json','w'),ensure_ascii=False)
