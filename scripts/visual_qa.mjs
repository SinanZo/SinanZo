// Read-only Chromium visual evidence: Node 22+, installed browser, no credentials.
import fs from 'node:fs/promises';
import {spawn, spawnSync} from 'node:child_process';
import os from 'node:os';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

const root=process.cwd(), out=path.resolve(process.argv[2]||'browser-evidence');
const widths=[320,375,390,768,1024,1440,1920], themes=['light','dark'], height=900;
const sha=process.env.GITHUB_SHA||spawnSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).stdout.trim();
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const assets=[
 ['banners/header-dark.svg','banners/header-light.svg','Executive identity'],
 ['projects/jawareer.svg','projects/jawareer-light.svg','Jawareer'],
 ['projects/sooqtafahom.svg','projects/sooqtafahom-light.svg','SooqTafahom'],
 ['projects/profile-automation.svg','projects/profile-automation-light.svg','Profile automation'],
 ['activity/public-stats.svg','activity/public-stats-light.svg','Public statistics']
];
const report={revision:sha,browser:null,widths,themes,signedIn:'NOT_RUN: no authorized browser session',rows:[],svg:[],external:[]};
await fs.mkdir(out,{recursive:true});
const tmp=await fs.mkdtemp(path.join(os.tmpdir(),'p13-chrome-'));
let chrome,ws,seq=0, startupError='', startupStderr='';
const pending=new Map();
const binary=process.env.CHROME_BIN||['google-chrome-stable','google-chrome','chromium','chromium-browser'].find(x=>spawnSync('which',[x]).status===0);
async function cdp(method,params={}){
 const id=++seq;
 return new Promise((resolve,reject)=>{
  const timer=setTimeout(()=>{pending.delete(id);reject(new Error('CDP timeout: '+method));},15000);
  pending.set(id,{resolve:v=>{clearTimeout(timer);resolve(v);},reject:e=>{clearTimeout(timer);reject(e);}});
  ws.send(JSON.stringify({id,method,params}));
 });
}
async function evaluate(expression){
 const x=await cdp('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
 if(x.exceptionDetails)throw new Error('Browser evaluation failed');
 return x.result.value;
}
async function viewport(width,theme){
 await cdp('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});
 await cdp('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:theme}]});
}
async function navigate(url){
 const n=await cdp('Page.navigate',{url});
 if(n.errorText)throw new Error('Navigation failed: '+n.errorText);
 for(let i=0;i<40;i++){try{if(await evaluate('document.readyState === "complete"'))break;}catch{}await sleep(250);}
 await evaluate('document.fonts.ready.then(()=>true)').catch(()=>false);
 await sleep(400);
}
async function screenshot(name,full=false){
 const options={format:'png',captureBeyondViewport:full};
 if(full){
  const size=(await cdp('Page.getLayoutMetrics')).cssContentSize;
  if(size.height>16000||size.width>2200)return null;
  options.clip={x:0,y:0,width:size.width,height:size.height,scale:1};
 }
 const shot=await cdp('Page.captureScreenshot',options), filename=name+'.png';
 await fs.writeFile(path.join(out,filename),Buffer.from(shot.data,'base64'));
 return filename;
}
function inspectPage(){
 const candidates=[...document.querySelectorAll('article.markdown-body, .markdown-body')];
 const area=document.querySelector('#asset-gallery')||candidates.find(a=>a.querySelector('img')&&/Sinan|Jawareer|SooqTafahom/i.test(a.innerText));
 const root=document.documentElement;
 if(!area)return {found:false,title:document.title,url:location.href,viewport:innerWidth};
 const box=area.getBoundingClientRect();
 const images=[...area.querySelectorAll('img')].map(i=>{
  const r=i.getBoundingClientRect(),src=decodeURIComponent(i.currentSrc||i.src);
  return {loaded:i.complete&&i.naturalWidth>0,alt:i.getAttribute('alt')||'',src:src.split('/').pop(),width:Math.round(r.width),height:Math.round(r.height),overflow:r.right>box.right+2||r.left<box.left-2};
 });
 const links=[...area.querySelectorAll('a[href]')];
 const missingNames=links.filter(a=>!(a.innerText.trim()||a.getAttribute('aria-label')||a.getAttribute('title')||a.querySelector('img[alt]:not([alt=""])')||a.classList.contains('anchor'))).length;
 const brokenAnchors=links.filter(a=>a.getAttribute('href').startsWith('#')).filter(a=>{
  const id=decodeURIComponent(a.getAttribute('href').slice(1));
  return id&&!document.getElementById(id)&&!document.getElementById('user-content-'+id);
 }).map(a=>a.getAttribute('href'));
 const bg=getComputedStyle(document.body).backgroundColor;
 const rgb=bg.match(/[\d.]+/g)?.slice(0,3).map(Number)||[];
 const dark=rgb.length===3&&rgb.reduce((a,b)=>a+b,0)/3<128;
 return {found:true,title:document.title,url:location.href,viewport:innerWidth,
  colorMode:root.getAttribute('data-color-mode'),background:bg,actualTheme:dark?'dark':'light',
  docScroll:root.scrollWidth,areaWidth:Math.round(box.width),areaScroll:area.scrollWidth,
  images,links:links.length,missingNames,brokenAnchors,
  headings:[...area.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h=>Number(h.tagName.slice(1))),
  rtl:[...area.querySelectorAll('[dir="rtl"]')].length,
  resourceTiming:performance.getEntriesByType('resource').filter(x=>x.initiatorType==='img').map(x=>({durationMs:Math.round(x.duration),transferBytes:x.transferSize})),
  codeOverflow:[...area.querySelectorAll('pre')].filter(p=>p.scrollWidth>p.clientWidth+1).length};
}
function firstFocus(){
 const a=[...document.querySelectorAll('article.markdown-body a[href],.markdown-body a[href],#asset-gallery a[href]')].find(x=>x.getBoundingClientRect().width>0);
 if(!a)return false;a.focus();window.__p13first=a;return document.activeElement===a;
}
function focusResult(){
 const a=document.activeElement;
 return {focusable:true,tabMoved:!!a&&a!==document.body&&a!==window.__p13first,tag:a?.tagName,outline:a?getComputedStyle(a).outlineStyle:null};
}
async function keyboard(){
 if(!await evaluate('('+firstFocus.toString()+')()'))return {focusable:false,tabMoved:false};
 await cdp('Input.dispatchKeyEvent',{type:'keyDown',key:'Tab',code:'Tab',windowsVirtualKeyCode:9});
 await cdp('Input.dispatchKeyEvent',{type:'keyUp',key:'Tab',code:'Tab',windowsVirtualKeyCode:9});
 return evaluate('('+focusResult.toString()+')()');
}
async function matrix(label,url){
 for(const theme of themes){
  let navError=null;
  try{await viewport(widths[0],theme);await navigate(url);}catch(e){navError=e.message;}
  for(const width of widths){
   const row={target:label,width,theme,status:'BLOCKED'};
   try{
    await viewport(width,theme);await sleep(150);await evaluate('window.scrollTo(0,0)');
    if(navError)row.error=navError;
    else{
     row.metrics=await evaluate('('+inspectPage.toString()+')()');
     if(row.metrics.found){
      row.keyboard=await keyboard();await evaluate('window.scrollTo(0,0)');
      const m=row.metrics;
      row.status=m.actualTheme!==theme?'THEME_MISMATCH':
       m.images.some(i=>!i.loaded||!i.alt||i.overflow)||m.missingNames||m.brokenAnchors.length||m.areaScroll>m.areaWidth+2?'FINDINGS':'OBSERVED';
     }else row.error='Profile-owned content not found';
    }
    row.screenshot=await screenshot(label+'-'+width+'-'+theme);
    if(row.metrics?.found)row.fullPage=await screenshot(label+'-'+width+'-'+theme+'-full',true);
   }catch(e){row.error=e.message;row.status='BLOCKED';}
   report.rows.push(row);
   console.log('P13 '+label+' '+width+' '+theme+' '+row.status+' screenshot='+Boolean(row.screenshot));
  }
 }
}
function svgMetrics(){
 const svg=document.querySelector('svg');if(!svg)return {found:false};
 const v=svg.viewBox.baseVal;
 const texts=[...svg.querySelectorAll('text')].map(t=>{const b=t.getBBox();return {x:b.x,y:b.y,w:b.width,h:b.height};});
 const clipped=texts.filter(b=>b.x<0||b.y<0||b.x+b.w>v.width+.5||b.y+b.h>v.height+.5).length;
 let overlap=0;
 for(let i=0;i<texts.length;i++)for(let j=i+1;j<texts.length;j++){const a=texts[i],b=texts[j];if(a.x<b.x+b.w&&a.x+a.w>b.x&&a.y<b.y+b.h&&a.y+a.h>b.y)overlap++;}
 return {found:true,texts:texts.length,clipped,overlap};
}
try{
 if(!binary)throw new Error('Chromium executable unavailable');
 chrome=spawn(binary,['--headless=new','--disable-dev-shm-usage','--no-sandbox','--no-first-run','--no-default-browser-check','--disable-gpu','--remote-debugging-port=0','--remote-debugging-address=127.0.0.1','--user-data-dir='+path.join(tmp,'profile'),'about:blank'],{stdio:['ignore','ignore','pipe']});
 chrome.on('error',e=>{startupError=e.code||e.name;});
 chrome.stderr.on('data',b=>{startupStderr=(startupStderr+b.toString()).slice(-3000);});
 let port;
 for(let i=0;i<200;i++){try{port=(await fs.readFile(path.join(tmp,'profile','DevToolsActivePort'),'utf8')).split('\n')[0];break;}catch{if(startupError||chrome.exitCode!==null)break;await sleep(100);}}
 if(!port){report.startup={binary:path.basename(binary),exitCode:chrome.exitCode,error:startupError||null,stderr:startupStderr};throw new Error('Chromium DevTools unavailable');}
 const endpoint='http://127.0.0.1:'+port;
 report.browser=await (await fetch(endpoint+'/json/version')).json().then(x=>x.Browser);
 const tab=await (await fetch(endpoint+'/json/new?about:blank',{method:'PUT'})).json();
 ws=new WebSocket(tab.webSocketDebuggerUrl);
 await new Promise((resolve,reject)=>{ws.addEventListener('open',resolve,{once:true});ws.addEventListener('error',reject,{once:true});});
 ws.addEventListener('message',event=>{const m=JSON.parse(event.data);if(!m.id)return;const p=pending.get(m.id);if(!p)return;pending.delete(m.id);m.error?p.reject(new Error(m.error.message)):p.resolve(m.result);});
 await cdp('Page.enable');
 const html='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>P13 local SVG gallery</title><style>body{margin:0;background:#fff;color:#24292f;font:16px Arial,sans-serif}main{max-width:640px;margin:auto;padding:16px;overflow-wrap:anywhere}img{max-width:100%;width:100%;height:auto;display:block}a{color:#0969da}@media(prefers-color-scheme:dark){body{background:#0d1117;color:#f0f6fc}a{color:#58a6ff}}</style><main id="asset-gallery"><h1>Local SVG gallery — not GitHub</h1>'+assets.map(([d,l,title])=>'<h2>'+title+'</h2><picture><source media="(prefers-color-scheme: dark)" srcset="'+pathToFileURL(path.join(root,'assets',d)).href+'"><source media="(prefers-color-scheme: light)" srcset="'+pathToFileURL(path.join(root,'assets',l)).href+'"><img alt="'+title+'" src="'+pathToFileURL(path.join(root,'assets',d)).href+'"></picture>').join('')+'<p><a href="#asset-gallery">Back to gallery</a></p></main>';
 const gallery=path.join(tmp,'gallery.html');await fs.writeFile(gallery,html);
 await matrix('local-assets',pathToFileURL(gallery).href);
 for(const [d,l] of assets)for(const asset of [d,l]){
  await viewport(640,'light');
  try{await navigate(pathToFileURL(path.join(root,'assets',asset)).href);
   const metrics=await evaluate('('+svgMetrics.toString()+')()');
   report.svg.push({asset,...metrics});console.log('P13 SVG '+asset+' '+JSON.stringify(metrics));
  }catch(e){report.svg.push({asset,error:e.message});}
 }
 if(process.env.P13_LOCAL_ONLY!=='1'){
  await matrix('live-profile','https://github.com/SinanZo');
  if(/^[a-f0-9]{40}$/.test(sha))await matrix('candidate-readme','https://github.com/SinanZo/SinanZo/blob/'+sha+'/README.md');
  const destinations=['https://jawareer.info','https://jawareer.com','https://sooqtafahom.com','https://www.linkedin.com/in/sinan-zuaiter/','https://github.com/SinanZo','https://github.com/SinanZo/SinanZo/actions'];
  report.external=await Promise.all(destinations.map(async url=>{try{const r=await fetch(url,{signal:AbortSignal.timeout(8000),redirect:'follow'});await r.body?.cancel();return {url,http:r.status,finalHost:new URL(r.url).hostname};}catch(e){return {url,status:'UNVERIFIED',reason:e.name};}}));
  for(const x of report.external)console.log('P13 URL '+JSON.stringify(x));
 }
}catch(e){report.error=e.message;}
finally{
 await fs.writeFile(path.join(out,'report.json'),JSON.stringify(report,null,2));
 if(ws)ws.close();if(chrome)chrome.kill();
 await sleep(200);await fs.rm(tmp,{recursive:true,force:true,maxRetries:3,retryDelay:100}).catch(()=>{});
}
const local=report.rows.filter(x=>x.target==='local-assets');
const localPass=local.length===14&&local.every(x=>x.status==='OBSERVED')&&report.svg.length===10&&report.svg.every(x=>x.found&&!x.clipped&&!x.overlap);
console.log('P13 local browser evidence: '+(localPass?'PASS':'FAIL_OR_BLOCKED')+'; live/candidate results are separate in report.json');
if(!localPass)process.exitCode=1;
