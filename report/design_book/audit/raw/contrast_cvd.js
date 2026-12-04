const T={light:{paper:'#FFFFFF',surface:'#F4F5F6',tint:'#F8F9FA',panel:'#FFFFFF',ink:'#121212',inksoft:'#26292E',muted:'#555B64',rise:'#B8291E',fall:'#0B4F8A',context:'#737B86',band:'#E9ECEF',accent2:'#6B3FA0',focus:'#0B4F8A',tipbg:'#121212',tipink:'#FFFFFF',rule:'#D6DAE0',risesoft:'#FBF1F0',fallsoft:'#F1F6FA',accsoft:'#F6F2FA'},
dark:{paper:'#111317',surface:'#1A1D24',tint:'#15181E',panel:'#181B21',ink:'#F1F3F5',inksoft:'#DCE0E6',muted:'#A3ABB6',rise:'#F07167',fall:'#6EB5F0',context:'#8E99A8',band:'#252A34',accent2:'#D4B5FF',focus:'#7CC0F8',tipbg:'#F1F3F5',tipink:'#111317',rule:'#2D333D',risesoft:'#28191A',fallsoft:'#16212C',accsoft:'#221B2D'}};
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const lin=c=>{c/=255;return c<=0.04045?c/12.92:Math.pow((c+0.055)/1.055,2.4)};
const L=h=>{const [r,g,b]=rgb(h).map(lin);return .2126*r+.7152*g+.0722*b};
const cr=(a,b)=>{const x=L(a),y=L(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
const out={contrast:[],cvd:[]};
const textTok=['ink','inksoft','muted','rise','fall','accent2','context'];
const bgs=['paper','surface','tint','panel','band'];
for(const th of ['light','dark']){const t=T[th];
 for(const f of textTok)for(const bg of bgs){const r=cr(t[f],t[bg]);out.contrast.push({th,kind:'text',fg:f,bg,fgHex:t[f],bgHex:t[bg],ratio:+r.toFixed(2),need:4.5,pass:r>=4.5})}
 for(const f of ['rise','fall','accent2','context','focus','muted'])for(const bg of ['panel','paper','band']){const r=cr(t[f],t[bg]);out.contrast.push({th,kind:'graphic',fg:f,bg,fgHex:t[f],bgHex:t[bg],ratio:+r.toFixed(2),need:3,pass:r>=3})}
 {const r=cr(t.tipink,t.tipbg);out.contrast.push({th,kind:'text',fg:'tip-ink',bg:'tip-bg',ratio:+r.toFixed(2),need:4.5,pass:r>=4.5})}
 {const r=cr(t.rule,t.paper);out.contrast.push({th,kind:'graphic',fg:'rule(border)',bg:'paper',ratio:+r.toFixed(2),need:3,pass:r>=3})}
 for(const [f,bg] of [['rise','risesoft'],['fall','fallsoft'],['accent2','accsoft']]){const r=cr(t[f],t[bg]);out.contrast.push({th,kind:'text',fg:f,bg,ratio:+r.toFixed(2),need:4.5,pass:r>=4.5})}
}
// white on rise (button badge) 
out.contrast.push({th:'dark',kind:'text',fg:'#fff',bg:'rise(dark) pin-code',ratio:+cr('#FFFFFF','#F07167').toFixed(2),need:4.5,pass:false});
out.contrast.push({th:'dark',kind:'text',fg:'#121212',bg:'rise(dark)',ratio:+cr('#121212','#F07167').toFixed(2),need:4.5,pass:true});
// CVD
const M={protan:[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
deutan:[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
tritan:[[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]]};
const toLin=h=>rgb(h).map(lin);
const sim=(h,m)=>{const l=toLin(h);return m?M[m].map(r=>Math.min(1,Math.max(0,r[0]*l[0]+r[1]*l[1]+r[2]*l[2]))):l};
const toLab=l=>{const [r,g,b]=l;let X=(.4124564*r+.3575761*g+.1804375*b)/.95047,Y=.2126729*r+.7151522*g+.0721750*b,Z=(.0193339*r+.119192*g+.9503041*b)/1.08883;const f=t=>t>216/24389?Math.cbrt(t):(24389/27*t+16)/116;const fx=f(X),fy=f(Y),fz=f(Z);return[116*fy-16,500*(fx-fy),200*(fy-fz)]};
function de2000(l1,l2){const [L1,a1,b1]=l1,[L2,a2,b2]=l2;const rad=Math.PI/180;const C1=Math.hypot(a1,b1),C2=Math.hypot(a2,b2),Cb=(C1+C2)/2;const G=.5*(1-Math.sqrt(Cb**7/(Cb**7+25**7)));const a1p=(1+G)*a1,a2p=(1+G)*a2;const C1p=Math.hypot(a1p,b1),C2p=Math.hypot(a2p,b2);const hp=(b,a)=>{const h=Math.atan2(b,a)/rad;return h<0?h+360:h};const h1=hp(b1,a1p),h2=hp(b2,a2p);const dL=L2-L1,dC=C2p-C1p;let dh=0;if(C1p*C2p){dh=h2-h1;if(dh>180)dh-=360;if(dh<-180)dh+=360}const dH=2*Math.sqrt(C1p*C2p)*Math.sin(dh*rad/2);const Lb=(L1+L2)/2,Cbp=(C1p+C2p)/2;let hb=h1+h2;if(C1p*C2p){hb=Math.abs(h1-h2)<=180?(h1+h2)/2:(h1+h2<360?(h1+h2+360)/2:(h1+h2-360)/2)}const T_=1-.17*Math.cos((hb-30)*rad)+.24*Math.cos(2*hb*rad)+.32*Math.cos((3*hb+6)*rad)-.2*Math.cos((4*hb-63)*rad);const dth=30*Math.exp(-(((hb-275)/25)**2));const Rc=2*Math.sqrt(Cbp**7/(Cbp**7+25**7));const Sl=1+.015*(Lb-50)**2/Math.sqrt(20+(Lb-50)**2),Sc=1+.045*Cbp,Sh=1+.015*Cbp*T_;const Rt=-Math.sin(2*dth*rad)*Rc;return Math.sqrt((dL/Sl)**2+(dC/Sc)**2+(dH/Sh)**2+Rt*(dC/Sc)*(dH/Sh))}
const charts={ch1:['rise','fall','context'],ch2:['rise','fall'],ch3:['rise','context'],ch4:['rise','fall'],ch5:['accent2','context']};
for(const th of ['light','dark'])for(const [c,s] of Object.entries(charts))for(const mode of [null,'protan','deutan','tritan'])for(let i=0;i<s.length;i++)for(let j=i+1;j<s.length;j++){
 const d=de2000(toLab(sim(T[th][s[i]],mode)),toLab(sim(T[th][s[j]],mode)));out.cvd.push({th,chart:c,pair:s[i]+'/'+s[j],mode:mode||'normal',dE2000:+d.toFixed(1)})}
require('fs').writeFileSync(__dirname+'/contrast_cvd.json',JSON.stringify(out,null,1));
console.log('FAILS');out.contrast.filter(x=>!x.pass).forEach(x=>console.log(x.th,x.kind,x.fg,x.bg,x.ratio,'<',x.need));
console.log('CVD min per chart/theme/mode');
const g={};out.cvd.forEach(x=>{const k=x.th+' '+x.chart+' '+x.mode;(g[k]=g[k]||[]).push(x.pair+'='+x.dE2000)});for(const k in g)console.log(k,g[k].join(' '));
