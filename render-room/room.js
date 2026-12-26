// Render room: waits for a job, draws every frame on the graphics chip, encodes it, offers one MP4 for saving.
// Job document jobs/<id>: {status:'queued', video:'channels/last-to-know/videos/002-night-guard' (what where.py says), file:'Video 2.mp4', t0?, t1? (seconds), save?:false, peek?:[seconds], mbit?}
// set:'shorts_full' takes the parts of that folder instead of shorts/
// tall:1 draws the Shorts of the video (1080x1920): part 1, its last card for YouTube, its last card for Instagram, part 2 …, all in one file
import{Muxer,StreamTarget}from'./lib/mp4-muxer.js';
const $=i=>document.getElementById(i),FPS=24;
const FN={'League Gothic':'league-gothic-latin-400-normal','Oswald':'oswald-latin-700-normal','Homemade Apple':'homemade-apple-latin-400-normal'};
const say=s=>$('say').textContent=s,tick=()=>new Promise(r=>{const m=new MessageChannel;m.port1.onmessage=()=>r();m.port2.postMessage(0)});
const err=[];addEventListener('error',e=>err.push(e.message));addEventListener('unhandledrejection',e=>err.push(String(e.reason)));
let M=null,PS=null,S=null,TL=null,vid=null,db=null,busy=false,file=null,job=null;
const note=async f=>{if(!db||!job)return;try{await db.doc('jobs/'+job).update({...f,at:new Date().toISOString()})}catch(e){console.error('job note',e)}};
const json=async u=>{const r=await fetch(u);if(!r.ok)throw Error(u+' '+r.status);return r.json()};
// one video per page load: shots register by number, so another video needs a fresh page
const boot=async(v,tall,set='shorts')=>{const me=v+(tall?set:'');if(vid==me)return;if(vid){location.reload();await new Promise(()=>{})}
 say('Loading the scenes…');for(const n in FN){const f=new FontFace(n,`url(library/fonts/${FN[n]}.woff2)`);await f.load();document.fonts.add(f)}
 S=await import('./library/stage.js');S.N.init();if(tall){M=await import('./library/tall.js');M.open($('k'));$('k').style.aspectRatio='9/16';$('k').style.width='min(100%,360px)'}S.setChannel(await json(`./${v}/../../channel.json`));TL=await json(`./${v}/timeline.json`);S.setTimeline(TL);const opt=async f=>{try{return await json(`./${v}/${f}`)}catch(e){return null}};S.setOld(await opt('timeline_v1.json'));S.setTags(await opt('tags.json'));
 for(const p of await json(`./${v}/scenes/parts.json`))await import(`./${v}/scenes/${p}`);
 if(tall){await import(`./${v}/scenes/tall.js`);PS=[];for(let n=1;n<=9;n++){const p=await opt(`${set}/p${n}.json`);if(!p)break;PS.push(p)}if(!PS.length)throw Error('no parts found')}
 vid=me};
