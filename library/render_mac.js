// Renders on the owner's Mac without a click: Electron inside the Mac's Linux side, 4 cores.
// electron --no-sandbox --ozone-platform=headless --headless render_mac.js work DIR VIDEO FROM TO SECONDS   (fills DIR with small pieces, stops after SECONDS)
// … stills OUT.jpg VIDEO 12@.5   |   film OUT.mp4 VIDEO T0 T1
const{app,BrowserWindow}=require('electron'),http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const a=process.argv.slice(process.argv.findIndex(x=>x.endsWith('render_mac.js'))+1),[mode,out,vid]=a,ROOT=path.resolve(__dirname,'..');
for(const[k,v]of[['use-angle','swiftshader'],['enable-unsafe-swiftshader',''],['ignore-gpu-blocklist',''],['ozone-platform','headless'],['disable-dev-shm-usage',''],['force-color-profile','srgb']])v?app.commandLine.appendSwitch(k,v):app.commandLine.appendSwitch(k);
app.setPath('userData',path.join(require('os').tmpdir(),'el'+process.pid));
const MT={'.js':'text/javascript','.html':'text/html','.json':'application/json','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const f=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);r.end()}else{r.writeHead(200,{'content-type':MT[path.extname(f)]||'application/octet-stream'});r.end(b)}})});
app.whenReady().then(()=>srv.listen(0,'127.0.0.1',async()=>{try{
 const w=new BrowserWindow({show:false,width:800,height:600,webPreferences:{backgroundThrottling:false,offscreen:false}});w.webContents.on('console-message',e=>{if(e.level=='error'&&!/404/.test(e.message))console.log('LOG',e.message.slice(0,400))});
 await w.loadURL(`http://127.0.0.1:${srv.address().port}/library/video.html?v=${vid}`);const js=s=>w.webContents.executeJavaScript(s);
 for(let i=0;i<600&&!(await js('window.ok||0'));i++)await new Promise(r=>setTimeout(r,200));
 const B=s=>Buffer.from(s.split(',')[1],'base64');
 if(mode=='stills'){let i=0;for(const s of a.slice(3)){const[id,u]=s.split('@'),t=Date.now();fs.writeFileSync(out.replace('.jpg',`_${i++}.jpg`),B(await js(`still(${+id},${+u})`)));console.log(s,Date.now()-t,'ms')}}

 else if(mode=='work'){const[,,,f0,f1,sec]=a,end=Date.now()+sec*1e3,tl=JSON.parse(fs.readFileSync(`${ROOT}/videos/${vid}/timeline.json`)),C=[];fs.mkdirSync(out,{recursive:true});
  for(const q of tl){let i=Math.round(q.t0*24);const e=Math.round(q.t1*24);while(i<e){const n=Math.min(e-i,e-i<96&&e-i>60?Math.ceil((e-i)/2):60);if(i>=+f0&&i<+f1)C.push([i,n]);i+=n}}
  let done=0,per=600;for(const[i,n]of C){const k=`${out}/${String(i).padStart(6,'0')}`;if(fs.existsSync(k+'.mp4'))continue;if(Date.now()+n*Math.min(per,650)*1.1>end)break;try{fs.mkdirSync(k+'.lock')}catch{continue}
   const T=Date.now(),ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',k+'.t.mp4'],{stdio:['pipe','inherit','inherit']});
   for(let f=0;f<n;f++)if(!ff.stdin.write(B(await js(`shot(${(i+f)/24}+1e-4)`))))await new Promise(r=>ff.stdin.once('drain',r));
   ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(!c){fs.renameSync(k+'.t.mp4',k+'.mp4');done+=n}fs.rmSync(k+'.lock',{recursive:true,force:true});per=(Date.now()-T)/n}
  console.log('WORKED',done,'frames,',Math.round(per),'ms a frame')}
 else{const t0=+a[3],t1=+a[4],n=Math.round((t1-t0)*24),tmp=out.replace('.mp4','_t.mp4'),T=Date.now();
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','19','-preset','veryfast','-g','48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],{stdio:['pipe','inherit','inherit']});
  for(let f=0;f<n;f++){if(!ff.stdin.write(B(await js(`shot(${t0+f/24})`))))await new Promise(r=>ff.stdin.once('drain',r));if(f%120==119)console.log(f+1,'/',n,Math.round((Date.now()-T)/1000),'s')}
  ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c)throw Error('ffmpeg '+c);fs.renameSync(tmp,out);console.log('DONE',out,Math.round((Date.now()-T)/1000),'s')}
 app.exit(0)}catch(e){console.log('ERR',String(e.stack||e).slice(0,600));app.exit(1)}}));
