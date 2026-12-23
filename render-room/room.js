// render room: waits for a job, draws every frame, encodes it on the graphics chip, writes an MP4, offers it for saving
import{Muxer,ArrayBufferTarget}from'./lib/mp4-muxer.js';
const $=i=>document.getElementById(i),NAMES=['Night kitchen','The result','Newspaper','Breakfast','The wrist','Headlights','His face'];
const FN={'League Gothic':'league-gothic-latin-400-normal','Oswald':'oswald-latin-700-normal','Homemade Apple':'homemade-apple-latin-400-normal'};
const say=s=>$('say').textContent=s,tick=()=>new Promise(r=>{const m=new MessageChannel;m.port1.onmessage=()=>r();m.port2.postMessage(0)});
let mod,db=null,busy=false,file=null,job=null;
const note=async f=>{if(!db||!job)return;try{await db.doc('jobs/'+job).update({...f,at:new Date().toISOString()})}catch(e){console.error('job note',e)}};
const boot=async()=>{const N=await import('./kit.js');N.init();for(const n in FN){const f=new FontFace(n,`url(fonts/${FN[n]}.woff2)`);await f.load();document.fonts.add(f)}mod=await import('./scenes.js')};
const render=async(name)=>{const K=$('k').getContext('2d'),T=mod.T0,fps=24,W=1920,H=1080;$('rows').textContent='';$('out').textContent='';
 const bars=NAMES.map(n=>{const r=document.createElement('div');r.className='row';r.innerHTML='<span></span><div class="bar"><i></i></div><span></span>';r.children[0].textContent=n;$('rows').append(r);return r});
 const cfg={codec:'avc1.640028',width:W,height:H,bitrate:9e6,framerate:fps,hardwareAcceleration:'prefer-hardware'};if(!('VideoEncoder'in window))throw Error('this browser has no video encoder');if(!(await VideoEncoder.isConfigSupported(cfg)).supported)cfg.hardwareAcceleration='no-preference';
 const mux=new Muxer({target:new ArrayBufferTarget(),video:{codec:'avc',width:W,height:H,frameRate:fps},fastStart:'in-memory'});let bad=null;const en=new VideoEncoder({output:(c,m)=>mux.addVideoChunk(c,m),error:e=>bad=e});en.configure(cfg);
 const t0=performance.now();let F=0;for(let s=0;s<7;s++){say('Preparing '+NAMES[s].toLowerCase()+'…');await note({status:'rendering',scene:s+1});await tick();const n=Math.round((T[s+1]-T[s])*fps),a=performance.now();
  for(let f=0;f<n;f++,F++){if(bad)throw bad;mod.draw(K,T[s]+f/fps);const v=new VideoFrame($('k'),{timestamp:Math.round(F/fps*1e6),duration:Math.round(1e6/fps)});en.encode(v,{keyFrame:F%48==0});v.close();while(en.encodeQueueSize>6)await tick();if(f%6==0){bars[s].querySelector('i').style.width=100*f/n+'%';say(`Rendering ${NAMES[s].toLowerCase()}: frame ${f} of ${n}`);await tick()}}
  bars[s].querySelector('i').style.width='100%';bars[s].children[2].textContent=((performance.now()-a)/1e3).toFixed(1)+' s'}
 await en.flush();mux.finalize();const blob=new Blob([mux.target.buffer],{type:'video/mp4'});return{name,blob,frames:F,seconds:+((performance.now()-t0)/1e3).toFixed(1)}};
const keep=async()=>{const d=window.claude?.use?await window.claude.use('downloads'):null;if(!d){say('This browser cannot save files from here.');await note({status:'not saved',why:'downloads unavailable'});return}
 say('Saving '+file.name+'…');await note({status:'saving'});try{const r=await d.save({filename:file.name,data:file.blob});say('Saved '+file.name+'.');$('keep').hidden=true;await note({status:'saved',saved:JSON.stringify(r??null).slice(0,300)})}catch(e){say('Not saved yet: '+(e.message||e));$('keep').hidden=false;await note({status:'not saved',why:String(e.code||'')+' '+String(e.message||e)})}};
const run=async name=>{busy=true;$('go').disabled=true;$('keep').hidden=true;document.title='Rendering';try{file=await render(name);const mb=+(file.blob.size/1e6).toFixed(1);await note({status:'rendered',mb,seconds:file.seconds,frames:file.frames});document.title='Rendered';await keep()}catch(e){console.error(e);say('The render stopped: '+e.message);await note({status:'failed',why:String(e.stack||e).slice(0,600)})}job=null;busy=false;$('go').disabled=false};
$('keep').onclick=()=>keep();$('go').onclick=()=>{if(!busy)run('Test render.mp4')};
try{await boot();$('go').textContent='Render the DNA clip';$('go').disabled=false;say('Ready and waiting for a job.');
 db=window.claude?.use?await window.claude.use('db'):null;if(!db)say('Ready. Jobs cannot be read here, so use the button.');
 else db.collection('jobs').onSnapshot(s=>{if(busy)return;const q=s.docs.map(d=>({id:d.id,...d.data()})).filter(d=>d.status=='queued').sort((a,b)=>String(a.id).localeCompare(String(b.id)))[0];if(q){job=q.id;run(String(q.file||'Render.mp4').replace(/[^\w. -]/g,''))}})
}catch(e){console.error(e);say('This page could not start: '+e.message)}
