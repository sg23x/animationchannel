"""Speed test: the same pictures as in the cloud, drawn by the graphics chip"""
import sys,os,time,json,platform;sys.path.insert(0,'.')
import film3d as FM
from actor import *
N=int(os.environ.get('N','10'));Q=eval(os.environ.get('Q','(1280,536,14)'));OUT='../result';os.makedirs(OUT,exist_ok=True);R=dict(machine=platform.machine(),frames=[],gpu=[])
def save(): json.dump(R,open(OUT+'/times.json','w'),indent=1)
S=FM.SH['a'];A=S['act']();s=FM.stage(*Q);p=bpy.context.preferences
try:
    if 'cycles' not in p.addons: import addon_utils;addon_utils.enable('cycles')
    c=p.addons['cycles'].preferences;c.compute_device_type='METAL';c.get_devices()
    for d in c.devices: d.use=d.type=='METAL';R['gpu']+=[d.name] if d.use else []
    if R['gpu']: s.cycles.device='GPU';s.cycles.denoising_use_gpu=True
except Exception as e: R['gpu_error']=repr(e)
D=Daniel();sea=W.sea(0);W.sunlink(sea,FM.SUNS);print('Graphics chip:',R['gpu'] or 'NOT FOUND, using the processor',flush=True)
for n in range(N):
    i=24+n;t=i/24;t0=time.time();g=lambda x:(*A.at(x),x,.55);D.pose(*g(t),vel=(g(t-.012),g(t+.012)));W.sea(t+20,sea);FM.camera('a',t);t1=time.time();shoot(os.path.abspath(OUT+'/a_%03d.png'%i));t2=time.time();R['frames'].append([i,round(t1-t0,2),round(t2-t1,2)]);save();print('Picture',n+1,'of',N,':',round(t2-t0,1),'seconds',flush=True)
R['done']=True;save()
