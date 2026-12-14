/* ae-moves.js — EarnEdits move library (After Effects Editor), from samples 1-3 and the client reels.
 * Canvas 2D, 1080x1920. Include in a page AFTER defining:  W, H, ctx (let, current 2D context), IMG (name -> Image),
 * BC/BX (an offscreen W x H canvas + context, for ripple()), and fonts TT (Bowlby One SC, outline words) and MS (Montserrat, 800 for text).
 * Every function draws at time T (seconds) and is pure: seek any time, same frame. Index of pieces: kit/LIBRARY.md.
 * Owner rules built in: filled text pure white premium font (neon()), outline words stroke-only (outline()), lit coloured backdrops (darkStudio()),
 * vintage overlay on every frame (vintage()). */
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,eo=x=>1-Math.pow(1-cl(x),3),eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},ei=x=>Math.pow(cl(x),3);
const back=x=>{x=cl(x);const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const rnd=i=>((Math.sin(i*127.1)*43758.5453)%1+1)%1;
const KHAKI='#c0c078',LIME='#d8ec60',OLIVE='#4a4a1c',PINK='#e85aa8',ORANGE='#f39a3c',XRAY='#5fb8ff',GREEN='#6dff8a',RED='#ff3b30',VIOLET='#6c6cff';
const GRADE='sepia(.25) saturate(.85) contrast(1.1) brightness(.85)';

// ---------- kit (from editor/styles/ae-client-motion/kit/practice-s3-mascot.html) ----------
function neon(text,x,y,size,T,t0,opt={}){if(T<t0)return;const d=opt.dur||.3;size=Math.round(size*.86);ctx.save();ctx.font='800 '+size+'px MS';
  let ls=size*.01,ch=[...text],ws=ch.map(c=>ctx.measureText(c).width+ls),tot=ws.reduce((a,b)=>a+b,0);
  const maxw=opt.max||W*.88;if(tot>maxw){ctx.restore();return neon(text,x,y,Math.floor(size/.86*maxw/tot),T,t0,opt)}
  ctx.textBaseline='middle';ctx.textAlign='center';let cx=x-tot/2;
  ch.forEach((c,i)=>{const k=eo((T-t0-i*d*.6/ch.length)/(d*.5));if(k<=0){cx+=ws[i];return}
    ctx.save();ctx.translate(cx+ws[i]/2,y+(1-k)*size*.35);ctx.globalAlpha=k*(opt.alpha??1);
    ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=size*.18;ctx.shadowOffsetY=size*.05;ctx.fillStyle='#ffffff';ctx.fillText(c,0,0);
    if(opt.lit!=null){const lk=cl(1-Math.abs(opt.lit-(cx+ws[i]/2))/160);if(lk>0){ctx.globalAlpha=lk;ctx.shadowOffsetY=0;ctx.shadowColor=GREEN;ctx.shadowBlur=50;ctx.fillText(c,0,0)}}
    ctx.restore();cx+=ws[i]});ctx.restore()}
function outline(text,x,y,size,T,t0,col='rgba(255,255,255,.92)'){if(T<t0)return;const k=eo((T-t0)/.25);ctx.save();ctx.font=size+'px TT';const w=ctx.measureText(text).width;if(w>W*.96){size=Math.floor(size*W*.96/w);ctx.font=size+'px TT'}
  ctx.globalAlpha=k;ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineWidth=7;ctx.strokeStyle=col;ctx.shadowColor='rgba(255,255,255,.4)';ctx.shadowBlur=14;ctx.translate(x,y);ctx.scale(lerp(1.15,1,k),lerp(1.15,1,k));ctx.strokeText(text,0,0);ctx.restore()}
function starburst(x,y,r,col,T,t0,rot=0){const k=back((T-t0)/.22);if(k<=0)return;ctx.save();ctx.translate(x,y);ctx.rotate(rot+(T-t0)*.08);ctx.scale(k,k);
  ctx.shadowColor=col;ctx.shadowBlur=60;ctx.fillStyle=col;ctx.beginPath();const n=14;for(let i=0;i<2*n;i++){const rr=i%2?r*.55:r*(i%4?1:.86),a=i*Math.PI/n;ctx.lineTo(Math.cos(a)*rr,Math.sin(a)*rr)}ctx.closePath();ctx.fill();
  ctx.shadowBlur=0;ctx.lineWidth=6;ctx.strokeStyle='rgba(255,255,255,.55)';ctx.stroke();ctx.restore()}
function eye(x,y,r,T,look=0,lookY=0){const bl=((T+.7)%2.6)<.12?.15:1;ctx.save();ctx.translate(x,y);ctx.scale(1,bl);ctx.fillStyle='#fff';ctx.beginPath();ctx.ellipse(0,0,r,r*.78,0,0,7);ctx.fill();
  ctx.fillStyle='#1b1b1b';ctx.beginPath();ctx.arc(look*r*.42,r*.05+lookY*r*.3,r*.42,0,7);ctx.fill();ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(look*r*.42+r*.13,-r*.1+lookY*r*.3,r*.12,0,7);ctx.fill();
  ctx.lineWidth=r*.14;ctx.strokeStyle=PINK;ctx.beginPath();ctx.ellipse(0,0,r,r*.78,0,Math.PI*1.05,Math.PI*1.95);ctx.stroke();
  ctx.strokeStyle='#111';ctx.lineWidth=r*.06;for(let i=0;i<5;i++){const a=Math.PI*(1.15+i*.17);ctx.beginPath();ctx.moveTo(Math.cos(a)*r,Math.sin(a)*r*.78);ctx.lineTo(Math.cos(a)*r*1.3,Math.sin(a)*r*1.05);ctx.stroke()}ctx.restore()}
function leg(x,y,ang,s){ctx.save();ctx.translate(x,y);ctx.rotate(ang);ctx.scale(s,s);ctx.fillStyle='#e8559a';ctx.fillRect(-40,-130,80,120);ctx.fillStyle='rgba(0,0,0,.18)';for(let i=-30;i<40;i+=22)ctx.fillRect(i,-130,6,120);
  ctx.fillStyle='#24323e';ctx.beginPath();ctx.roundRect(-60,-14,150,64,[30,40,14,14]);ctx.fill();ctx.fillStyle='#f2efe6';ctx.fillRect(-62,34,154,18);ctx.strokeStyle='#ddd';ctx.lineWidth=4;for(let i=0;i<4;i++){ctx.beginPath();ctx.moveTo(-20+i*16,-6);ctx.lineTo(-10+i*16,12);ctx.stroke()}ctx.restore()}
// mascot: the camera photo with code eyes; pose stand | lie | tripod | none
const EYES=[[-.276,-.174,.085],[.275,-.174,.085]];   // relative to the photo's width/height (frontal camera: above the lens)
function mascot(x,y,w,T,o={}){if(!ok('cam'))return;const img=IMG.cam,h=w*img.height/img.width,pose=o.pose||'stand';ctx.save();ctx.translate(x,y);if(o.rot)ctx.rotate(o.rot);if(o.sx!=null)ctx.scale(o.sx,1);
  const s=w/560;
  if(pose==='stand'){const st=Math.sin(T*9)*(o.walk?14:0);leg(-w*.2,h*.5+120*s+st,0,s);leg(w*.2,h*.5+120*s-st,0,s)}
  if(pose==='lie'){leg(-w*.5-60*s,h*.18,Math.PI/2+.25,s);leg(w*.5+60*s,h*.18,-Math.PI/2-.25,s)}
  if(pose==='tripod'){ctx.strokeStyle='#1d1d1d';ctx.lineCap='round';ctx.lineWidth=22*s;[[-.42,1],[0,1.12],[.42,1]].forEach(([dx,dy])=>{ctx.beginPath();ctx.moveTo(0,h*.45);ctx.lineTo(dx*w*1.3,h*.45+dy*w*1.1);ctx.stroke()});ctx.fillStyle='#333';ctx.fillRect(-w*.12,h*.4,w*.24,h*.16)}
  ctx.shadowColor='rgba(0,0,0,.55)';ctx.shadowBlur=30;ctx.shadowOffsetY=14;if(o.filter)ctx.filter=o.filter;ctx.drawImage(img,-w/2,-h/2,w,h);ctx.filter='none';ctx.shadowColor='transparent';
  if(o.eyes!==false)EYES.forEach(([ex,ey,er])=>eye(ex*w,ey*h,er*w*(o.eyeS||1),T,o.look||0,o.lookY||0));ctx.restore()}
function vintage(T){const g=ctx.createRadialGradient(W/2,H*.56,H*.22,W/2,H*.56,H*.72);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.55)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
  const top=ctx.createLinearGradient(0,0,0,H*.22);top.addColorStop(0,'rgba(0,0,0,.42)');top.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=top;ctx.fillRect(0,0,W,H*.22);
  const f=Math.floor(T*24);ctx.fillStyle='rgba(255,255,255,.05)';for(let i=0;i<500;i++){ctx.fillRect(rnd(i+f*500)*W,rnd(i*7+f*31)*H,2,2)}ctx.fillStyle='rgba(0,0,0,.07)';for(let i=0;i<500;i++){ctx.fillRect(rnd(i*3+f*91)*W,rnd(i*11+f*17)*H,2,2)}
  ctx.fillStyle='rgba(0,0,0,'+(.03+.03*rnd(f))+')';ctx.fillRect(0,0,W,H)}

