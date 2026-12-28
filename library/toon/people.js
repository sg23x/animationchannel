// People of the cartoon look. person(c,o) draws with the feet at 0,0. One unit is one pixel for a grown-up of 470 units.
import{INK,LW,sp,poly,rr,ov,join,ink,line,tube,text,mixc,dark,light,put}from'./base.js';
// age → [height, head radius]
const AGE=[[1,185,74],[3,222,76],[5,258,80],[8,306,84],[11,352,88],[14,402,90],[16,432,90],[20,470,90]];
export const sizeOf=a=>{if(a<=1)return AGE[0].slice(1);for(let i=1;i<AGE.length;i++)if(a<=AGE[i][0]){const p=AGE[i-1],q=AGE[i],k=(a-p[0])/(q[0]-p[0]);return[lerp(p[1],q[1],k),lerp(p[2],q[2],k)]}return AGE.at(-1).slice(1)};
export const CAST={
 you:{hair:'messy',hairCol:'#7A4524',skin:'#F9CDA2',top:'hoodie',col:'#37A862',pants:'#3F62B5',shoe:'#E8463A',age:11},
 gran:{hair:'bun',hairCol:'#E9E6F2',skin:'#F6CBA6',top:'cardigan',col:'#8E5BC0',under:'#FFF1D6',pants:'#5A6B8C',skirt:'#51619B',shoe:'#7A4E3A',age:40,h:400,glasses:'round',old:1,ear:'#FFD93B'},
 mom:{hair:'long',hairCol:'#8A3F2B',skin:'#F9CDA2',top:'tee',col:'#F0803C',pants:'#38507F',shoe:'#F4F0E8',age:30,h:455,lip:1},
 dad:{hair:'short',hairCol:'#3E2A22',skin:'#EFBE92',top:'shirt',col:'#5BB5E8',pants:'#5B4A44',shoe:'#3B3340',age:35,h:485,mus:'#3E2A22'},
 gramps:{hair:'tufts',hairCol:'#FFFFFF',brow:'#FFFFFF',browW:1.9,skin:'#F2BE93',top:'vest',col:'#EBA91E',btn:'#7A3FB5',under:'#FFF3DC',pants:'#6B5844',shoe:'#5A3522',age:40,h:430,glasses:'thin',gcol:'#D9980F',beard:'#FFFFFF',nose:'#EFAA7C'},
 reaper:{fig:'death',age:40},
 sleep:{hair:'none',hairCol:'#8FA0C8',skin:'#F3D3B4',top:'shirt',col:'#8FB8F0',pants:'#8FB8F0',shoe:'#F4F0E8',age:40,h:300,hat:'night',hatCol:'#8FB8F0'},
 friend:{hair:'curly',hairCol:'#241A20',skin:'#9A6242',top:'tee',col:'#FFC531',pants:'#4A4F6B',shoe:'#5BB5E8',age:11,glasses:'square'},
};
// faces: brow up, brow tilt (+ = angry), lid 0..1, pupil size, mouth
const F={ok:[0,0,.1,1,'smile'],bored:[-3,0,.5,1,'flat'],happy:[7,0,0,1.1,'open'],laugh:[9,0,1,1,'big'],proud:[8,0,1,1,'smile'],shock:[17,0,-.25,.55,'o'],sus:[-2,.35,.42,.9,'skew'],sad:[3,-.55,.18,1.05,'frown'],cry:[4,-.75,.3,1.1,'wail'],angry:[-7,.7,.2,.8,'teeth'],yawn:[9,-.2,1,1,'yawn'],yawny:[3,-.1,.58,1.05,'yawn'],scared:[14,-.5,-.2,.5,'wavy'],sleep:[-2,0,1,1,'tiny'],focus:[-6,.45,.28,.85,'tongue'],smirk:[3,.2,.3,1,'smirk'],soft:[4,-.3,.12,1.15,'smile'],wow:[15,0,-.2,1.25,'open'],talk:[3,0,.05,1,'open'],puff:[-4,.5,.6,.9,'tight']};
const mood=m=>{if(!Array.isArray(m))return F[m]||F.ok;const a=F[m[0]]||F.ok,b=F[m[1]]||F.ok,k=clamp(m[2]);return[0,1,2,3].map(i=>lerp(a[i],b[i],k)).concat(k<.5?a[4]:b[4])};
// moods(l,[0,'bored'],[1.2,'shock']): the face changes in .13 s at each time
// somebody loses his color: k 0..1 (Grandpa, while the sand runs out)
export const pale=(o,k)=>{if(k<=0)return o;const z={...o};for(const[a,b,q]of[['skin','#DDE0E8',.85],['nose','#D2D6E0',.85],['col','#B4B9C8',.7],['under','#E2E4EA',.7],['pants','#8E93A3',.6],['shoe','#6C7080',.6]])if(z[a])z[a]=mixc(z[a],b,k*q);return z};
export const moods=(l,...L)=>{let i=0;while(i<L.length-1&&l>=L[i+1][0])i++;return i&&l<L[i][0]+.13?[L[i-1][1],L[i][1],(l-L[i][0])/.13]:L[i][1]};
const mouth=(c,k,R,tk,o)=>{const w=R*.34;c.save();const teeth=q=>{c.save();c.clip(q);c.fillStyle='#fff';c.fillRect(-w*2,-R,w*4,R*.98);c.restore()};
 if(tk>0&&!['yawn','wail','o'].includes(k)){const h=R*(.07+.2*tk),q=ov(0,R*.03,w*(.62+.18*(1-tk)),h);ink(c,q,'#8C2638',{sh:0,lw:5});c.save();c.clip(q);c.fillStyle='#F47C85';c.fill(ov(0,R*.03+h*.9,w*.5,h*.6));c.restore();c.stroke(q);c.restore();return}
 const O=(a,b,y=0)=>{const q=ov(0,y,a,b);ink(c,q,'#8C2638',{sh:0,lw:5});c.save();c.clip(q);c.fillStyle='#F47C85';c.fill(ov(0,y+b*.75,a*.75,b*.55));c.restore();c.lineWidth=5;c.stroke(q)};
 if(k=='smile')line(c,[[-w*.8,-2],[0,w*.42],[w*.8,-2]],6);else if(k=='flat')line(c,[[-w*.6,4],[w*.6,4]],6);else if(k=='frown')line(c,[[-w*.7,w*.35],[0,-2],[w*.7,w*.35]],6);else if(k=='skew')line(c,[[-w*.7,6],[0,2],[w*.75,-8]],6);else if(k=='smirk')line(c,[[-w*.5,6],[w*.2,8],[w*.85,-9]],6);else if(k=='tight')line(c,[[-w*.45,4],[0,-1],[w*.45,4]],6);else if(k=='tiny')line(c,[[-w*.25,3],[0,8],[w*.25,3]],5);else if(k=='wavy')line(c,[[-w*.8,4],[-w*.4,-5],[0,5],[w*.4,-5],[w*.8,4]],6);
 else if(k=='o')O(w*.42,w*.58,4);else if(k=='yawn')O(w*.72,w*1.05,-2);else if(k=='wail'){const q=sp([[-w,w*.55],[-w*.6,-w*.35],[0,-w*.5],[w*.6,-w*.35],[w,w*.55],[0,w*.7]]);ink(c,q,'#8C2638',{sh:0,lw:5});c.save();c.clip(q);c.fillStyle='#F47C85';c.fill(ov(0,w*.75,w*.6,w*.4));c.restore();c.lineWidth=5;c.stroke(q)}
 else if(k=='open'||k=='big'){const a=k=='big'?1.15:.85,b=k=='big'?.95:.62,q=sp([[-w*a,-w*.18],[0,-w*.08],[w*a,-w*.18],[w*a*.72,w*b*.72],[0,w*b],[-w*a*.72,w*b*.72]]);ink(c,q,'#8C2638',{sh:0,lw:5});c.save();c.clip(q);c.fillStyle='#fff';c.fillRect(-w*2,-w*.3,w*4,w*.34);c.fillStyle='#F47C85';c.fill(ov(0,w*b,w*.62,w*.34));c.restore();c.lineWidth=5;c.stroke(q)}
 else if(k=='teeth'){const q=rr(-w*.85,-w*.22,w*1.7,w*.6,w*.22);ink(c,q,'#fff',{sh:0,lw:5});line(c,[[-w*.85,w*.08],[w*.85,w*.08]],3);for(let i=-2;i<=2;i++)line(c,[[i*w*.32,-w*.2],[i*w*.32,w*.36]],3)}
 else if(k=='tongue'){line(c,[[-w*.6,2],[0,8],[w*.6,2]],6);const q=ov(w*.3,w*.25,w*.24,w*.28);ink(c,q,'#F47C85',{sh:0,lw:4})}c.restore()};
