const puppeteer=require('./tools/node_modules/puppeteer-core');const fs=require('fs');
const axeSrc=fs.readFileSync(__dirname+'/tools/node_modules/axe-core/axe.min.js','utf8');
const CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const pages=['index','causes','solutions'];
(async()=>{
const b=await puppeteer.launch({executablePath:CH,headless:'new',args:['--no-sandbox']});
const out={axe:[],console:[],overflow:[]};
for(const p of pages)for(const w of [375,1280])for(const th of ['light','dark']){
 const pg=await b.newPage();await pg.setViewport({width:w,height:900});
 const errs=[],fails=[];
 pg.on('console',m=>{if(m.type()==='error'||m.type()==='warning')errs.push(m.type()+': '+m.text())});
 pg.on('pageerror',e=>errs.push('pageerror: '+e.message));
 pg.on('requestfailed',r=>fails.push('FAILED '+r.url()+' '+(r.failure()&&r.failure().errorText)));
 pg.on('response',r=>{if(r.status()>=400)fails.push(r.status()+' '+r.url())});
 await pg.evaluateOnNewDocument(t=>{try{localStorage.setItem('btrt-theme',t)}catch(e){}},th);
 await pg.goto(`http://localhost:8765/${p}.html`,{waitUntil:'networkidle0',timeout:60000}).catch(e=>errs.push('goto '+e.message));
 await new Promise(r=>setTimeout(r,1500));
 // scroll to trigger lazy
 await pg.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}window.scrollTo(0,0)});
 await new Promise(r=>setTimeout(r,800));
 const dt=await pg.evaluate(()=>document.documentElement.getAttribute('data-theme'));
 await pg.evaluate(axeSrc);
 const groups={wcag:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa'],best:['best-practice']};
 const res={};
 for(const g in groups){res[g]=await pg.evaluate(async t=>{const r=await axe.run(document,{runOnly:{type:'tag',values:t}});return r.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,tags:v.tags.filter(x=>/wcag\d+a+$|wcag2/.test(x)),count:v.nodes.length,examples:v.nodes.slice(0,3).map(n=>({sel:n.target.join(' '),summary:(n.failureSummary||'').split('\n').slice(0,3).join(' | ')}))}))},groups[g])}
 const key=`${p}_${w}_${th}`;
 fs.writeFileSync(`${__dirname}/axe/${key}.json`,JSON.stringify({dt,res},null,1));
 out.axe.push({key,dt,wcag:res.wcag.map(v=>v.id+':'+v.count),best:res.best.map(v=>v.id+':'+v.count)});
 out.console.push({key,errs,fails});
 await pg.close();
}
fs.writeFileSync(__dirname+'/audit1.json',JSON.stringify(out,null,1));
await b.close();
})();