// ---------- helpers ----------
function cover(n,z=1,fx=.5,fy=.5,filter=GRADE,dx=0,dy=0){if(!ok(n)){ctx.fillStyle='#15161c';ctx.fillRect(0,0,W,H);return}const i=IMG[n],s=Math.max(W/i.width,H/i.height)*z,w=i.width*s,h=i.height*s;
  ctx.save();ctx.filter=filter;ctx.drawImage(i,W/2-w*fx+dx,H/2-h*fy+dy,w,h);ctx.restore()}
function shade(c,k){const n=parseInt(c.slice(1),16);return'rgb('+[(n>>16)&255,(n>>8)&255,n&255].map(v=>Math.round(v*k)).join(',')+')'}
function darkStudio(col='#3a4a78'){const g=ctx.createRadialGradient(W/2,H*.42,50,W/2,H*.5,H*.8);g.addColorStop(0,col);g.addColorStop(.55,shade(col,.7));g.addColorStop(1,shade(col,.38));ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
  ctx.fillStyle='rgba(255,255,255,.035)';for(let i=0;i<9;i++){ctx.fillRect(0,H*.72+i*i*7,W,2)}}
function glow(x,y,r,col,a=1){ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=a;const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,'#ffffff');g.addColorStop(.18,col);g.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=g;ctx.fillRect(x-r,y-r,2*r,2*r);ctx.restore()}
function beam(x0,y0,x1,y1,col,wd,a=1){ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=a;ctx.lineCap='round';ctx.strokeStyle=col;ctx.shadowColor=col;ctx.shadowBlur=40;ctx.lineWidth=wd;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x1,y1);ctx.stroke();ctx.lineWidth=wd*.3;ctx.strokeStyle='#fff';ctx.stroke();ctx.restore()}
function pulse(x,y,col,len=260,r=70){ctx.save();ctx.globalCompositeOperation='lighter';const g=ctx.createLinearGradient(x-len,y,x,y);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,col);ctx.fillStyle=g;ctx.shadowColor=col;ctx.shadowBlur=30;ctx.fillRect(x-len,y-r*.18,len,r*.36);ctx.restore();glow(x,y,r,col)}
// text on the floor / a wall in perspective (rendered flat, then squashed toward a vanishing line)
function floorText(text,y,size,T,t0,tilt=.55){ctx.save();ctx.translate(W/2,y);ctx.transform(1,0,0,tilt,0,0);ctx.translate(-W/2,-y);neon(text,W/2,y,size,T,t0);ctx.restore()}
function speedLines(T,a=1,dir=1){ctx.save();ctx.globalAlpha=a;for(let i=0;i<26;i++){const y=rnd(i)*H,l=200+rnd(i*5)*500,x=((rnd(i*9)*W*2+T*3200*dir)%(W*2))-W*.5;ctx.fillStyle='rgba(255,255,255,'+(.08+rnd(i*2)*.18)+')';ctx.fillRect(x,y,l,3+rnd(i*4)*5)}ctx.restore()}
function negFlash(T,t,len=.1){if(T>=t&&T<t+len){ctx.save();ctx.globalCompositeOperation='difference';ctx.fillStyle='#fff';ctx.fillRect(0,0,W,H);ctx.restore();ctx.fillStyle='rgba(255,255,255,.25)';ctx.fillRect(0,0,W,H)}}
function whiteFlash(T,t,len=.18){if(T>=t&&T<t+len){ctx.fillStyle='rgba(255,255,255,'+(1-(T-t)/len)+')';ctx.fillRect(0,0,W,H)}}
function xray(T,blinks,len=.07){return blinks.some(b=>T>=b&&T<b+len)}
function bottle(x,y,h,T,o={}){ // the bottle photo, or a drawn clear bottle if the photo is missing; returns its box
  let w;if(ok('bottle')){const i=IMG.bottle;w=h*i.width/i.height;ctx.save();ctx.filter=o.filter||'saturate(.35) brightness(.7) contrast(1.2)';ctx.drawImage(i,x-w/2,y-h,w,h);ctx.restore()}
  else{w=h*.32;ctx.save();ctx.translate(x,y-h);ctx.strokeStyle='rgba(200,230,255,.7)';ctx.fillStyle='rgba(120,160,190,.18)';ctx.lineWidth=6;ctx.beginPath();
    ctx.moveTo(-w*.17,0);ctx.lineTo(w*.17,0);ctx.lineTo(w*.17,h*.22);ctx.bezierCurveTo(w*.17,h*.34,w*.5,h*.36,w*.5,h*.48);ctx.lineTo(w*.5,h*.97);ctx.quadraticCurveTo(w*.5,h,w*.44,h);ctx.lineTo(-w*.44,h);ctx.quadraticCurveTo(-w*.5,h,-w*.5,h*.97);ctx.lineTo(-w*.5,h*.48);ctx.bezierCurveTo(-w*.5,h*.36,-w*.17,h*.34,-w*.17,h*.22);ctx.closePath();ctx.fill();ctx.stroke();
    ctx.strokeStyle='rgba(255,255,255,.45)';ctx.lineWidth=10;ctx.beginPath();ctx.moveTo(-w*.36,h*.52);ctx.lineTo(-w*.36,h*.9);ctx.stroke();ctx.restore()}
  return{x0:x-w/2,x1:x+w/2,y0:y-h,y1:y}}
