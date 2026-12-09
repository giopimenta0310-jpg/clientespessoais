/* Teste articulado baseado nos SVGs enviados. Não usa geração de vídeo. */
const fs = require('fs');
const path = require('path');
const {spawnSync} = require('child_process');
const sharp = require(process.env.SHARP_MODULE || 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/sharp');
const DIR = __dirname;
const source = fs.readFileSync(path.join(DIR,'assets/margo-em-pe-original.svg'),'utf8').replace(/^[\s\S]*?<svg[^>]*>/,'').replace(/<\/svg>\s*$/,'');
const paths=source.match(/<path\b[^>]*\/>/g);
const maskPath=(i)=>paths[i].replace(/fill="[^"]*"/,'fill="white" stroke="white" stroke-width="22"');
const W=720,H=1280,FPS=24,DURATION=13;
const cream='#FEF7EA',ink='#050404';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ease=x=>{x=clamp(x);return x*x*(3-2*x)};
const mix=(a,b,t)=>a+(b-a)*t;
const ramp=(t,a,b)=>ease((t-a)/(b-a));
const rot=(a,x,y)=>`rotate(${a.toFixed(3)} ${x} ${y})`;
const defs=`<defs><g id="original">${source}</g>
<clipPath id="head"><path d="M300 0H700V305Q600 330 548 314L548 337Q490 362 444 330L448 306H300Z"/></clipPath>
<clipPath id="torso"><path d="M395 333Q490 305 592 335L640 398L670 625L682 695L644 721L554 688L396 749L383 689L396 578L358 431Z"/></clipPath>
<clipPath id="legL"><path d="M270 638H536V1536H200V1000Z"/></clipPath>
<clipPath id="legR"><path d="M536 638H800V1536H536Z"/></clipPath>
<clipPath id="upperL"><path d="M400 336L421 419L391 590L370 651L243 690L211 658L264 479L314 382Z"/></clipPath>
<clipPath id="lowerL"><path d="M230 595L389 605L381 770L384 940L230 940L215 735Z"/></clipPath>
<clipPath id="upperR"><path d="M583 330L650 361L702 472L775 642L760 702L660 696L634 574L603 464Z"/></clipPath>
<clipPath id="lowerR"><path d="M661 613H795V942H677Z"/></clipPath>
<mask id="pants" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1536">${maskPath(1)}${maskPath(3)}${maskPath(4)}${maskPath(14)}${maskPath(16)}<path d="M329 1320L435 1330L428 1422L312 1452Z M557 1320H664L685 1420L557 1410Z" fill="white"/></mask>
<mask id="handL" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1536">${maskPath(10)}</mask>
<mask id="handR" maskUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1536">${maskPath(13)}</mask>
</defs>`;
function piece(id,transform=''){return `<g transform="${transform}"><g clip-path="url(#${id})"><use href="#original"/></g></g>`;}
// Fone preparado em vetor como acessório separado; forma segue a pose com fone enviada.
function phones(r){
 const y1=mix(235,403,r),y2=mix(264,403,r),x1=mix(375,413,r),x2=mix(614,594,r),top=mix(55,450,r);
 const band=`M${x1} ${y1-19}C${x1} ${top} ${x2-27} ${top-11} ${x2} ${y2-20}`;
 return `<g><path d="${band}" fill="none" stroke="${ink}" stroke-width="24" stroke-linecap="round"/><path d="${band}" fill="none" stroke="#393939" stroke-width="13" stroke-linecap="round"/>
 <g transform="translate(${x1-375} ${y1-235}) rotate(11 375 235)"><ellipse cx="375" cy="235" rx="41" ry="61" fill="#393939" stroke="${ink}" stroke-width="10"/><ellipse cx="365" cy="235" rx="29" ry="51" fill="#050404" stroke="#FEF7EA" stroke-width="3"/></g>
 <g transform="translate(${x2-614} ${y2-264}) rotate(-12 614 264)"><ellipse cx="614" cy="264" rx="34" ry="54" fill="#393939" stroke="${ink}" stroke-width="10"/><path d="M620 225Q647 263 622 303" stroke="#696463" stroke-width="7" fill="none"/></g></g>`;
}
function arm(side,target){
 const l=side==='L',sx=l?401:607,sy=408,L1=213,L2=194;
 let dx=target[0]-sx,dy=target[1]-sy,d=Math.min(402,Math.max(40,Math.hypot(dx,dy))),theta=Math.atan2(dy,dx);
 let a=(L1*L1-L2*L2+d*d)/(2*d),h=Math.sqrt(Math.max(0,L1*L1-a*a));
 const sign=l?-1:1;
 const ex=sx+a*Math.cos(theta)-sign*h*Math.sin(theta),ey=sy+a*Math.sin(theta)+sign*h*Math.cos(theta);
 const wx=sx+d*Math.cos(theta),wy=sy+d*Math.sin(theta),angle=Math.atan2(wy-ey,wx-ex)*180/Math.PI-90;
 const sleeve=`M${sx} ${sy}L${ex} ${ey}L${wx} ${wy}`;
 const hx=l?316:729,hy=l?817:817;
 return `<g><path d="${sleeve}" fill="none" stroke="${ink}" stroke-width="117" stroke-linecap="round" stroke-linejoin="round"/><path d="${sleeve}" fill="none" stroke="${cream}" stroke-width="101" stroke-linecap="round" stroke-linejoin="round"/>
 <g transform="translate(${wx} ${wy}) rotate(${angle}) translate(${-hx} ${-hy})"><g mask="url(#hand${side})"><use href="#original"/></g><rect x="${hx-47}" y="${hy-29}" width="94" height="40" rx="12" fill="${cream}" stroke="${ink}" stroke-width="10"/></g></g>`;
}
function frame(t){
 const active=1-ramp(t,3.1,3.65)+ramp(t,7.9,8.5);
 const beat=2*Math.PI*1.6*t;
 const dance=clamp(active);
 const enter=ramp(t,.45,2.1),leave=ramp(t,10.8,12.7);
 const x=50+900*(1-enter)-1000*leave;
 const bounce=Math.abs(Math.sin(beat))*(-12)*dance;
 const sway=Math.sin(beat/2)*3.4*dance;
 const touch=ramp(t,3.15,3.8)*(1-ramp(t,4.55,4.95))+ramp(t,6.55,7.1)*(1-ramp(t,7.85,8.35));
 const removed=ramp(t,3.95,4.55)*(1-ramp(t,7.15,7.8));
 const lookL=ramp(t,5,5.35)*(1-ramp(t,5.65,5.95));
 const lookR=ramp(t,5.9,6.2)*(1-ramp(t,6.4,6.7));
 const headAngle=-10*lookL+10*lookR+Math.sin(beat/2)*3*dance;
 let body=`<g transform="${rot(Math.sin(beat/2)*4*dance,478,760)}"><g mask="url(#pants)">${piece('legL')}</g></g><g transform="${rot(-Math.sin(beat/2)*4*dance,578,760)}"><g mask="url(#pants)">${piece('legR')}</g></g>`;
 const movingHands=touch;
 const lt=[mix(240+30*Math.sin(beat/2),mix(375,413,removed),movingHands),mix(590-90*dance+30*Math.cos(beat/2),mix(235,403,removed),movingHands)];
 const rt=[mix(765+30*Math.cos(beat/2),mix(614,594,removed),movingHands),mix(590-95*dance+30*Math.sin(beat/2),mix(264,403,removed),movingHands)];
 body+=arm('L',lt)+arm('R',rt);
 body+=`<path d="M401 348Q480 322 589 348Q624 396 624 474L659 623Q688 683 650 694Q626 695 615 683Q520 691 399 742Q378 751 390 707L407 598L397 452Z" fill="${cream}" stroke="${ink}" stroke-width="14" stroke-linejoin="round"/><path d="M418 343Q482 412 576 348M407 419Q405 510 431 564M404 645L447 590M605 407L624 486" fill="none" stroke="${ink}" stroke-width="9" stroke-linecap="round"/>`;
 body+=`<g transform="translate(${-10*lookL+10*lookR} 0) ${rot(headAngle,500,320)}">${piece('head')}</g>`;
 body+=phones(removed);
 return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><rect width="720" height="1280" fill="#FBF2E3"/>${defs}<g transform="translate(${x.toFixed(2)} ${(155+bounce).toFixed(2)}) scale(.62)"><g transform="${rot(sway,515,1400)}">${body}</g></g></svg>`;
}
async function main(){
 const frames=path.join(DIR,'renders/frames');fs.mkdirSync(frames,{recursive:true});
 const previewTimes=[0,1.4,2.5,3.8,4.7,5.4,6.3,7.6,9,11.8,12.95];
 for(let i=0;i<previewTimes.length;i++){
  const svg=frame(previewTimes[i]);fs.writeFileSync(path.join(frames,`pose-${i}.svg`),svg);
  await sharp(Buffer.from(svg)).png().toFile(path.join(frames,`pose-${i}.png`));
 }
 if(process.argv.includes('--preview'))return;
 for(let i=0;i<FPS*DURATION;i++){
  await sharp(Buffer.from(frame(i/FPS))).png().toFile(path.join(frames,`${String(i).padStart(4,'0')}.png`));
  if(i%48===0)console.log(`frame ${i}/${FPS*DURATION}`);
 }
 const ff=process.env.FFMPEG || 'C:/Users/giova/AppData/Local/Programs/Stremio/ffmpeg.exe';
 const dest=path.join(DIR,'renders/margo-dancando-teste-v01.mp4');
 const result=spawnSync(ff,['-y','-framerate',String(FPS),'-i',path.join(frames,'%04d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',dest],{stdio:'inherit'});
 if(result.status!==0)throw new Error('Falha no render');
 console.log(dest);
}
main().catch(e=>{console.error(e);process.exitCode=1});
