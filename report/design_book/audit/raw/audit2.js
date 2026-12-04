const puppeteer=require('./tools/node_modules/puppeteer-core');const fs=require('fs');
const CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function open(b,p,w,th,h=900){const pg=await b.newPage();await pg.setViewport({width:w,height:h});
 await pg.evaluateOnNewDocument(t=>{try{localStorage.setItem('btrt-theme',t)}catch(e){}},th);
 await pg.goto(`http://localhost:8765/${p}.html`,{waitUntil:'networkidle0',timeout:60000});await sleep(1200);
 await pg.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}window.scrollTo(0,0)});await sleep(600);return pg}
(async()=>{
const b=await puppeteer.launch({executablePath:CH,headless:'new',args:['--no-sandbox']});
const R={overflow:[],text:{},kbd:{},rm:{}};
// 3 overflow
for(const p of ['index','causes','solutions'])for(const [w,lab] of [[375,'375'],[1280,'1280'],[640,'1280@200%']]){
 const pg=await open(b,p,w,'light');
 const r=await pg.evaluate(()=>{const vw=document.documentElement.clientWidth;const off=[];
  document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>vw+1){
   // skip if inside a scroll container
   let a=e.parentElement,clipped=false;while(a&&a!==document.body){const cs=getComputedStyle(a);if(/(auto|scroll|hidden|clip)/.test(cs.overflowX)&&a.getBoundingClientRect().right<=vw+1){clipped=true;break}a=a.parentElement}
   if(!clipped)off.push((e.tagName.toLowerCase())+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).join('.'):'')+' right='+Math.round(r.right))}});
  return{sw:document.documentElement.scrollWidth,cw:vw,bsw:document.body.scrollWidth,off:off.slice(0,12),n:off.length}});
 R.overflow.push({p,lab,...r});await pg.close()}
// 7 text alternatives
for(const p of ['index','causes','solutions']){
 const pg=await open(b,p,1280,'light');
 R.text[p]=await pg.evaluate(()=>{
  const q=s=>[...document.querySelectorAll(s)];
  const svgs=q('svg').filter(s=>!s.closest('button,a')||true).map(s=>({id:s.id||null,cls:(s.getAttribute('class')||'').slice(0,40),parent:(s.parentElement&&(s.parentElement.id||s.parentElement.className)||'').toString().slice(0,40),role:s.getAttribute('role'),aria_label:s.getAttribute('aria-label'),labelledby:s.getAttribute('aria-labelledby'),hidden:s.getAttribute('aria-hidden'),title:(s.querySelector(':scope>title')||{}).textContent||null,desc:(s.querySelector(':scope>desc')||{}).textContent||null,w:Math.round(s.getBoundingClientRect().width),h:Math.round(s.getBoundingClientRect().height)}));
  const imgs=q('img').map(i=>({src:i.getAttribute('src'),alt:i.getAttribute('alt'),role:i.getAttribute('role')}));
  const heads=q('h1,h2,h3,h4,h5,h6').map(h=>({l:+h.tagName[1],t:h.textContent.trim().slice(0,60),vis:!!(h.offsetWidth||h.offsetHeight)}));
  const skips=[];let prev=0;heads.forEach(h=>{if(prev&&h.l>prev+1)skips.push(`h${prev}->h${h.l} "${h.t}"`);prev=h.l});
  const lm=q('header,nav,main,footer,aside,section,[role=banner],[role=navigation],[role=main],[role=contentinfo],[role=region]').map(e=>e.tagName.toLowerCase()+(e.getAttribute('role')?'[role='+e.getAttribute('role')+']':'')+(e.getAttribute('aria-label')?'[aria-label="'+e.getAttribute('aria-label')+'"]':'')+(e.getAttribute('aria-labelledby')?'[labelledby]':''));
  const targets=q('a[href],button,select,input,textarea,[role=button],[role=tab],[tabindex="0"],summary').filter(e=>e.offsetWidth&&e.offsetHeight&&getComputedStyle(e).visibility!=='hidden').map(e=>{const r=e.getBoundingClientRect();return{tag:e.tagName.toLowerCase(),role:e.getAttribute('role'),text:(e.getAttribute('aria-label')||e.textContent||'').trim().replace(/\s+/g,' ').slice(0,40),cls:(e.getAttribute('class')||'').slice(0,40),w:Math.round(r.width*10)/10,h:Math.round(r.height*10)/10,inline:getComputedStyle(e).display==='inline'&&e.tagName==='A'&&!!e.closest('p,li')}});
  return{lang:document.documentElement.lang,title:document.title,tables:q('table').length,tableInfo:q('table').map(t=>t.getAttribute('aria-label')||t.className),details:q('details').length,sr_only:q('.sr-only,.visually-hidden').length,svgs,imgs,heads,skips,landmarks:lm,targets,ariaLive:q('[aria-live]').length,h1count:q('h1').length}});
 await pg.close()}
