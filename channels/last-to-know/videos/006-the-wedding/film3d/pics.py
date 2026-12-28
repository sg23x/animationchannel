"""the phone pictures. python3 pics.py"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter;import os,glob
os.makedirs('pics',exist_ok=True);f=[p for p in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)];R=next(p for p in f if 'DejaVuSans.ttf' in p or 'Inter-Regular' in p);B=next(p for p in f if 'DejaVuSans-Bold.ttf' in p or 'Inter-Bold' in p);print(R,B)
S=(740,1560);G=(150,204,132);T=lambda s,b=0:ImageFont.truetype(B if b else R,s)
def base(c=(17,19,26)): im=Image.new('RGB',S,c);d=ImageDraw.Draw(im);return im,d
def mid(d,y,t,f,c): w=d.textlength(t,font=f);d.text(((S[0]-w)/2,y),t,font=f,fill=c)
def head(d,name,col=G): d.rectangle((0,0,740,190),fill=(30,33,43));d.ellipse((50,60,150,160),fill=col);mid_=T(56,1);d.text((78 if name[0]!='M' else 74,76),name[0],font=mid_,fill=(20,24,30));d.text((180,80),name,font=T(54,1),fill=(238,240,245))
def bubble(d,y,lines,s=62,c=(222,226,234),b=1):
    f=T(s,b);h=int(len(lines)*s*1.32+56);w=max(d.textlength(l,font=f) for l in lines)+84;d.rounded_rectangle((44,y,44+w,y+h),46,fill=c)
    for i,l in enumerate(lines): d.text((86,y+24+i*s*1.32),l,font=f,fill=(18,20,26))
    return y+h+34
def wrap(d,t,f,w):
    o=[];c=''
    for x in t.split():
        q=(c+' '+x).strip()
        if d.textlength(q,font=f)<=w: c=q
        else: o.append(c);c=x
    return o+[c]
im,d=base();head(d,'Maya');y=bubble(d,280,['Come down.'],84);im.save('pics/come1.png');bubble(d,y,['Alone.'],84);im.save('pics/come2.png');im,d=base();head(d,'Maya');im.save('pics/come0.png')
im,d=base((22,26,40));mid(d,220,'4:42',T(190,1),(235,238,245));im.save('pics/lock0.png');d.rounded_rectangle((36,620,704,860),44,fill=(54,60,80));d.ellipse((74,670,194,790),fill=G);d.text((108,686),'M',font=T(66,1),fill=(20,24,30));d.text((226,676),'Maya',font=T(66,1),fill=(245,246,250));d.text((226,762),'New message',font=T(44),fill=(200,206,218));im.save('pics/lock1.png')
im,d=base((24,26,34));d.ellipse((230,250,510,530),fill=G);mid(d,300,'M',T(150,1),(20,24,30));mid(d,590,'Maya',T(96,1),(245,246,250));mid(d,730,'Calling …',T(56),(180,188,202));d.ellipse((285,1160,455,1330),fill=(206,58,52));im.save('pics/call1.png');d.rectangle((0,710,740,1400),fill=(24,26,34));mid(d,730,'Call ended',T(64,1),(238,110,100));mid(d,830,'0:02',T(56),(180,188,202));im.save('pics/call2.png')
im,d=base((236,232,222));y=60
MSG=['The deck is','breaking under','her.','If anyone stands','up, she falls.','If she knows,','she’ll run.','DON’T TELL HER','Keep her there','until five.','Help is coming.']
def msg(n,name):
    im,d=base((238,234,224));d.rectangle((0,0,740,130),fill=(52,70,58));d.text((44,30),'Maya',font=T(60,1),fill=(245,246,250));y=170
    for i,l in enumerate(MSG[:n]):
        z=[0,0,1,0,1,0,0,1,0,0,1][i];s=78 if l!='DON’T TELL HER' else 78;f=T(s,1)
        while d.textlength(l,font=f)>670: s-=1;f=T(s,1)
        d.text((36,y),l,font=f,fill=(24,24,28));y+=94+(34 if z else 0)
    im.save('pics/'+name)
for n,k in((0,'msg0'),(3,'msg1'),(5,'msg2'),(8,'msg3'),(11,'msg4')): msg(n,k+'.png')
im=Image.open('pics/msg4.png').filter(ImageFilter.GaussianBlur(40));full=Image.open('pics/msg4.png');box=(0,170+94*7+34*2-8,740,170+94*8+34*2+4);im.paste(full.crop(box),box);im.save('pics/dth.png');box=(0,170+94*8+34*3-6,740,170+94*9+34*3+6);im.paste(full.crop(box),box);im.save('pics/dth2.png')

Image.new('RGB',S,(4,4,6)).save('pics/black.png')
def foto(n):
    im,d=base();head(d,'Maya');f=Image.open('pics/selfie.png').convert('RGB');w_=660;f=f.resize((w_,int(f.height*w_/f.width)));m=Image.new('L',f.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,f.width-1,f.height-1),40,fill=255);im.paste(f,(40,220),m);y=220+f.height+30
    if n>0: y=bubble(d,y,['Found the ring.'],66)
    if n>1: bubble(d,y-10,['Nobody move.'],66)
    im.save('pics/foto%d.png'%n)
if os.path.exists('pics/selfie.png'): [foto(n) for n in range(3)]

# ROT: the guests' phones lie turned toward them
im=Image.open('pics/bars.png');im.transpose(Image.ROTATE_180).save('pics/bars_r.png')
