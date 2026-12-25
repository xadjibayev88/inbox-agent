// node ugc/render.mjs <reel> sheet|video — brauzerda chizilgan kadrlarni varaq yoki mp4 qiladi. Ish papkasi: $UGC_WORK
import {spawn} from 'node:child_process';import {createRequire} from 'node:module';import {createServer} from 'node:http';import {readFileSync,writeFileSync,existsSync} from 'node:fs';import {extname,join,normalize} from 'node:path';
const {chromium}=createRequire(import.meta.url)('playwright');const [,,name,mode]=process.argv;const here=new URL('.',import.meta.url).pathname,WORK=process.env.UGC_WORK;
const T={'.js':'text/javascript','.html':'text/html; charset=utf-8','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp','.jpg':'image/jpeg','.woff2':'font/woff2'};
const srv=createServer((q,r)=>{const u=normalize(decodeURIComponent(q.url.split('?')[0]));const f=u.startsWith('/w/')?join(WORK,u.slice(3)):join(here,u);try{const d=readFileSync(f);r.writeHead(200,{'content-type':T[extname(f)]??'application/octet-stream'});r.end(d)}catch{r.writeHead(404);r.end()}}).listen(0,'127.0.0.1');
await new Promise(r=>srv.once('listening',r));
const b=await chromium.launch();const open=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('XATO',e.message));await p.goto(`http://127.0.0.1:${srv.address().port}/reel.html`);await p.waitForFunction('window.ready',null,{timeout:60000});return p};
const p=await open();
const R=await p.evaluate(n=>window.plan[n],name);const buf=s=>Buffer.from(s.split(',')[1],'base64');
const shot=(i,q,pg=p)=>pg.evaluate(async([n,i,q])=>{i<0?await window.cover(n):await window.frame(n,i);return window.jpg(q)},[name,i,q]);
const out=f=>join(WORK,'out',`${name}${f}`);writeFileSync(out('-muqova.jpg'),buf(await shot(-1,.94)));
if(mode==='sheet'){
  const S=new Set([2,Math.round(R.hookEnd/2),R.hookEnd-8]);for(const c of R.caps)if(c[2]>R.hookEnd)S.add(Math.round(Math.max(c[1],R.hookEnd)*.4+c[2]*.6));for(const e of R.ev)if(e[1]>R.hookEnd)S.add(e[1]+4);S.add(R.end+14);S.add(R.total-6);
  for(const c of R.clips)if(c[0]==='count')S.add(c[1]+20);
  // varaqqa 34 kadr sig'adi: ko'p bo'lsa, oxiri kesilmaydi, bir tekis siyraklashadi
  const A=[...S].filter(i=>i<R.total).sort((a,b)=>a-b),N=Math.min(34,A.length),L=[-1,...Array.from({length:N},(_,i)=>A[Math.round(i*(A.length-1)/(N-1))])],im=[];for(const i of L)im.push([i,await shot(i,.8)]);
  const s=await b.newPage({viewport:{width:1640,height:100}});await s.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(7,1fr);gap:4px;background:#999">${im.map(([i,x])=>`<div style="position:relative"><img style="width:100%;display:block" src="${x}"><b style="position:absolute;left:2px;bottom:2px;font:14px sans-serif;background:#fff;padding:1px 4px">${i<0?'MUQOVA':(i/30).toFixed(1)+' s'}</b></div>`).join('')}`);
  await s.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));await s.screenshot({path:out('-sheet.jpg'),fullPage:true,type:'jpeg',quality:84})}
else{const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',out('.wav'),'-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-profile:v','high','-preset','medium','-crf','18','-threads','2','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',out('.mp4')],{stdio:['pipe','inherit','inherit']});const done=new Promise(r=>ff.on('close',r));
  const P=[p];while(P.length<(+process.env.UGC_PAGES||1))P.push(await open());   // yadrolar bo'sh bo'lsa, kadrlar bir nechta sahifada parallel chiziladi
  for(let i=0;i<R.total;i+=P.length)for(const x of await Promise.all(P.slice(0,R.total-i).map((pg,k)=>shot(i+k,.95,pg))))if(!ff.stdin.write(buf(x)))await new Promise(r=>ff.stdin.once('drain',r));ff.stdin.end();if(await done)throw new Error('ffmpeg');console.log(name,R.total)}
await b.close();srv.close();
