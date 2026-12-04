const puppeteer=require('./tools/node_modules/puppeteer-core');const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--no-sandbox']});
for(const p of ['index','causes','solutions']){const pg=await b.newPage();await pg.setViewport({width:1280,height:900});await pg.goto(`http://localhost:8765/${p}.html`,{waitUntil:'networkidle0'});await sleep(1200);
const r=await pg.evaluate(()=>{const w=[...document.querySelectorAll('[role=img]')].filter(e=>e.querySelector('svg')||e.matches('.panel-chart'));
return{roleImgWrappers:w.length,withLabel:w.filter(e=>e.getAttribute('aria-label')).length,focusableInside:w.map(e=>e.querySelectorAll('[tabindex],button,select,a[href]').length),charLen:w.map(e=>(e.getAttribute('aria-label')||'').length),
 panelsNoRoleImg:[...document.querySelectorAll('.panel-chart')].filter(e=>e.getAttribute('role')!=='img').length,
 figcaps:document.querySelectorAll('figure.panel figcaption').length, panels:document.querySelectorAll('figure.panel').length,
 srOnlyTextEq:[...document.querySelectorAll('.sr-only,.visually-hidden,[class*=sr-]')].length, dataTable:document.querySelectorAll('table,[role=table],[role=grid]').length,
 chartLabelsBySvg:[...document.querySelectorAll('.panel-chart svg')].filter(s=>s.getAttribute('aria-hidden')!=='true').length}});
console.log(p,JSON.stringify(r));await pg.close()}
await b.close()})();