const hairBack=(c,o,R)=>{const h=o.hairCol;if(o.hair=='long')ink(c,sp([[-R*1.02,-R*.4],[-R*.6,-R*1.02],[R*.1,-R*1.12],[R*.8,-R*.85],[R*1.06,-R*.1],[R*1.12,R*.9],[R*.9,R*1.35],[R*.3,R*1.15],[-R*.3,R*1.15],[-R*.95,R*1.35],[-R*1.14,R*.8]]),dark(h,.14));if(o.hair=='bun'){ink(c,ov(0,-R*1.32,R*.46,R*.42),h);line(c,[[-R*.2,-R*1.45],[R*.05,-R*1.5],[R*.2,-R*1.35]],4)}if(o.hair=='pony')ink(c,sp([[R*.4,-R*.9],[R*1.2,-R*.95],[R*1.5,-R*.2],[R*1.35,R*.55],[R*1.1,R*.1],[R*.8,-R*.3]]),h);if(o.hair=='tufts')for(const[x,y,r]of[[-1.0,-.2,.24],[-1.12,.08,.26],[-1.0,.36,.24],[1.0,-.2,.24],[1.12,.08,.26],[1.0,.36,.24]])ink(c,ov(x*R,y*R,r*R),h,{lw:6});if(o.hair=='curly')for(const[x,y,r]of[[-.86,-.35,.34],[-.7,-.8,.36],[-.25,-1.05,.38],[.28,-1.07,.38],[.72,-.8,.36],[.9,-.32,.33]])ink(c,ov(x*R,y*R,r*R),h)};
const hairFront=(c,o,R,t)=>{const h=o.hairCol,s=t*R*.14;c.save();
 if(o.hair=='messy')ink(c,sp([[-R*1.0,-R*.12],[-R*1.12,-R*.5],[-R*.98,-R*.72],[-R*1.02,-R*1.02],[-R*.66,-R*1.0],[-R*.5,-R*1.28],[-R*.2,-R*1.08],[R*.1,-R*1.34],[R*.3,-R*1.08],[R*.68,-R*1.22],[R*.74,-R*.94],[R*1.08,-R*.86],[R*.98,-R*.56],[R*1.1,-R*.2],[R*.92,-R*.2],[R*.72+s,-R*.52],[R*.5+s,-R*.32],[R*.3+s,-R*.6],[R*.02+s,-R*.3],[-R*.22+s,-R*.6],[-R*.5+s,-R*.3],[-R*.7+s,-R*.55],[-R*.88,-R*.14]]),h,{hi:.12});
 else if(o.hair=='bun')ink(c,sp([[-R*.98,-R*.05],[-R*1.04,-R*.5],[-R*.7,-R*.95],[0,-R*1.1],[R*.7,-R*.95],[R*1.04,-R*.5],[R*.98,-R*.05],[R*.8,-R*.42],[R*.3+s,-R*.72],[s,-R*.6],[-R*.3+s,-R*.72],[-R*.8,-R*.42]]),h,{hi:.2});
 else if(o.hair=='long')ink(c,sp([[-R*1.02,R*.1],[-R*1.05,-R*.5],[-R*.6,-R*1.02],[R*.1,-R*1.12],[R*.8,-R*.85],[R*1.05,-R*.3],[R*1.0,R*.1],[R*.82,-R*.35],[R*.35+s,-R*.7],[-R*.15+s,-R*.42],[-R*.62+s,-R*.3],[-R*.86,-R*.05]]),h,{hi:.12});
 else if(o.hair=='short'||o.hair=='pony')ink(c,sp([[-R*.99,-R*.08],[-R*1.04,-R*.55],[-R*.62,-R*1.03],[R*.1,-R*1.16],[R*.75,-R*.94],[R*1.04,-R*.5],[R*.98,-R*.08],[R*.84,-R*.48],[R*.3+s,-R*.62],[-R*.35+s,-R*.56],[-R*.84,-R*.44]]),h,{hi:.12});
 else if(o.hair=='curly')for(const[x,y,r]of[[-.72,-.62,.28],[-.36,-.8,.3],[.06,-.86,.31],[.46,-.78,.3],[.78,-.56,.27]])ink(c,ov(x*R+s,y*R,r*R),h,{lw:5});
 else if(o.hair=='bald'){ink(c,sp([[-R*.94,-R*.35],[-R*1.2,-R*.3],[-R*1.28,R*.05],[-R*1.1,R*.28],[-R*.92,R*.2]]),h);ink(c,sp([[R*.94,-R*.35],[R*1.2,-R*.3],[R*1.28,R*.05],[R*1.1,R*.28],[R*.92,R*.2]]),h);line(c,[[-R*.3,-R*.8],[-R*.05,-R*.88],[R*.15,-R*.82]],4,'rgba(255,255,255,.7)')}
 else if(o.hair=='tufts'){line(c,[[-R*.34+s,-R*.78],[-R*.1+s,-R*.86],[R*.12+s,-R*.82]],6,'rgba(255,255,255,.65)');line(c,[[-R*.3+s,-R*.5],[s,-R*.55],[R*.3+s,-R*.5]],4,dark(o.skin,.22))}
 else if(o.hair=='buzz')ink(c,sp([[-R*.98,-R*.2],[-R*.92,-R*.66],[-R*.5,-R*.98],[0,-R*1.04],[R*.5,-R*.98],[R*.92,-R*.66],[R*.98,-R*.2],[R*.7,-R*.52],[0,-R*.64],[-R*.7,-R*.52]]),h);
 if(o.hat=='cap'){const k=o.hatCol||'#E8463A';ink(c,sp([[-R*1.03,-R*.42],[-R*.92,-R*.98],[-R*.3,-R*1.3],[R*.4,-R*1.28],[R*.95,-R*.92],[R*1.03,-R*.42],[0,-R*.6]]),k,{hi:.14});ink(c,sp([[-R*.75+s*3,-R*.55],[s*3,-R*.72],[R*.85+s*3,-R*.52],[R*.95+s*4,-R*.33],[s*3,-R*.46],[-R*.85+s*2,-R*.34]]),dark(k,.12))}
 if(o.hat=='night'){const k=o.hatCol||'#8FB8F0';ink(c,sp([[-R*1.0,-R*.36],[-R*.8,-R*.98],[-R*.1,-R*1.34],[R*.7,-R*1.2],[R*1.3,-R*.5],[R*1.42,R*.1],[R*1.2,R*.12],[R*.98,-R*.36],[0,-R*.56]]),k,{hi:.16});ink(c,ov(R*1.32,R*.22,R*.17,R*.17),'#fff',{lw:5});ink(c,rr(-R*1.06,-R*.56,R*2.12,R*.26,R*.13),'#fff',{lw:6,sh:.06})}
 if(o.hat=='chef')ink(c,sp([[-R*.8,-R*.6],[-R*.95,-R*1.2],[-R*.6,-R*1.6],[0,-R*1.75],[R*.6,-R*1.6],[R*.95,-R*1.2],[R*.8,-R*.6],[0,-R*.72]]),'#fff');
 if(o.hat=='helmet')ink(c,sp([[-R*1.08,-R*.18],[-R*1.05,-R*.8],[-R*.5,-R*1.26],[R*.5,-R*1.26],[R*1.05,-R*.8],[R*1.08,-R*.18],[0,-R*.42]]),o.hatCol||'#FFC531',{hi:.25});
 if(o.hat=='police'){ink(c,sp([[-R*.98,-R*.5],[-R*1.2,-R*1.0],[-R*.5,-R*1.35],[R*.5,-R*1.35],[R*1.2,-R*1.0],[R*.98,-R*.5]]),'#2F4B8F');ink(c,sp([[-R*.9+s*2,-R*.5],[s*2,-R*.62],[R*.9+s*2,-R*.5],[R*.7+s*3,-R*.3],[s*3,-R*.38],[-R*.7+s*2,-R*.3]]),'#1D2B55');ink(c,ov(s*3,-R*.98,R*.15),'#FFD93B',{lw:4})}
 if(o.hat=='band'){ink(c,sp([[-R*1.0,-R*.52],[0,-R*.78],[R*1.0,-R*.52],[R*1.02,-R*.28],[0,-R*.5],[-R*1.02,-R*.28]]),o.hatCol||'#E8463A')}
 c.restore()};