// 4 keyboard index
{const pg=await open(b,'index',1280,'light');
 const info=await pg.evaluate(()=>{const s=document.querySelector('.skip-link');return s?{href:s.getAttribute('href'),text:s.textContent}:null});
 const order=[];let trap=false;
 await pg.evaluate(()=>{document.activeElement&&document.activeElement.blur();window.scrollTo(0,0)});
 const sample=async()=>pg.evaluate(()=>{const e=document.activeElement;if(!e||e===document.body)return null;const cs=getComputedStyle(e);const r=e.getBoundingClientRect();return{tag:e.tagName.toLowerCase(),role:e.getAttribute('role'),text:(e.getAttribute('aria-label')||e.textContent||e.value||'').trim().replace(/\s+/g,' ').slice(0,45),id:e.id||null,cls:(e.getAttribute('class')||'').slice(0,40),outline:cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor,outOff:cs.outlineOffset,shadow:cs.boxShadow==='none'?'none':cs.boxShadow.slice(0,60),w:Math.round(r.width),h:Math.round(r.height),svgChild:!!e.closest('svg')}});
 const seen={};
 for(let i=0;i<70;i++){await pg.keyboard.press('Tab');await sleep(60);const s=await sample();if(!s){order.push({n:i+1,none:true});continue}
  const k=s.id||s.text+s.cls;seen[k]=(seen[k]||0)+1;if(seen[k]>2)trap=true;
  // blur-state compare: use :focus-visible presence via outline
  s.focusVisibleIndicator=(s.outline.startsWith('none')||/ 0px /.test(s.outline))?(s.shadow!=='none'):true;order.push({n:i+1,...s})}
 R.kbd.skip=info;R.kbd.order=order;R.kbd.trapSuspected=trap;
 // skip link works
 await pg.reload({waitUntil:'networkidle0'});await sleep(800);
 await pg.keyboard.press('Tab');await sleep(150);
 const sk=await pg.evaluate(()=>({focus:document.activeElement.className,text:document.activeElement.textContent,rect:JSON.stringify(document.activeElement.getBoundingClientRect())}));
 await pg.keyboard.press('Enter');await sleep(400);
 const after=await pg.evaluate(()=>({hash:location.hash,active:document.activeElement.id||document.activeElement.tagName,mainTop:Math.round(document.querySelector('#main').getBoundingClientRect().top)}));
 R.kbd.skipTest={sk,after};
 // all controls inventory
 R.kbd.controls=await pg.evaluate(()=>[...document.querySelectorAll('button,select,input,[role=button],[tabindex],a[href]')].filter(e=>e.offsetWidth).map(e=>({tag:e.tagName.toLowerCase(),role:e.getAttribute('role'),tabindex:e.getAttribute('tabindex'),text:(e.getAttribute('aria-label')||e.textContent||'').trim().replace(/\s+/g,' ').slice(0,35),cls:(e.getAttribute('class')||'').slice(0,30),inSvg:!!e.closest('svg')})));
 await pg.close()}
// 8 reduced motion emulate
{const pg=await b.newPage();await pg.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}]);await pg.setViewport({width:1280,height:900});
 await pg.goto('http://localhost:8765/index.html',{waitUntil:'networkidle0'});await sleep(800);
 R.rm=await pg.evaluate(()=>({rm:Viz.reducedMotion(),dur:Viz.dur(),scrollBehavior:getComputedStyle(document.documentElement).scrollBehavior,anims:document.getAnimations().length,transDurSample:[...document.querySelectorAll('button,a,.panel,rect,circle,path')].slice(0,400).map(e=>getComputedStyle(e).transitionDuration).filter(x=>x!=='0s').slice(0,10)}));await pg.close()}
fs.writeFileSync(__dirname+'/audit2.json',JSON.stringify(R,null,1));await b.close()})();
