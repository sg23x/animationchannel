#!/usr/bin/env python3
"""Closer pictures: brings the camera nearer where a face is the subject. The natural people (frizzo.js, SKIN.size) have smaller heads than the old cartoon people, so a close picture needs more zoom.
python3 library/toon/frame.py VIDEO        writes scenes/frame.js: {shot: [zoom factor, x, y, dx, dy]}. The camera of the scene stays, the picture is only drawn closer around the point x,y
A line in scenes/frame_by_hand.json wins ({"25a":[1.2,960,600,0,0]}, 1 = leave it). The scene's kit.js says once:  import{FRAME}from'./frame.js';K.LOOK.frame=FRAME;
No head, no hand and no held thing that was in the picture may leave it. A locked camera (S.lock) stays locked: the picture is only drawn closer, by the same amount in every frame."""
import sys,os,json
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path[:0]=[R+'/library/tools',R+'/library/toon'];import where,film
JS="""async()=>{const S=await import('/library/toon/stage.js');S.LOOK.frame=null;const O={};for(const q of S.lines()){if(q.id=='close'||S.missing(q.id))continue;const d=q.t1-q.t0,L=[];const m=S.look(q,d*.04),U=[.04,.25,.5,.75,.97];/* pictures with acting (ACT.beats, S.lock …): the farthest pose can lie between the five moments, look at every beat and 16 more */if(m.cw||m.marks.length)U.push(...m.marks.map(t=>clamp(t/d,.01,.97)),...Array.from({length:16},(_,i)=>(i+.5)/16));for(const u of U){const w=S.look(q,d*u);L.push({cam:w.cam,p:w.people.map(p=>({id:p.id,hd:p.hd,h:p.h,back:p.back})),o:w.props.filter(a=>a.mv=='held').map(a=>[a.x,a.y-a.z])})}O[q.id]=L}return O}"""
def main():
    d=where.find(sys.argv[1]);hand=d+'/scenes/frame_by_hand.json';H=json.load(open(hand)) if os.path.exists(hand) else {}
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b,g,bad=film.page(p,where.rel(d));D=g.evaluate(JS);b.close()
    out={}
    for i,L in D.items():
        if i in H: out[i]=H[i];continue
        def seen(m,pt,x=0): c=m['cam'];w=960/c[2];h=540/c[2];return abs(pt[0]-c[0])<w-x and abs(pt[1]-c[1])<h-x
        big=0;anc=[]
        for m in L:
            for q in m['p']:
                if q.get('hd') and seen(m,q['hd']) : big=max(big,2*1.67*1.35*q['hd'][2]*m['cam'][2]/1080);anc.append((q['hd'][2]*m['cam'][2],q['hd'],m))
        if big<.27: continue
        f=min(1.42,1+(big-.27)/.36*.42)
        # keep: heads with their hair, hands and held things that were in the picture
        def boxes(m):
            B=[]
            for q in m['p']:
                hd=q.get('hd')
                if hd and seen(m,hd):
                    r=hd[2];B.append((hd[0]-r*1.25,hd[1]-r*1.5,hd[0]+r*1.25,hd[1]+r*1.15))
                    for k in('r','l'):
                        z=(q.get('h') or {}).get(k)
                        if z and seen(m,z,20) and z[1]<hd[1]+r*2.6: B.append((z[0]-24,z[1]-24,z[0]+24,z[1]+24))
            for z in m['o']:
                if seen(m,z,60): B.append((z[0]-95,z[1]-75,z[0]+95,z[1]+75))
            return B
        mx=max(a[0] for a in anc);A=[a for a in anc if a[0]>mx*.7];mid=[a for a in A if abs(a[1][0]-a[2]['cam'][0])*a[2]['cam'][2]<330];A=mid or A;ax=sum(a[1][0] for a in A)/len(A);ay=sum(a[1][1] for a in A)/len(A)
        ok=None
        while f>1.04 and not ok:
            for dy in(0,14,28,42,-14,-28,56,70,-42):
                for dx in(0,20,-20,40,-40,70,-70,100,-100):
                    good=1
                    for m in L:
                        c=m['cam'];z=c[2]*f;cx=ax+(c[0]-ax)/f+dx;cy=ay+(c[1]-ay)/f+dy;w=960/z;h=540/z
                        for x0,y0,x1,y1 in boxes(m):
                            # what was cut before may stay cut
                            W0,H0=960/c[2],540/c[2]
                            if (x0<cx-w and x0>c[0]-W0) or (x1>cx+w and x1<c[0]+W0) or (y0<cy-h and y0>c[1]-H0) or (y1>cy+h and y1<c[1]+H0): good=0
                    if good: ok=(dx,dy);break
                if ok: break
            if not ok: f-=.03
        if ok: out[i]=[round(f,3),round(ax),round(ay),*ok]
    open(d+'/scenes/frame.js','w').write('// written by library/toon/frame.py, by hand only through frame_by_hand.json\nexport const FRAME='+json.dumps(out).replace('], ','],\n')+';\n');print(len(out),'of',len(D),'pictures drawn closer')
main()
