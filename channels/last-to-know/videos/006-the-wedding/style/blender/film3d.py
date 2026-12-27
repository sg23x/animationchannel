"""Test clip. python3 film3d.py SHOT first last step"""
import sys,os,time;from actor import *;from play import Act
FPS=24;OUT='/tmp/b3/fr';os.makedirs(OUT,exist_ok=True)
SH=dict(
 a=dict(D=3.0,act=lambda:Act(3.0,dict(head=[(-1,(.10,.03,.80)),(1.02,(-.06,.05,-.16)),(1.62,(.02,.10,-.10))],gx=[(-1,.28),(.93,-.42),(1.12,.06),(1.6,.05)],gy=[(-1,.02),(1.1,.03)],bin=[(-1,.1),(1.12,.95),(2.1,.8)],bout=[(-1,0),(1.12,.75),(1.7,.35)],wide=[(-1,0),(1.12,1.0),(1.75,.45)],jaw=[(-1,-.06),(1.16,.36),(1.9,.17)],corner=[(-1,0),(1.2,-.25)],frown=[(-1,.25),(1.0,0)],breath=[(-1,.1),(1.08,1.0),(1.9,.35)],lean=[(-1,(0,0,.24)),(1.06,(-.035,.01,-.05)),(1.7,(-.01,.012,-.03))],pos=[(-1,(1.5,1,0)),(1.06,(-1.2,2.6,.6)),(1.8,(-.6,.8,0))]),blinks=(1.0,2.35),seed=3)),
 c=dict(D=2.4,act=lambda:Act(2.4,dict(head=[(-1,(.30,.05,-.12)),(.62,(.02,.09,-.08)),(1.36,(.13,.08,-.09)),(1.72,(.20,.12,-.02))],gx=[(-1,.06),(.55,.05),(1.75,.2)],gy=[(-1,-.42),(.55,.04),(1.74,-.36)],bin=[(-1,.55),(.6,1.05),(1.5,.8)],bout=[(-1,.0),(.62,.1)],wide=[(-1,0),(.58,.35),(1.0,0)],squint=[(-1,0),(1.4,.3)],jaw=[(-1,.02),(.70,.13),(.86,.42),(1.05,.36),(1.16,.10),(1.42,.03),(1.70,.24),(2.15,.08)],corner=[(-1,-.2),(.86,.35),(1.14,.55),(1.42,-.25)],pucker=[(-1,0),(.70,.30),(.84,0),(1.68,.35),(2.2,.1)],lift=[(-1,0),(.86,.35),(1.14,.55),(1.40,0)],breath=[(-1,.55),(.60,.95),(1.62,-.55)],lean=[(-1,(.03,0,-.02)),(.62,(0,.01,-.03)),(1.68,(.045,.01,-.02))],pos=[(-1,(0,0,0)),(1.66,(0,-.6,-1.0))]),blinks=(.50,1.44),seed=6)))
def stage(w=1280,h=536,spp=20):
    global SUNS;s=scene(w,h,spp);W.sky();SUNS=[W.sun(),W.sun(.35)];W.railing();W.deck();s.render.use_motion_blur=True;s.render.motion_blur_shutter=.5;s.render.fps=FPS;lamp((-85,-70,55),(0,0,-3),34,112000,(1,.87,.74));return s
def camera(n,t):
    o=bpy.context.scene.camera;hx,hz=.35*math.sin(t*1.3+1)+.2*math.sin(t*2.9),.3*math.sin(t*1.1)+.16*math.sin(t*3.3+2)      # held by a hand
    if n=='a': d=126-6*t;loc=(-30+hx,-d,-1+hz);to=(5+.6*hx,0,-3.2+.5*hz);l=62
    else: d=104-3.5*t;loc=(-24+hx,-d,-2+hz);to=(4+.6*hx,0,-4.6+.5*hz);l=58
    if o is None: o=cam(loc,to,l,2.2,d)
    o.location=loc;o.rotation_euler=(mathutils.Vector(to)-o.location).to_track_quat('-Z','Y').to_euler();o.data.lens=l;o.data.dof.focus_distance=math.hypot(d,30)-6
if __name__=='__main__':
    n=sys.argv[1];S=SH[n];A=S['act']();N=round(S['D']*FPS);a,b,st=(int(x) for x in(sys.argv[2:5] or(0,N,1)));s=stage(*(json for json in(eval(os.environ.get('Q','(1280,536,20)')))));D=Daniel();sea=W.sea(0);W.sunlink(sea,SUNS)
    for i in range(a,min(b,N),st):
        p='%s/%s_%03d.png'%(OUT,n,i)
        if os.path.exists(p) and st==1: continue
        t=i/FPS;T0=time.time();g=lambda x:(*A.at(x),x,.55);D.pose(*g(t),vel=(g(t-.012),g(t+.012)));W.sea(t+20,sea);camera(n,t);shoot(p);print(n,i,round(time.time()-T0,1),flush=True)
