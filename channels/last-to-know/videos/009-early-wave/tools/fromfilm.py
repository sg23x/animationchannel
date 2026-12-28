# pictures out of the finished rough film: sheets with the spoken words under them, and strips of moving shots
import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
V='/home/claude/animationchannel/channels/last-to-know/videos/009-early-wave/'; F=os.path.expanduser('~/out/rough.mp4'); O='/root/work/st/view/'; os.makedirs(O,exist_ok=True)
T=[x for x in json.load(open(V+'timeline.json')) if x['id']!='close']; S={l['id']:l['say'] for l in json.load(open(V+'script.json'))['lines']}
def grab(t,w=420):
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',F,'-frames:v','1','-vf',f'scale={w}:-2','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    import io; return Image.open(io.BytesIO(p)).convert('RGB')
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def wrap(d,s,w):
    out=[];cur=''
    for k in s.split():
        if d.textlength(cur+' '+k,font=ft)>w: out.append(cur);cur=k
        else: cur=(cur+' '+k).strip()
    return out+[cur]
if sys.argv[1]=='sheets':
    n=48
    for k in range(0,len(T),n):
        P=T[k:k+n]; C=6; W,H=420,236+62; im=Image.new('RGB',(C*W,((len(P)+C-1)//C)*H),'#fff'); d=ImageDraw.Draw(im); 
        for i,x in enumerate(P):
            X,Y=(i%C)*W,(i//C)*H; im.paste(grab((x['t0']+x['t1'])/2+.1),(X,Y)); w=' '.join(q['t'] for q in x['words']) or '(no words, sounds)'
            for j,l in enumerate(wrap(d,f"{int(x['t0']//60)}:{int(x['t0']%60):02d} {w}",W-12)[:3]): d.text((X+6,Y+238+j*19),l,fill='#111',font=ft)
        im.save(O+f'v{k//n+1}.jpg',quality=82)
    print('sheets',-(-len(T)//n))
else:
    ids=sys.argv[2:]; m=10; W=260
    im=Image.new('RGB',(m*W,len(ids)*166),'#fff'); d=ImageDraw.Draw(im)
    for r,i in enumerate(ids):
        x=next(q for q in T if q['id']==i)
        for j in range(m): im.paste(grab(x['t0']+.03+(x['t1']-x['t0']-.08)*j/(m-1),W),(j*W,r*166))
        d.text((4,r*166+148),i,fill='#111',font=ft)
    im.save(O+sys.argv[1]+'.jpg',quality=85)
