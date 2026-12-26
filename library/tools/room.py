#!/usr/bin/env python3
"""python3 library/tools/room.py VIDEO        the file list for the Render room page, as JSON for publish_files (mode "replace")"""
import sys,os,json
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));v=sys.argv[1];F={}
for f in('index.html','room.js'): F[f]='render-room/'+f
F['lib/mp4-muxer.js']='library/node_modules/mp4-muxer/build/mp4-muxer.mjs'
for f in('three.module.js','three.core.js'): F['lib/'+f]='library/node_modules/three/build/'+f
for f in('core','kit','stage','tall'): F[f'library/{f}.js']=f'library/{f}.js'
for d in('old','flat'):
    for f in sorted(os.listdir(f'{R}/library/{d}')):
        if f.endswith('.js') and f!='sheets.js': F[f'library/{d}/{f}']=f'library/{d}/{f}'
for f in sorted(os.listdir(R+'/library/fonts')):
    if f.endswith('.woff2'): F['library/fonts/'+f]='library/fonts/'+f
F[f'videos/{v}/timeline.json']=f'videos/{v}/timeline.json';
for x in('tags.json','timeline_v1.json'):
    if os.path.exists(f'{R}/videos/{v}/{x}'): F[f'videos/{v}/{x}']=f'videos/{v}/{x}'
F[f'videos/{v}/scenes/parts.json']=f'videos/{v}/scenes/parts.json'
for p in sorted(set(json.load(open(f'{R}/videos/{v}/scenes/parts.json')))|{f for f in os.listdir(f'{R}/videos/{v}/scenes') if f.endswith('.js')}): F[f'videos/{v}/scenes/{p}']=f'videos/{v}/scenes/{p}'   # files that only other files import (rooms.js of video 4) belong to it, too
for x in ['scenes/tall.js']+[f'{x}/p{n}.json' for x in('shorts','shorts_full') for n in range(1,10)]:
    if os.path.exists(f'{R}/videos/{v}/{x}'): F[f'videos/{v}/{x}']=f'videos/{v}/{x}'
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import guard
no=json.load(open(f'{R}/videos/{v}/status.json')).get('no',0) if os.path.exists(f'{R}/videos/{v}/status.json') else 0
if no>=3 and guard.state(f'{R}/videos/{v}'): sys.exit('STOP, no render: '+guard.state(f'{R}/videos/{v}'))
gone=[p for p in F.values() if not os.path.exists(R+'/'+p)]
if gone: sys.exit('STOP, missing (run npm install in library/ first?): '+', '.join(gone))
print(json.dumps([{'as':a,'path':R+'/'+p} for a,p in F.items()]))
