#!/usr/bin/env python3
"""VOICE CRACKS: finds the places where the recorded voice jumps for a moment to a high squeak (the owner heard one at 0:23 of ltk-009, 29 December 2026; a word check does not find it, every word was right).
python3 library/tools/crack.py VIDEO      reads audio/final/ID.wav. It names candidates with line, second and pitch. Loud calls (SUN! SCHOOL!) are named too: there the pitch climbs in steps; a crack jumps from about 150 to 500 to 700 Hz from one moment to the next.
A real crack: record the line's take again, or cut it out like videos/009-early-wave/tools/fix_crack9.py (0 credits)."""
import json,sys,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import where
V=where.find(sys.argv[1])+'/'
L=json.load(open(V+'script.json'))['lines'];D=V+'audio/final/'
out=[]
for l in L:
    a,sr=sf.read(D+l['id']+'.wav');a=a if a.ndim==1 else a.mean(1);h=int(.005*sr);n=int(.03*sr);w=np.hanning(n);R=[]
    for i in range(0,len(a)-n,h):
        x=a[i:i+n];e=np.sqrt((x**2).mean())
        if e<.012: R.append((0,0,0));continue
        x=(x-x.mean())*w;f=np.fft.rfft(x,8*n);p=np.abs(f)**2;r=np.fft.irfft(p);r/=r[0]+1e-12
        # best lag for low voice and for high voice
        lo,hi,m=int(sr/1100),int(sr/330),int(sr/60);kh=lo+int(np.argmax(r[lo:hi]));kl=hi+int(np.argmax(r[hi:m]));R.append((sr/kh if r[kh]>.6 and r[kh]>r[kl]-.12 else 0,sr/kl,r[kh]))
    # frames whose HIGH pitch is the true one: energy below 0.8 of it is small
    H=[]
    for i,(fh,fl,q) in enumerate(R):
        ok=0
        if fh:
            x=a[i*h:i*h+n]*w;p=np.abs(np.fft.rfft(x,8*n))**2;fr=np.fft.rfftfreq(8*n,1/sr);low=p[(fr>70)&(fr<fh*.72)].sum();al=p[(fr>70)&(fr<5000)].sum();T=(fr>70)&(fr<4500);K=np.round(fr/fh);near=(K>=1)&(np.abs(fr-K*fh)<np.maximum(38,.06*fh))&T;pu=p[near].sum()/(p[T].sum()+1e-12);k2=p[(np.abs(fr-2*fh)<40)|(np.abs(fr-3*fh)<45)].sum()/al;ok=low<.08*al and pu>.86 and k2>.02 and fh>380
        H.append(ok)
    i=0
    while i<len(H):
        if H[i]:
            j=i
            while j<len(H) and (H[j] or j+2<len(H) and (H[j+1] or H[j+2])): j+=1
            if (j-i)*.005>=.012: out.append((l['id'],round(i*.005,3),round(j*.005+.02,3),round(np.median([R[k][0] for k in range(i,j) if R[k][0]] or [0]))))
            i=j
        i+=1
for o in out: print(f"line {o[0]} at {o[1]} to {o[2]} s, {o[3]} Hz | {next(l['say'] for l in L if l['id']==o[0])[:90]}")
print(len(out),'places to look at')