const render=async j=>{const G=j.tall?M.list(PS):null,W=G?1080:1920,H=G?1920:1080,K=$('k').getContext('2d'),total=G?G.L.length/FPS:S.total(),a=Math.round((j.t0||0)*FPS),b=Math.round(Math.min(j.t1||total,total)*FPS),n=b-a;
 const have=G?null:new Set(S.has().map(String)),miss=G?[]:TL.filter(q=>q.t1*FPS>a&&q.t0*FPS<b&&!have.has(String(q.id))&&!(q.src!=null&&have.has(String(q.src)))).map(q=>q.id);if(miss.length)throw Error('scenes not drawn yet: '+miss.join(', '));
 const cuts=G?G.cut:new Set(TL.map(q=>Math.round(q.t0*FPS))),peek=new Map((j.peek||[]).map(t=>[Math.round(t*FPS),t])),peeks={};
 if(!('VideoEncoder'in window))throw Error('this browser has no video encoder');
 const cfg={codec:'avc1.640028',width:W,height:H,bitrate:(j.mbit||8)*1e6,framerate:FPS,hardwareAcceleration:'prefer-hardware'};if(!(await VideoEncoder.isConfigSupported(cfg)).supported)cfg.hardwareAcceleration='no-preference';
 // the file is kept in pieces, so a long film never needs one huge block of memory
 // and every finished piece but the first (its header is written last) goes out of the page's memory into a Blob
 const parts=[],len=c=>c.size??c.length;let end=0;const put=(d,p)=>{if(p==end){parts.push(d.slice());end+=d.length;const i=parts.length-3;if(i>0&&!(parts[i]instanceof Blob))parts[i]=new Blob([parts[i]]);return}if(p>end)throw Error('gap in the file');let o=0;for(const c of parts){const x=Math.max(p,o),y=Math.min(p+d.length,o+len(c));if(x<y){if(c instanceof Blob)throw Error('late change in a finished piece');c.set(d.subarray(x-p,y-p),x-o)}o+=len(c)}if(p+d.length>end){parts.push(d.slice(end-p));end=p+d.length}};
 const mux=new Muxer({target:new StreamTarget({onData:put,chunked:true,chunkSize:2**24}),video:{codec:'avc',width:W,height:H,frameRate:FPS},fastStart:false});
 let bad=null;const en=new VideoEncoder({output:(c,m)=>mux.addVideoChunk(c,m),error:e=>bad=e});en.configure(cfg);
 const T=performance.now();let last=0;
 for(let f=0;f<n;f++){if(bad)throw bad;G?M.frame(...G.L[a+f]):S.draw(K,(a+f)/FPS+1e-4);
  if(peek.has(a+f)){const c=document.createElement('canvas');c.width=G?270:640;c.height=G?480:360;c.getContext('2d').drawImage(K.canvas,0,0,c.width,c.height);peeks[String(peek.get(a+f)).replace('.','_')]=c.toDataURL('image/jpeg',.7)}
  const v=new VideoFrame(K.canvas,{timestamp:Math.round(f/FPS*1e6),duration:Math.round(1e6/FPS)});en.encode(v,{keyFrame:f%48==0||cuts.has(a+f)});v.close();
  while(en.encodeQueueSize>6)await tick();
  if(f%8==0){const s=(performance.now()-T)/1e3,left=f?s/f*(n-f):0;$('bar').style.width=100*f/n+'%';say(f<48?'Drawing…':`Drawing. About ${left>90?Math.round(left/60)+' minutes':Math.max(5,Math.round(left/5)*5)+' seconds'} left.`);if(s-last>8){last=s;note({done:f,frames:n,fps:+(f/s).toFixed(1)})}await tick()}}
 await en.flush();if(bad)throw bad;mux.finalize();$('bar').style.width='100%';
 return{name:String(j.file||'Render.mp4').replace(/[^\w. ()-]/g,''),blob:new Blob(parts,{type:'video/mp4'}),frames:n,seconds:+((performance.now()-T)/1e3).toFixed(1),peeks}};
const keep=async()=>{const d=window.claude?.use?await window.claude.use('downloads'):null;$('keep').hidden=false;if(!d){say('This browser cannot save files from here.');await note({status:'not saved',why:'downloads unavailable'});return}
 say('The video is ready. Press Save.');await note({status:'saving'});try{const r=await d.save({filename:file.name,data:file.blob});say('Saved '+file.name+' in Downloads.');$('keep').hidden=true;await note({status:'saved',saved:JSON.stringify(r??null).slice(0,300)})}catch(e){say('Not saved yet. Press the button to try again.');await note({status:'not saved',why:String(e.code||'')+' '+String(e.message||e)})}};
const run=async j=>{busy=true;job=j.id;$('keep').hidden=true;document.title='Rendering';let lock=null;try{lock=await navigator.wakeLock?.request('screen')}catch{}
 try{err.length=0;await note({status:'rendering'});await boot(j.video,j.tall,j.set);file=await render(j);await note({status:'rendered',mb:+(file.blob.size/1e6).toFixed(1),seconds:file.seconds,frames:file.frames,fps:+(file.frames/file.seconds).toFixed(1),peeks:file.peeks,errors:err.slice(0,8).join(' | ').slice(0,800)});document.title='Rendered';if(j.save===false)say('Test finished.');else await keep()}
 catch(e){console.error(e);say('The render stopped: '+e.message);await note({status:'failed',why:String(e.stack||e).slice(0,800),errors:err.join(' | ').slice(0,400)})}
 try{await lock?.release()}catch{}document.title='Render room';busy=false;next()};
let Q=[];const next=()=>{if(busy)return;const j=Q.find(x=>x.status=='queued'&&x.id!=job);if(j)run(j)};
$('keep').onclick=()=>keep();
try{db=window.claude?.use?await window.claude.use('db'):null;
 if(!db)say('Open this page in Claude: the jobs cannot be read here.');
 else{say('Ready. The next video starts by itself.');db.collection('jobs').onSnapshot(s=>{Q=s.docs.map(d=>({id:d.id,...d.data()})).sort((a,b)=>String(a.id).localeCompare(String(b.id)));next()})}
}catch(e){console.error(e);say('This page could not start: '+e.message)}