// femto look: a light wavefront travelling through the bottle (k 0..1 along the bottle, bottom to top like the MIT shot is left to right)
function ripple(b,k,col=ORANGE){const c=BX;c.clearRect(0,0,W,H);c.save();
  if(ok('bottle')){const i=IMG.bottle,h=b.y1-b.y0,w=h*i.width/i.height;c.drawImage(i,(b.x0+b.x1)/2-w/2,b.y0,w,h)}else{c.fillStyle='#fff';c.fillRect(b.x0+(b.x1-b.x0)*.05,b.y0,(b.x1-b.x0)*.9,b.y1-b.y0)}
  c.globalCompositeOperation='source-in';
  const cy=lerp(b.y1+60,b.y0-60,k),cx=(b.x0+b.x1)/2;const g=c.createRadialGradient(cx,b.y1+200,Math.max(1,(b.y1+200-cy)-70),cx,b.y1+200,(b.y1+200-cy)+40);
  g.addColorStop(0,'rgba(255,120,40,.035)');g.addColorStop(.55,col);g.addColorStop(.75,'#fff8e0');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.fillRect(0,0,W,H);c.restore();
  ctx.save();ctx.globalCompositeOperation='lighter';ctx.shadowColor=col;ctx.shadowBlur=40;ctx.drawImage(BC,0,0);ctx.drawImage(BC,0,0);ctx.restore()}