export const head=(c,o,R,t,l)=>{const m=mood(o.mood||'ok'),bl=(l+1.2+(o.seed||0)*1.7)%3.7,blink=bl<.12&&m[2]<.6?1:0,s=t*R*.34,skin=o.skin,turnAbs=Math.abs(t);
 hairBack(c,o,R);
 if(o.back){ink(c,sp([[-R*.98,-R*.1],[-R*.8,-R*.75],[0,-R*1.02],[R*.8,-R*.75],[R*.98,-R*.1],[R*.8,R*.72],[0,R*.96],[-R*.8,R*.72]]),skin);if(o.hair=='bald')hairFront(c,o,R,0);else if(o.hair=='messy')ink(c,sp([[-R*1.02,R*.2],[-R*1.14,-R*.2],[-R*.98,-R*.45],[-R*1.1,-R*.85],[-R*.72,-R*.92],[-R*.55,-R*1.26],[-R*.2,-R*1.06],[R*.1,-R*1.34],[R*.32,-R*1.06],[R*.7,-R*1.2],[R*.78,-R*.88],[R*1.1,-R*.78],[R*.98,-R*.42],[R*1.13,-R*.1],[R*1.0,R*.22],[R*.86,R*.5],[R*.62,R*.62],[R*.4,R*.84],[R*.12,R*.68],[-R*.14,R*.86],[-R*.42,R*.66],[-R*.68,R*.68],[-R*.84,R*.46]]),o.hairCol,{hi:.1});else ink(c,sp([[-R*1.05,R*.1],[-R*1.08,-R*.5],[-R*.6,-R*1.06],[0,-R*1.18],[R*.6,-R*1.06],[R*1.08,-R*.5],[R*1.05,R*.1],[R*.7,R*.62],[0,R*.72],[-R*.7,R*.62]]),o.hairCol,{hi:.1});if(o.hat)hairFront(c,{...o,hair:'none'},R,0);return}
 const E=sd=>{const x=sd*R*(.99-turnAbs*.05)-s*.5;ink(c,ov(x,R*.08,R*.17,R*.2),skin,{sh:.1});if(o.ear)ink(c,ov(x,R*.34,R*.07),o.ear,{lw:3})};if(t<.6)E(1);if(t>-.6)E(-1);
 ink(c,sp([[-R*.98,-R*.1],[-R*.8,-R*.75],[0,-R*1.02],[R*.8,-R*.75],[R*.98,-R*.1],[R*.86,R*.58],[R*.42,R*.92],[0,R*.98],[-R*.42,R*.92],[-R*.86,R*.58]]),skin,{sh:.1,d:16});
 c.fillStyle='rgba(238,90,90,.28)';c.fill(ov(-R*.56+s,R*.36,R*.18,R*.12));c.fill(ov(R*.56+s,R*.36,R*.18,R*.12));
 const lid=blink?1:m[2],lk=o.look||[t*.6,0],ex=R*.36,ey=R*.02,ea=R*.235,eb=R*.3*(1+Math.max(0,-lid)*.5);
 for(const sd of[-1,1]){const x=sd*ex+s,sq=1-Math.max(0,sd*t*-1)*0-Math.max(0,sd*t)*.18;c.save();c.translate(x,ey);c.scale(sq,1);
  if(lid>=.95)line(c,o.mood=='sleep'||blink||m[4]=='yawn'?[[-ea*.9,2],[0,eb*.32],[ea*.9,2]]:[[-ea*.9,eb*.2],[0,-eb*.32],[ea*.9,eb*.2]],6);
  else{const q=ov(0,0,ea,eb);c.fillStyle=o.red?mixc('#FFFFFF','#FF7A7A',.38*o.red):'#fff';c.fill(q);if(o.red)for(const[a,b]of[[-1,-.3],[-.95,.35],[1,-.25],[.95,.4]])line(c,[[ea*a,eb*b],[ea*a*.72,eb*b*.6],[ea*a*.55,eb*b*.9]],2.6,'#E0474C');c.save();c.clip(q);const pr=R*.115*m[3];c.fillStyle=INK;c.fill(ov(clamp(lk[0],-1,1)*ea*.5,clamp(lk[1],-1,1)*eb*.45,pr,pr*1.12));c.fillStyle='#fff';c.fill(ov(clamp(lk[0],-1,1)*ea*.5-pr*.35,clamp(lk[1],-1,1)*eb*.45-pr*.4,pr*.32));if(lid>0){c.fillStyle=dark(skin,.07);c.fillRect(-ea*1.2,-eb*1.1,ea*2.4,eb*2.1*lid);c.strokeStyle=INK;c.lineWidth=5;c.beginPath();c.moveTo(-ea*1.2,-eb*1.1+eb*2.1*lid);c.lineTo(ea*1.2,-eb*1.1+eb*2.1*lid);c.stroke()}c.restore();c.strokeStyle=INK;c.lineWidth=5.5;c.stroke(q)}
  c.restore()}
 if(o.glasses){const g=o.gcol||'#3A3F63';for(const sd of[-1,1]){const x=sd*ex+s;const q=o.glasses=='square'?rr(x-ea*1.32,ey-eb*1.0,ea*2.64,eb*2.1,14):o.glasses=='half'?rr(x-ea*1.2,ey+eb*.15,ea*2.4,eb*1.0,16):ov(x,ey,ea*1.42,eb*1.24);c.fillStyle='rgba(190,230,255,.22)';c.fill(q);c.strokeStyle=g;c.lineWidth=o.glasses=='thin'?4.5:7;c.stroke(q)}line(c,[[-ex+s+ea*1.3,ey],[s,ey-6],[ex+s-ea*1.3,ey]],6,g)}
 line(c,[[s*1.15-R*.05,R*.3],[s*1.15+R*.07,R*.33],[s*1.15+R*.01,R*.39]],5.5,dark(skin,.42));
 if(o.old){for(const sd of[-1,1]){line(c,[[sd*R*.62+s,R*.16],[sd*R*.73+s,R*.22]],4,dark(skin,.25));line(c,[[sd*R*.36+s,R*.44],[sd*R*.42+s,R*.58]],4,dark(skin,.25))}}
 if(!o.beard){c.save();c.translate(s*1.1,R*.6);if(o.mk)c.scale(o.mk,o.mk);mouth(c,m[4],R,o.talk||0,o);c.restore()}
 if(o.lip&&!o.talk&&['smile','smirk'].includes(m[4]))line(c,[[s*1.1-R*.1,R*.72],[s*1.1+R*.1,R*.72]],5,'#D9566B');
 if(o.beard){const z=s*1.1,bb=o.beard;ink(c,sp([[-R*.9+s*.3,R*.3],[-R*.62+z*.5,R*.46],[z,R*.5],[R*.62+z*.5,R*.46],[R*.9+s*.3,R*.3],[R*.84+s*.4,R*.78],[R*.5+z,R*1.1],[z+R*.12,R*1.3],[z-R*.12,R*1.3],[-R*.5+z,R*1.1],[-R*.84+s*.4,R*.78]]),bb,{lw:6,d:12});c.save();c.translate(z,R*.68);c.scale(.9,.9);const q=m[4];if(q=='flat'||q=='smile'||q=='smirk'||q=='skew'||q=='tight'||q=='tiny'||q=='frown'||q=='wavy'||o.talk)mouth(c,q,R,o.talk||0,o);else mouth(c,q,R*.86,0,o);c.restore();for(const sd of[-1,1])ink(c,sp([[z,R*.42],[z+sd*R*.26,R*.36],[z+sd*R*.58,R*.5],[z+sd*R*.66,R*.64],[z+sd*R*.36,R*.62],[z,R*.54]]),bb,{lw:5,sh:.1});ink(c,ov(z*1.12,R*.32,R*.16,R*.2),o.nose||o.skin,{lw:5.5,d:6})}
 if(o.mus){const y=R*.47;ink(c,sp([[s*1.1,y-R*.06],[s*1.1+R*.24,y-R*.1],[s*1.1+R*.5,y+R*.06],[s*1.1+R*.24,y+R*.09],[s*1.1,y+R*.04],[s*1.1-R*.24,y+R*.09],[s*1.1-R*.5,y+R*.06],[s*1.1-R*.24,y-R*.1]]),o.mus,{lw:5})}
 hairFront(c,o,R,t);
 for(const sd of[-1,1]){const su=o.mood=='sus'&&sd>0?R*.13:0,by=ey-eb-R*.1-m[0]*R/90-su,ti=m[1]*R*.15*sd,x=sd*ex+s;line(c,[[x-ea*.95,by+ti],[x,by-R*.045],[x+ea*.95,by-ti]],R*.095*(o.browW||1)+(o.browW?9:0),o.browW?INK:dark(o.brow||o.hairCol,.3));if(o.browW)line(c,[[x-ea*.95,by+ti],[x,by-R*.045],[x+ea*.95,by-ti]],R*.095*o.browW,o.brow)}
 if(m[4]=='wail'||o.tears){for(const sd of[-1,1]){const x=sd*ex+s+sd*4,k=(l*1.3+(sd>0?.5:0))%1;c.fillStyle='#7FD0FF';ink(c,sp([[x,R*.3+k*R*.5],[x+9,R*.44+k*R*.5],[x,R*.52+k*R*.5],[x-9,R*.44+k*R*.5]]),'#8FD8FF',{lw:3,sh:0})}}
 if(o.sweat||m[4]=='wavy')ink(c,sp([[R*.86,-R*.62],[R*.98,-R*.4],[R*.86,-R*.3],[R*.74,-R*.4]]),'#9ADCFF',{lw:4,sh:0});
};
// hand: k fist open point flat thumb
const hand=(c,x,y,a,k,skin,sd)=>{c.save();c.translate(x,y);c.rotate(a);c.scale(1,sd);if(k=='point'){ink(c,rr(6,-9,44,17,8),skin,{lw:6,sh:0});ink(c,ov(4,0,21,20),skin,{lw:6});ink(c,ov(2,-17,8,11,.5),skin,{lw:5,sh:0})}else if(k=='open'){for(const[r,L]of[[-.5,34],[-.14,39],[.22,37],[.56,31]]){c.save();c.rotate(r);ink(c,rr(2,-8,L,16,8),skin,{lw:6,sh:0});c.restore()}ink(c,ov(0,0,20,20),skin,{lw:6,sh:0});c.fillStyle=skin;c.fill(ov(6,0,15,15));c.save();c.rotate(-1.25);ink(c,rr(4,-7,27,15,7),skin,{lw:6,sh:0});c.restore();c.fillStyle=skin;c.fill(ov(0,0,14,14))}else if(k=='thumb'){ink(c,ov(0,0,21,20),skin,{lw:6});c.save();c.rotate(-1.57);ink(c,rr(6,-9,31,17,8),skin,{lw:6,sh:0});c.restore();c.fillStyle=skin;c.fill(ov(0,0,14,13))}else{ink(c,ov(0,0,22,21),skin,{lw:6});line(c,[[9,-9],[12,0],[9,9]],4,dark(skin,.3))}c.restore()};
const limb=(a,b,len,bend)=>{const X=b[0]-a[0],Y=b[1]-a[1],d=Math.min(hypot(X,Y),len*.999)||1,h=sqrt(max(0,(len/2)**2-(d/2)**2)),mx=a[0]+X/2,my=a[1]+Y/2,u=hypot(X,Y)||1;return[mx-Y/u*h*bend,my+X/u*h*bend]};
// gestures: where the hands go. In units of the body: x from the middle, y from the feet up (B = measures of the body)
// arms(l,[0,'down'],[1.2,'up',.2]): from one gesture to the next, .2 s long, never a snap
export const arms=(l,...L)=>{let i=0;while(i<L.length-1&&l>=L[i+1][0])i++;const T=L[i][2]||.2;return i&&l<L[i][0]+T?{a:L[i-1][1],b:L[i][1],k:(l-L[i][0])/T}:L[i][1]};
const G={down:(B,s)=>[s*(B.W*.5+20),-B.hip+B.T*.12,1.57],hip:(B,s)=>[s*(B.W*.5+4),-B.hip-16,0],up:(B,s)=>[s*(B.W*.62+20),-B.sh-B.R*1.5,-1.57],wave:(B,s,l)=>[s*(B.W*.6+44+10*sin(l*11)),-B.sh-B.R*.95,-1.57+s*.35*sin(l*11)],shush:(B,s)=>[B.tx*B.R*.36+4*s,-B.hy+B.R*1.0,-1.57],chin:(B,s)=>[B.tx*B.R*.3+s*20,-B.hy+B.R*1.02,-1.57],cheek:(B,s)=>[s*B.R*.92,-B.hy+B.R*.45,-1.57],front:(B,s)=>[s*34+B.tx*30,-B.hip-B.T*.42,-.4*s],cross:(B,s)=>[-s*B.W*.24,-B.hip-B.T*.46,s>0?3.14:0],back:(B,s)=>[s*B.W*.2,-B.hip-B.T*.2,1.57],yawn:(B,s)=>[B.tx*B.R*.36+s*30,-B.hy+B.R*.62,-1.9],eyes:(B,s)=>[s*B.R*.4+B.tx*B.R*.3,-B.hy+4,-1.57],out:(B,s)=>[s*(B.W*.5+88),-B.sh+18,s>0?0:3.14],shrug:(B,s)=>[s*(B.W*.5+62),-B.sh+34,s>0?-.5:3.64],pray:(B,s)=>[s*15,-B.sh+34,-1.57],head:(B,s)=>[s*B.R*.85,-B.hy-B.R*.62,-1.57]};
const KIND={down:'fist',hip:'fist',up:'open',wave:'open',shush:'point',chin:'fist',cheek:'open',front:'fist',cross:'fist',back:'fist',yawn:'open',eyes:'open',out:'open',shrug:'open',pray:'open',head:'open'};
// o: a CAST entry with changes. pose stand|walk|run|sit|lie|crouch, ph 0..1 (one double step), t -1..1 (turn), back, r / l_: hand of the right / left side of the picture: a gesture name or [x,y,angle,kind], held: [{h:'r'|'l'|'b',f:(c)=>…,front:1}], mood, talk, look, lean, sq (squash), seat
export const measure=o=>{const[H0,R0]=sizeOf(o.age),H=o.h||H0,R=o.R||R0,rest=H-R*1.86,leg=rest*(o.age<6?.44:.5),T=rest-leg;return{H,R,leg,T,W:(o.wide||1)*(R*.98+(H-200)*.12)}};
// half a step in units: the body goes 4 of these in one double step (ph 0..1), so no foot ever slides
export const stride=o=>(o.pose=='run'?76:46)*measure(o).H/430;
export const person=(c,o,l=0)=>{const M=measure(o),{R,leg,T,W}=M,t=o.t||0,p=o.pose||'stand',ph=(o.ph||0)*Math.PI*2,run=p=='run',wk=p=='walk'||run,dr=t>=0?1:-1,sit=p=='sit',cr=p=='crouch'?.45:0,br=sin(l*2.1+(o.seed||0)*2)*2.2;
 let hip=sit?(o.seat||leg*.92):leg*(1-cr),bob=wk?-abs(sin(ph))*(run?13:7):0;const lean=(o.lean||0)+(run?.16*dr:wk?.04*dr:0),B={W,T,R,hip:hip-bob,sh:hip-bob+T*.86,hy:hip-bob+T+R*.84,tx:t};
 const hipP=s=>[s*W*.24,-B.hip],foot=s=>{if(sit){const f=o.dangle?.6:1;return[s*W*.26+dr*(abs(t)>.2?leg*.62:0),-(o.feetUp||0),0]}if(!wk)return[s*(W*.27+cr*20),0,0];const a=((ph+(s>0?0:Math.PI))/(Math.PI*2)%1+1)%1,A=stride(o);if(abs(t)<.2)return[s*W*.25,-max(0,-sin(a*Math.PI*2))*(run?46:26),0];if(a<.5)return[A*(1-4*a)*dr,0,0];const u=(a-.5)*2;return[A*(-1+2*ss(u))*dr,-sin(u*Math.PI)*(run?56:26),dr*(u<.6?.5*(1-u/.6):-.22*(u-.6)/.4)]};
 // walking: the foot on the ground moves back exactly as fast as the body goes forward
 const legw=R*.4,shoe=(x,y,a,s)=>{c.save();c.translate(x,y);c.rotate(a);const k=R/88,d=abs(t)>.2?dr:s*.55;ink(c,sp([[-24*k-(d<0?20*k:0),0],[-25*k-(d<0?18*k:0),-20*k],[-8*k,-34*k],[12*k,-33*k],[24*k+(d>0?20*k:0),-20*k],[26*k+(d>0?20*k:0),0]]),o.shoe,{lw:6});line(c,[[-25*k-(d<0?20*k:0),-4*k],[26*k+(d>0?20*k:0),-4*k]],6*k,'#fff');c.restore()};
 const leg1=s=>{const a=hipP(s),f=foot(s),an=[f[0]-(abs(t)>.2?dr*4:0),f[1]-24*R/88],L=sit?hypot(an[0]-a[0],an[1]-a[1])*1.12+leg*.25:wk||cr?hypot(leg,W*.1)*1.03:hypot(an[0]-a[0],an[1]-a[1])*1.0005,k=limb(a,an,L,(abs(t)>.2?-dr:s)*(sit?1:1));tube(c,[a,k,an],legw,o.pants);shoe(f[0],f[1],f[2]||0,s)};
 c.save();if(o.sq){c.scale(1+o.sq*.6,1-o.sq)}if(p=='lie'){c.rotate(-Math.PI/2*dr);}
 const bodyT=()=>{c.translate(0,-B.hip);c.rotate(lean);c.translate(0,B.hip)};
 const armW=R*.31,shY=-B.sh+4,H2={};
 const arm=(sd,which)=>{if(o.noArm==(sd>0?'r':'l'))return;const g=o[sd>0?'r':'l_']||(wk?null:'down');let q,kind;if(!g){const a=ph+(sd>0?Math.PI:0);q=abs(t)<.2?[sd*(W*.5+20),-B.hip-6-14*sin(a)*sd,1.57]:[sd*W*.12+cos(a)*(run?62:42)*dr*-1*-1,-B.hip-(run?46:14)-abs(cos(a))*10,run?-.6*dr:1.57];kind='fist'}else{const z=g=>typeof g=='string'?[...G[g](B,sd,l).slice(0,3),KIND[g]]:g;if(g.k!=null){const u=z(g.a),v=z(g.b),k=ss(g.k);q=[lerp(u[0],v[0],k),lerp(u[1],v[1],k),lerp(u[2]??1.57,v[2]??1.57,k)];kind=(k<.5?u[3]:v[3])||'fist'}else{q=z(g);kind=q[3]||'fist'}}
  const S=[sd*W*.4-t*W*.06,shY+12],len=(T*.86+R*.62)*(o.arm||1)*1.02;let hx=q[0],hy=q[1];const dd=hypot(hx-S[0],hy-S[1]);if(dd>len){hx=S[0]+(hx-S[0])*len/dd;hy=S[1]+(hy-S[1])*len/dd}const down=g=='down'||g=='back'||g&&g.k!=null&&(g.a=='down'||g.b=='down')&&0,L2=down?min(len,max(1,hypot(hx-S[0],hy-S[1]))*1.02):len,A=limb(S,[hx,hy],L2,1),Z=limb(S,[hx,hy],L2,-1),e=typeof q[4]=='number'?(q[4]>0?A:Z):['up','head','down','hip','cross'].includes(g)?(A[0]*sd>Z[0]*sd?A:Z):(A[1]>Z[1]?A:Z);H2[sd>0?'r':'l']=[hx,hy];
  const slv=o.top=='tee'||o.top=='jersey'||o.top=='dress',col=o.top=='vest'?o.under:o.col;if(slv){tube(c,[S,e,[hx,hy]],armW*.8,o.skin);tube(c,[S,[lerp(S[0],e[0],.62),lerp(S[1],e[1],.62)]],armW*1.12,col)}else tube(c,[S,e,[hx,hy]],armW,col);
  for(const u of o.held||[])if(u.h==(sd>0?'r':'l')&&!u.front){c.save();c.translate(hx,hy);u.f(c,l);c.restore()}
  hand(c,hx,hy,q[2]??1.57,kind,o.skin,sd*(o.flip||1));
  for(const u of o.held||[])if(u.h==(sd>0?'r':'l')&&u.front){c.save();c.translate(hx,hy);u.f(c,l);c.restore()}};
 const farS=t>0.2?1:t<-.2?-1:0,front=o.armsFront||[],isBack=sd=>o.back?!front.includes(sd):farS==sd&&!front.includes(sd)&&!(o.held||[]).some(u=>u.h==(sd>0?'r':'l'));
 c.save();if(o.cape){bodyT();ink(c,sp([[-W*.42,shY],[W*.42,shY],[W*.8+8*sin(l*5),-B.hip+T*.5],[0,-B.hip+T*.62+6*sin(l*5+1)],[-W*.8+8*sin(l*5),-B.hip+T*.5]]),o.cape)}c.restore();
 c.save();bodyT();for(const s of[1,-1])if(isBack(s))arm(s);c.restore();
 if(!o.noLegs){const a=farS||1;leg1(a);leg1(-a)}
 c.save();bodyT();
 const by=-B.hip+T*.14,sy=-B.sh-T*.06,tw=W*.5,q=sp([[-tw*.62,sy],[0,sy-6],[tw*.62,sy],[tw*.93,sy+T*.2],[tw*(1+br*.004),lerp(sy,by,.6)],[tw*.94,by],[0,by+8],[-tw*.94,by],[-tw*(1+br*.004),lerp(sy,by,.6)],[-tw*.93,sy+T*.2]]);
 if(o.skirt)ink(c,sp([[-tw*.86,by-T*.2],[tw*.86,by-T*.2],[tw*1.2,-B.hip+leg*.48],[0,-B.hip+leg*.55],[-tw*1.2,-B.hip+leg*.48]]),o.skirt);
 ink(c,q,o.col,{d:15});c.save();c.clip(q);const m=t*tw*.36;
 if(!o.back){
  if(o.top=='hoodie'){c.strokeStyle='#fff';c.lineWidth=5;c.setLineDash([9,7]);c.beginPath();c.moveTo(m,sy);c.lineTo(m,by+10);c.stroke();c.setLineDash([]);const pk=sp([[m-tw*.5,by+4],[m-tw*.42,by-T*.3],[m+tw*.42,by-T*.3],[m+tw*.5,by+4]]);ink(c,pk,dark(o.col,.08),{lw:5,sh:0});line(c,[[m,by-T*.3],[m,by]],4)}
  if(o.top=='cardigan'){ink(c,poly([[m-tw*.34,sy-8],[m+tw*.34,sy-8],[m+tw*.16,by+20],[m-tw*.16,by+20]]),o.under,{lw:5,sh:0});for(let i=0;i<3;i++){c.fillStyle='#FFD93B';c.fill(ov(m+tw*.36-i*tw*.05,sy+T*(.34+i*.24),7));c.lineWidth=3;c.strokeStyle=INK;c.stroke(ov(m+tw*.36-i*tw*.05,sy+T*(.34+i*.24),7))}}
  if(o.top=='vest'){ink(c,poly([[m-tw*.3,sy-8],[m+tw*.3,sy-8],[m,sy+T*.5]]),o.under,{lw:5,sh:0});for(let i=0;i<2;i++){c.fillStyle=o.btn||'#FFD93B';c.fill(ov(m,sy+T*(.62+i*.22),6))}}
  if(o.top=='shirt'){line(c,[[m,sy],[m,by+10]],4,dark(o.col,.35));for(let i=0;i<3;i++){c.fillStyle='#fff';c.fill(ov(m+9,sy+T*(.3+i*.25),5))}}
  if(o.top=='suit'){ink(c,poly([[m-tw*.36,sy-8],[m+tw*.36,sy-8],[m,sy+T*.62]]),'#fff',{lw:5,sh:0});ink(c,poly([[m-9,sy],[m+9,sy],[m+14,sy+T*.42],[m,sy+T*.56],[m-14,sy+T*.42]]),o.tie||'#E8463A',{lw:4,sh:0})}
  if(o.top=='jersey'||o.word)text(c,String(o.word||o.num||'7'),m,lerp(sy,by,.52),o.wsize||T*.42,'#fff',{edge:7});
  if(o.apron){ink(c,sp([[m-tw*.5,sy+T*.24],[m+tw*.5,sy+T*.24],[m+tw*.72,by+20],[m-tw*.72,by+20]]),o.apron,{lw:5,sh:0})}
  if(o.badge){ink(c,sp([[m+tw*.36,sy+T*.24],[m+tw*.54,sy+T*.32],[m+tw*.5,sy+T*.52],[m+tw*.36,sy+T*.6],[m+tw*.22,sy+T*.52],[m+tw*.18,sy+T*.32]]),'#FFD93B',{lw:4,sh:0})}
 }else if(o.word)text(c,String(o.word),0,lerp(sy,by,.5),o.wsize||T*.36,'#fff',{edge:7});
 if(o.stripe){c.fillStyle=o.stripe;c.fillRect(-tw*2,lerp(sy,by,.45),tw*4,T*.16)}
 c.restore();c.lineWidth=LW;c.strokeStyle=INK;c.stroke(q);
 if(o.top=='hoodie'){if(!o.back){ink(c,sp([[-tw*.66+m*.4,sy-2],[m*.6,sy+T*.2],[tw*.66+m*.4,sy-2],[tw*.5,sy-T*.14],[-tw*.5,sy-T*.14]]),dark(o.col,.06),{lw:6});line(c,[[m-12,sy+T*.16],[m-14,sy+T*.36]],5,'#fff');line(c,[[m+12,sy+T*.16],[m+14,sy+T*.36]],5,'#fff')}else ink(c,sp([[-tw*.62,sy-T*.08],[tw*.62,sy-T*.08],[tw*.4,sy+T*.34],[0,sy+T*.44],[-tw*.4,sy+T*.34]]),dark(o.col,.06),{lw:6})}
 if(o.scarf)ink(c,sp([[-tw*.6,sy-10],[tw*.6,sy-10],[tw*.62,sy+20],[0,sy+34],[-tw*.62,sy+20]]),o.scarf);
 const late=(o.held||[]).filter(u=>u.h=='b');
 const gn=sd=>{const g=o[sd>0?'r':'l_'];return g&&g.k!=null?(typeof g.b=='string'&&g.k>.35?g.b:g.a):g},upF=sd=>!isBack(sd)&&['shush','chin','cheek','yawn','eyes','up','wave','head'].includes(gn(sd))||front.includes(sd)||Array.isArray(o[sd>0?'r':'l_'])&&!isBack(sd)&&o[sd>0?'r':'l_'][1]<-B.sh+10;
 for(const s of[-1,1])if(!isBack(s)&&!upF(s)&&!late.length)arm(s);
 c.save();c.translate(t*R*.1,-B.hy+br*.6);c.rotate((o.tilt||0)-lean*.55);c.translate(0,0);if(o.nod)c.translate(0,o.nod*R*.12);head(c,o,R,o.back?0:t,l);c.restore();
 if(late.length){for(const u of late){c.save();c.translate(u.x??0,u.y??-B.hip-T*.42);u.f(c,l);c.restore()}for(const s of[-1,1])if(!isBack(s)&&!upF(s))arm(s)}
 for(const s of[-1,1])if(upF(s))arm(s);
 c.restore();c.restore();return{B,H2}};
