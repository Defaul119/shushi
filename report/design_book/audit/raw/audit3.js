const puppeteer=require('./tools/node_modules/puppeteer-core');const fs=require('fs');
const CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
const b=await puppeteer.launch({executablePath:CH,headless:'new',args:['--no-sandbox']});
const R={};
async function open(w,th,h=900){const pg=await b.newPage();await pg.setViewport({width:w,height:h});
 await pg.evaluateOnNewDocument(t=>{try{localStorage.setItem('btrt-theme',t)}catch(e){}},th);
 await pg.goto('http://localhost:8765/index.html',{waitUntil:'networkidle0'});await sleep(1500);return pg}
// skip link, fresh
{const pg=await open(1280,'light');await pg.evaluate(()=>window.scrollTo(0,0));await sleep(200);
 await pg.keyboard.press('Tab');await sleep(150);
 const a=await pg.evaluate(()=>{const r=document.activeElement.getBoundingClientRect();return{cls:document.activeElement.className,top:Math.round(r.top),vis:r.top>=0&&r.bottom<=innerHeight}});
 await pg.keyboard.press('Enter');await sleep(600);
 const c=await pg.evaluate(()=>({hash:location.hash,active:document.activeElement.id||document.activeElement.tagName,tab:document.activeElement.getAttribute('tabindex'),mainTop:Math.round(document.querySelector('#main').getBoundingClientRect().top),scrollY:Math.round(scrollY)}));
 await pg.keyboard.press('Tab');await sleep(150);
 const d=await pg.evaluate(()=>({next:(document.activeElement.getAttribute('aria-label')||document.activeElement.textContent).trim().slice(0,40),inMain:!!document.activeElement.closest('main')}));
 R.skip={a,c,d};
 // toggles Enter / Space
 R.toggles=[];
 const sel='.seg button, button[aria-pressed], .ch5-hl-btn, .theme-switch, button.nav-sub-toggle, .ch1-step';
 const n=await pg.evaluate(s=>document.querySelectorAll(s).length,sel);
 for(let i=0;i<n;i++){
  for(const key of ['Enter','Space']){
   const before=await pg.evaluate((s,i)=>{const e=document.querySelectorAll(s)[i];e.scrollIntoView({block:'center'});e.focus();return{txt:e.textContent.trim().slice(0,25),state:e.outerHTML.replace(/\s+/g,' ').slice(0,0)+[e.getAttribute('aria-pressed'),e.getAttribute('aria-expanded'),e.getAttribute('aria-selected'),e.className].join('|'),dom:document.body.innerHTML.length,theme:document.documentElement.getAttribute('data-theme')}},sel,i);
   await sleep(150);await pg.keyboard.press(key);await sleep(500);
   const after=await pg.evaluate((s,i)=>{const e=document.querySelectorAll(s)[i];return{state:[e.getAttribute('aria-pressed'),e.getAttribute('aria-expanded'),e.getAttribute('aria-selected'),e.className].join('|'),dom:document.body.innerHTML.length,theme:document.documentElement.getAttribute('data-theme')}},sel,i);
   R.toggles.push({i,key,txt:before.txt,changed:before.state!==after.state||before.dom!==after.dom||before.theme!==after.theme,b:before.state,a:after.state})
  }}
 // restore theme
 // Esc tooltip
 await pg.evaluate(()=>window.scrollTo(0,0));
 await pg.evaluate(()=>{const e=document.querySelectorAll('.c2-hit')[3];e.scrollIntoView({block:'center'});e.focus()});await sleep(300);
 const t1=await pg.evaluate(()=>{const t=document.querySelector('.viz-tip,.tooltip,#viz-tip,[role=tooltip]');return t?{cls:t.className,disp:getComputedStyle(t).display,op:getComputedStyle(t).opacity,vis:getComputedStyle(t).visibility,txt:t.textContent.slice(0,40)}:null});
 await pg.keyboard.press('Escape');await sleep(300);
 const t2=await pg.evaluate(()=>{const t=document.querySelector('.viz-tip,.tooltip,#viz-tip,[role=tooltip]');return t?{disp:getComputedStyle(t).display,op:getComputedStyle(t).opacity,vis:getComputedStyle(t).visibility}:null});
 R.esc={t1,t2};
 await pg.close()}