function filmStrip(y,T,speed,h=360,frames=true){const fw=h*1.25;ctx.save();ctx.fillStyle='#0c0c0c';ctx.fillRect(-10,y-h/2-60,W+20,h+120);const off=(T*speed)%(fw+24);
  for(let x=-fw-off;x<W+fw;x+=fw+24){ctx.fillStyle='#1d2430';ctx.fillRect(x,y-h/2,fw,h);
    if(frames){const k=rnd(Math.round((x+off)/(fw+24))+Math.floor(T*speed/(fw+24)))*.8+.1;ctx.save();ctx.beginPath();ctx.rect(x,y-h/2,fw,h);ctx.clip();const b=bottle(x+fw/2,y+h*.45,h*.85,T,{});ripple(b,k);ctx.restore()}}
  ctx.fillStyle='#e9e2c8';for(let x=-40-(T*speed)%70;x<W+40;x+=70){ctx.fillRect(x,y-h/2-46,34,26);ctx.fillRect(x,y+h/2+20,34,26)}ctx.restore()}
function digits(str,x,y,size,T,t0){ // slot-roll digits: each digit rolls and lands left to right
  ctx.save();ctx.font='800 '+size+'px MS';ctx.textAlign='center';ctx.textBaseline='middle';const cw=size*.7;let tot=0;[...str].forEach(c=>tot+=c===','?cw*.4:cw);let cx=x-tot/2;
  [...str].forEach((c,i)=>{const w=c===','?cw*.4:cw,k=eo((T-t0-i*.04)/.3);if(T<t0+i*.04){cx+=w;return}ctx.save();ctx.beginPath();ctx.rect(cx-4,y-size*.62,w+8,size*1.24);ctx.clip();
    const ch=c===','||k>=1?c:String(Math.floor(rnd(i+Math.floor(T*30))*10));const yo=(1-k)*size*.8;
    ctx.shadowColor='rgba(0,0,0,.6)';ctx.shadowBlur=20;ctx.shadowOffsetY=6;ctx.fillStyle='#fff';ctx.fillText(ch,cx+w/2,y+yo);ctx.restore();cx+=w});ctx.restore()}
