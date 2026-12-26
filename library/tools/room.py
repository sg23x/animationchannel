#!/usr/bin/env python3
"""python3 library/tools/room.py VIDEO        the file list for the Render room page, as JSON for publish_files (mode "replace")"""
import sys,os,json
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));F={}
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import guard,where
d0=where.find(sys.argv[1]);v=where.rel(d0)   # v: the path of the video inside the repo. The same text goes into the job as "video" 
for f in('index.html','room.js'): F[f]='render-room/'+f
F['lib/mp4-muxer.js']='library/node_modules/mp4-muxer/build/mp4-muxer.mjs'
for f in('three.module.js','three.core.js'): F['lib/'+f]='library/node_modules/three/build/'+f
for f in('core','kit','stage','tall'): F[f'library/{f}.js']=f'library/{f}.js'
for d in('old','flat'):
    for f in sorted(os.listdir(f'{R}/library/{d}')):
        if f.endswith('.js') and f!='sheets.js': F[f'library/{d}/{f}']=f'library/{d}/{f}'
for f in sorted(os.listdir(R+'/library/fonts')):
    if f.endswith('.woff2'): F['library/fonts/'+f]='library/fonts/'+f
c=where.rel(where.channel(d0)['dir'])+'/channel.json';F[c]=c;F[f'{v}/timeline.json']=f'{v}/timeline.json'
for x in('tags.json','timeline_v1.json'):
    if os.path.exists(f'{R}/{v}/{x}'): F[f'{v}/{x}']=f'{v}/{x}'
F[f'{v}/scenes/parts.json']=f'{v}/scenes/parts.json'
import re   # the scene files and everything they import from their own folder (rooms, art)
Q=json.load(open(f'{R}/{v}/scenes/parts.json'))
for p in Q:
    F[f'{v}/scenes/{p}']=f'{v}/scenes/{p}';Q+=[x for x in re.findall(r"from *['\"]\./([^'\"]+)['\"]",open(f'{R}/{v}/scenes/{p}').read()) if x not in Q]
for x in ['scenes/tall.js']+[f'{x}/p{n}.json' for x in('shorts','shorts_full') for n in range(1,10)]:
    if os.path.exists(f'{R}/{v}/{x}'): F[f'{v}/{x}']=f'{v}/{x}'
if where.since(d0,'guard') and guard.state(d0): sys.exit('STOP, no render: '+guard.state(d0))
gone=[p for p in F.values() if not os.path.exists(R+'/'+p)]
if gone: sys.exit('STOP, missing (run npm install in library/ first?): '+', '.join(gone))
print(json.dumps([{'as':a,'path':R+'/'+p} for a,p in F.items()]))