// a baby (0 to 1): lying in a blanket or sitting. mood, look, and a hand that reaches (x,y)
export const baby=(c,o={},l=0)=>{const k=o.wrap!==0,R=78,cc={...CAST.you,...o};if(k){ink(c,sp([[-70,-6],[-96,-70],[-76,-128],[0,-146],[76,-128],[96,-70],[70,-6],[0,6]]),o.blanket||'#BFE6F7');line(c,[[-60,-104],[10,-60],[66,-20]],6);ink(c,sp([[-30,-96],[10,-60],[40,-104],[0,-128]]),light(o.blanket||'#BFE6F7',.35),{sh:0})}else{ink(c,sp([[-58,-4],[-70,-60],[-40,-112],[40,-112],[70,-60],[58,-4],[0,6]]),o.col||'#7ED08C');for(const s of[-1,1]){ink(c,ov(s*56,-10,30,20,s*.3),cc.skin)}}
 c.save();c.translate(0,-190+sin(l*2)*2);head(c,{...cc,hair:'none',hat:null},R,o.t||0,l);line(c,[[-6,-R*1.0],[-2,-R*1.3],[14,-R*1.42]],7,cc.hairCol);line(c,[[4,-R*.98],[14,-R*1.2],[30,-R*1.24]],7,cc.hairCol);c.restore();
 for(const[s,g]of[[-1,o.l_],[1,o.r]]){const q=g||(k?null:[s*76,-52]);if(q){tube(c,[[s*48,-96],[lerp(s*48,q[0],.5)+s*8,lerp(-96,q[1],.5)+8],[q[0],q[1]]],24,k?light(o.blanket||'#BFE6F7',.35):o.col||'#7ED08C');hand(c,q[0],q[1],q[2]??-1.57,q[3]||'open',cc.skin,s)}}};