function sparkles(x,y,r,T,t0,n=40){if(T<t0)return;for(let i=0;i<n;i++){const a=rnd(i)*7,d=r*eo((T-t0)/.6)*(.3+rnd(i*3)*.9),s=10+rnd(i*7)*22,tw=.5+.5*Math.sin(T*14+i);ctx.save();ctx.translate(x+Math.cos(a)*d,y+Math.sin(a)*d);ctx.rotate(T*2+i);ctx.globalAlpha=tw;ctx.fillStyle=i%3?'#fff6c8':PINK;ctx.shadowColor='#fff';ctx.shadowBlur=20;
  ctx.beginPath();for(let j=0;j<8;j++){const rr=j%2?s*.25:s;ctx.lineTo(Math.cos(j*Math.PI/4)*rr,Math.sin(j*Math.PI/4)*rr)}ctx.fill();ctx.restore()}}
function bricks(T,t0,dur,dark){ // brick wall builds row by row from the bottom; then the photo texture fades in over it
  const rows=26,bh=H/rows,bw=bh*2.3;for(let r=0;r<rows;r++){const rk=(T-t0-(rows-1-r)*dur/rows);if(rk<=0)continue;const k=eo(rk/.18);const y=H-(r+1)*bh;
    for(let c=-1;c<W/bw+1;c++){const x=c*bw+(r%2?bw/2:0),j=rnd(r*31+c);const yy=y-(1-k)*(220+j*200);ctx.fillStyle=`hsl(${12+j*8},${38+j*15}%,${(dark?14:30)+j*10}%)`;ctx.fillRect(x+3,yy+3,bw-6,bh-6)}}
  const fk=cl((T-t0-dur)/.3);if(fk>0&&ok('brick')){ctx.save();ctx.globalAlpha=fk;cover('brick',1.05,.5,.5,'sepia(.3) brightness(.72) contrast(1.1)');ctx.restore()}}
function editUI(T,t0){ // a code-drawn editing timeline (the "edits" scene)
  ctx.fillStyle='#16171d';ctx.fillRect(0,0,W,H);ctx.fillStyle='#1f2129';ctx.fillRect(40,200,W-80,620);ctx.fillStyle='#0c0d10';ctx.fillRect(70,230,W-140,560);
  ctx.save();ctx.beginPath();ctx.rect(70,230,W-140,560);ctx.clip();darkStudio('#4a4a7a');const b=bottle(W/2,770,500,T);ripple(b,((T-t0)*.6)%1);ctx.restore();
  ctx.fillStyle='#1f2129';ctx.fillRect(40,1150,W-80,620);const cols=[PINK,ORANGE,XRAY,GREEN,'#b07cff'];
  for(let r=0;r<5;r++){ctx.fillStyle='#2a2d38';ctx.fillRect(70,1185+r*112,W-140,84);let x=70+((r*97)%60);let i=0;while(x<W-80){const w=90+rnd(r*13+i)*200,k=eo((T-t0-.08*(r+i))/.25);ctx.fillStyle=cols[(r+i)%5];ctx.globalAlpha=.85*k;ctx.fillRect(x,1191+r*112+(1-k)*30,Math.min(w,W-80-x)-8,72);ctx.globalAlpha=1;x+=w;i++}}
  const ph=lerp(120,W-120,((T-t0)*.22)%1);ctx.fillStyle=RED;ctx.fillRect(ph-3,1160,6,600);ctx.beginPath();ctx.moveTo(ph-16,1154);ctx.lineTo(ph+16,1154);ctx.lineTo(ph,1176);ctx.fill()}