// focus indicator for svg g items
{const pg=await open(1280,'light');R.svgFocus=[];
 for(const s of ['g.c2-cell','g.c3a-row','g.c3b-row','g.c4-refg','g.c4-row','g.ch5-row','.c2-hit','.c4-hit','.ch1-hit']){
  const el=await pg.$(s);if(!el){R.svgFocus.push({s,missing:1});continue}
  await el.evaluate(e=>e.scrollIntoView({block:'center'}));await sleep(200);
  const before=await el.evaluate(e=>[...e.querySelectorAll('*')].map(x=>{const c=getComputedStyle(x);return c.stroke+'/'+c.strokeWidth+'/'+c.opacity+'/'+c.strokeDasharray}).join(';'));
  await pg.keyboard.down('Shift');await pg.keyboard.press('Tab');await pg.keyboard.up('Shift');await pg.keyboard.press('Tab');await sleep(100);
  await el.evaluate(e=>e.focus());await pg.keyboard.press('Shift');await sleep(100);
  const r=await el.evaluate(e=>{const fv=e.matches(':focus-visible');const cs=getComputedStyle(e);return{fv,outline:cs.outlineStyle+' '+cs.outlineWidth}});
  const after=await el.evaluate(e=>[...e.querySelectorAll('*')].map(x=>{const c=getComputedStyle(x);return c.stroke+'/'+c.strokeWidth+'/'+c.opacity+'/'+c.strokeDasharray}).join(';'));
  R.svgFocus.push({s,...r,childStyleChanged:before!==after})}
 await pg.close()}
// c2 cell: focus via keyboard Tab sequence to avoid programmatic focus not being focus-visible
{const pg=await open(1280,'light');
 const idx=await pg.evaluate(()=>{const f=[...document.querySelectorAll('g.c2-cell')][0];f.scrollIntoView({block:'center'});return 1});
 // tab until active is g.c2-cell
 await pg.evaluate(()=>{document.body.focus();window.scrollTo(0,0)});
 let found=null;for(let i=0;i<60;i++){await pg.keyboard.press('Tab');await sleep(40);const r=await pg.evaluate(()=>{const e=document.activeElement;return e.matches&&e.matches('g.c2-cell,g.c3a-row,g.c3b-row,g.c4-refg,g.c4-row,g.ch5-row')?{cls:e.getAttribute('class'),fv:e.matches(':focus-visible'),kids:[...e.querySelectorAll('*')].map(x=>{const c=getComputedStyle(x);return x.getAttribute('class')+':'+c.stroke+'/'+c.strokeWidth+'/op'+c.opacity}).filter(s=>/focus|hit|rowbg|\/3px|hl/.test(s)).slice(0,5)}:null});
  if(r){R['svgSeq_'+r.cls.split(' ')[0]]=r}}
 await pg.close()}
// screenshots
{const pg=await open(1280,'light',900);await pg.screenshot({path:'/private/tmp/claude-501/s/175472180493/scratchpad/audit/shots/index_1280_light_full.png',fullPage:true});await pg.close()}
{const pg=await open(375,'dark',812);const A2='/private/tmp/claude-501/s/175472180493/scratchpad/audit/shots/';
 for(let i=0;i<3;i++){await pg.evaluate(i=>window.scrollTo(0,i*812),i);await sleep(500);await pg.screenshot({path:A2+`index_375_dark_screen${i+1}.png`})}await pg.close()}
fs.writeFileSync(__dirname+'/audit3.json',JSON.stringify(R,null,1));await b.close()})();
