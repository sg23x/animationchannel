"""Name of a draft recording, used by draft_voice.py and rough.py."""
import re,hashlib
text=lambda l:re.sub(r'\b911\b','nine one one',l.get('voice') or l['say']).replace('’',"'").replace('“','').replace('”','')
def fname(l,cast):   # a recording is named after its words and its voice, so lines may move
    if 'narrator' in cast: return f"{l['id']}.wav"   # the cartoon look (Last to Know since ltk-008): one narrator, a recording is named after its line
    c=cast[l.get('speaker') or 'NARRATOR'];return hashlib.md5(f"{c['free']}|{c.get('speed',1)}|{text(l)}".encode()).hexdigest()[:12]+'.wav'
