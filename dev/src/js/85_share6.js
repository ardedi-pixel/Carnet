/* ===================== v6 : partage (cartes, autocollants) ===================== */
const FMT6={story:['Story','9:16',1080,1920],carre:['Carré','1:1',1080,1080],postale:['Carte postale','3:2',1500,1000]};
/* v9.3 : les couleurs ajustées de l'appli (4,5:1 sur le fond, les cases et le halo) : a pour une forme, at pour un texte, ag pour un très grand (3:1 suffit, couleur plus vive), hal = force du halo */
function shTheme(){const th=curTh(),v=th.v,L=!!th.light,r=getComputedStyle(document.documentElement),a=r.getPropertyValue('--lead').trim(),hal=L&&chLum(a)<.15?.1:.25,fonds=[v.bg,v.card2,chMix(v.bg,a,hal),chMix(v.bg,'#7878c8',.16)];return {bg:v.bg,card:v.card2,ink:v.ink,mute:chFit(v.mute,fonds,!L),a,at:chFit(a,fonds,!L),ag:chFit(a,fonds,!L,3),onA:r.getPropertyValue('--on-lead').trim(),hal,F:'"Archivo","Inter",system-ui,sans-serif',FT:'"Inter",system-ui,sans-serif'}}
function shBase(g,W,H,t){g.fillStyle=t.bg;g.fillRect(0,0,W,H);let gr=g.createRadialGradient(W*.92,H*.06,20,W*.92,H*.06,Math.max(W,H)*.75);gr.addColorStop(0,t.a+Math.round(t.hal*255).toString(16));gr.addColorStop(1,t.a+'00');g.fillStyle=gr;g.fillRect(0,0,W,H);
  gr=g.createRadialGradient(W*.05,H*.95,10,W*.05,H*.95,Math.max(W,H)*.6);gr.addColorStop(0,'rgba(120,120,200,.16)');gr.addColorStop(1,'rgba(120,120,200,0)');g.fillStyle=gr;g.fillRect(0,0,W,H)}
async function shHead(g,x,y,t,sub){const lg=await svgImg(iconDoc(S.icon));g.save();rrect(g,x,y,110,110,28);g.clip();if(lg)g.drawImage(lg,x,y,110,110);g.restore();g.fillStyle=t.ink;g.font='900 40px '+t.F;g.fillText('Carnet de séances',x+136,y+48);g.fillStyle=t.mute;g.font='600 30px '+t.FT;g.fillText(sub,x+136,y+92)}
function shFoot(g,W,H,t){g.fillStyle=t.a;g.fillRect(72,H-64,110,8);g.fillStyle=t.mute;g.font='700 26px '+t.FT;g.fillText('Fait avec Carnet de séances',204,H-52)}
function pills(g,x,y,maxX,list,t){list.forEach(p=>{g.font='800 30px '+t.F;const w=g.measureText(p[0]).width+48;if(x+w>maxX){x=72;y+=70}rrect(g,x,y,w,56,28);g.fillStyle=p[1];g.fill();g.fillStyle=p[2];g.fillText(p[0],x+24,y+38);x+=w+14});return y+70}
/* v9.3 : les trois chiffres à la même taille, réduite s'il le faut (avant : « 24 h… ») */
function statTiles(g,x,y,w,h,list,t){const n=list.length,gap=20,bw=(w-gap*(n-1))/n;let z=h>130?52:44;const F=()=>{g.font='900 '+z+'px '+t.F};F();while(z>26&&list.some(s=>g.measureText(s[0]).width>bw-46)){z-=2;F()}
  list.forEach((st,i)=>{const bx=x+i*(bw+gap);rrect(g,bx,y,bw,h,26);g.fillStyle=t.card;g.fill();g.fillStyle=t.at;F();g.fillText(st[0],bx+26,y+h*.52);g.fillStyle=t.mute;g.font='700 28px '+t.FT;g.fillText(fitTxt(g,st[1],bw-40),bx+26,y+h*.82)})}
async function charImg(pose,ex){return svgImg(charSvg(myChar({pose,ex:ex||'grin'})))}
function drawScene(g,place,k,x,y,w,h,r){return svgImg('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 100" preserveAspectRatio="xMidYMid slice" width="'+w+'" height="'+h+'"><defs>'+document.querySelector('svg defs').innerHTML+'</defs>'+scene(place,k).replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'')+'</svg>').then(im=>{if(!im)return;g.save();rrect(g,x,y,w,h,r||28);g.clip();g.drawImage(im,x,y,w,h);g.restore()})}
async function shOut(c,name){S.cnt.cards=(S.cnt.cards||0)+1;save();c.toBlob(b=>{if(b)shareFile(b,name)},'image/png')}
/* ---- choix du format (X1) ---- */
function sharePick(kind,arg){const prev=k=>'<span class="fmtp f-'+k+'"><i></i><b></b><b></b></span>',ss=kind==='sess'?S.sessions.find(x=>x.id===arg):null;
  const ext=ss?'<button type="button" class="fmt" data-shf="anim"><span class="rec"></span><span class="fmtp f-anim">'+sessAnimSvg(ss)+'</span><b>Vidéo</b><small>9:16 · animée</small></button>':kind==='month'?'<button type="button" class="fmt" data-shf="album"><span class="fmtp f-album"></span><b>Pochette</b><small>1:1 · album</small></button>':'';
  openSheet('<h3>Partager</h3><p class="findsub">'+(ss?'Choisis le format de l\'image ou de la vidéo.':'Choisis le format de l\'image.')+'</p><div class="fmts'+(ext?' f4':'')+'">'+ext+Object.entries(FMT6).map(([k,f])=>'<button type="button" class="fmt" data-shf="'+k+'">'+prev(k)+'<b>'+f[0]+'</b><small>'+f[1]+'</small></button>').join('')+'</div><button type="button" class="arow" data-stick="1">'+ico('sparkles')+'<span>Autocollants pour ta story</span>'+ico('chev')+'</button><div class="acts"><button type="button" class="btn ghost" id="gClose">Fermer</button></div>');sharePick.k=kind;sharePick.a=arg}
document.addEventListener('click',e=>{const b=e.target.closest('[data-shf],[data-stick],[data-stk]');if(!b)return;
  if(b.dataset.shf){const f=b.dataset.shf,k=sharePick.k,a=sharePick.a;closeSheet();if(f==='anim'){sessAnim(a);return}toast('Création de l\'image…');if(k==='sess')sessCard(a,f);else if(k==='rec')recCard(a,f);else if(k==='week')wkCard(a,f);else if(k==='month')moCard(a,f);return}
  if(b.dataset.stick){stickSheet();return}
  if(b.dataset.stk){stickMake(b.dataset.stk)}});
function shareCard(id){sharePick('sess',id)}
function recordCard(name,prev,v,unit){sharePick('rec',{name,prev,v,unit})}
function weekCard(wk){sharePick('week',wk)}
function monthCard(mk){sharePick('month',mk)}
/* ---- séance ---- */
/* v9.2.1 : résultat d'un exercice sur l'image : « EMOM 10 min · 81 rép. », « Pyramide 1→5→1 · 25 rép. », « 3 × 8–12 » si les séries diffèrent */
function shLig(L,n){return L.length>n?[...L.slice(0,n-1),['+'+(L.length-n+1)+' autres','']]:L} /* v9.3 : ce qui ne tient pas est annoncé */
function shPerf(p,x){if(!p)return '';if(noMax(p))return trS(s9FmTxt(p,x));const W=(Array.isArray(p.sets)?p.sets:[]).filter(z=>z.t!=='w'),R=k=>{const L=W.map(z=>+z[k]||0).filter(v=>v>0),mn=Math.min(...L),mx=+p[k]||0;return L.length>1&&mn<mx?mn+'–'+mx:String(mx)};let r='';
  if(p.sec)r=(p.s>1?p.s+' × ':'')+R('sec')+' s';else if(p.s&&p.r)r=p.s+' × '+R('r');else if(p.r)r=p.r+' rép.';else if(p.s)r=p.s+' série'+(p.s>1?'s':'');if(p.kg)r+=(r?' · ':'')+fmtN(p.kg)+' kg';return r}
async function sessCard(id,fmt){const s=S.sessions.find(x=>x.id===id);if(!s)return;try{await document.fonts.ready}catch(e){}const F=FMT6[fmt],W=F[2],H=F[3],c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),t=shTheme();shBase(g,W,H,t);
  const f=feelOf(s),meta=[plN[s.place],s.tod?todN[s.tod]:'',s.dur?fmtDur(s.dur):''].filter(Boolean).join(' · ')+(f?' · '+f:''),sets=Object.values(s.perf||{}).reduce((a,p)=>a+(p.s||0),0),vol=sVol(s),stats=[[sets?String(sets):'–','séries'],[s.dur?fmtDur(s.dur):'–','durée'],[vol?fmtKg(vol):'–','soulevés']];
  const exl=(s.ex.length?s.ex:['Séance notée']).map(n=>[n,shPerf(s.perf&&s.perf[n],n)]);
  const dateL=parse(s.date).toLocaleDateString(LOC(),{weekday:'long'}).toUpperCase(),who=shownName()?'La séance '+deMot(shownName()):'Ma séance';
  if(fmt==='postale'){await drawScene(g,s.place,s.date,48,48,W*.46,H-96,34);g.save();g.translate(W*.46-120,96);g.rotate(.08);rrect(g,0,0,130,150,8);g.fillStyle='#fff';g.fill();g.fillStyle=t.a;g.fillRect(12,12,106,96);g.fillStyle='#16171b';g.font='900 26px '+t.F;g.fillText(fitTxt(g,trS(plN[s.place]||'').toUpperCase(),106),14,138);g.restore();
    const x0=W*.46+90;g.fillStyle=t.at;g.font='800 34px '+t.F;g.fillText(dateL,x0,150);g.fillStyle=t.ink;g.font='900 84px '+t.F;g.fillText(dLong(s.date),x0,240);g.fillStyle=t.mute;g.font='600 30px '+t.FT;g.fillText(fitTxt(g,meta,W-x0-60),x0,292);
    let y=350;shLig(exl,6).forEach(e=>{g.font='800 32px '+t.F;const p=e[1]?g.measureText(e[1]).width+24:0;g.font='800 36px '+t.F;g.fillStyle=t.ink;g.fillText(fitTxt(g,e[0],W-x0-60-p),x0,y);if(e[1]){g.font='800 32px '+t.F;g.fillStyle=t.at;g.textAlign='right';g.fillText(e[1],W-60,y);g.textAlign='left'}y+=60});
    g.strokeStyle=t.mute;g.globalAlpha=.3;g.setLineDash([10,10]);g.beginPath();g.moveTo(x0-45,90);g.lineTo(x0-45,H-90);g.stroke();g.setLineDash([]);g.globalAlpha=1;g.fillStyle=t.mute;g.font='700 26px '+t.FT;g.fillText(who+' · Carnet de séances',x0,H-60);return shOut(c,'seance-'+s.date+'.png')}
  await shHead(g,72,72,t,who);const big=fmt==='story';let y=big?330:280;
  g.fillStyle=t.at;g.font='800 34px '+t.F;g.fillText(dateL,72,y);g.fillStyle=t.ink;g.font='900 '+(big?110:92)+'px '+t.F;g.fillText(dLong(s.date),72,y+(big?110:92));g.fillStyle=t.mute;g.font='600 32px '+t.FT;g.fillText(fitTxt(g,meta,W-144),72,y+(big?168:146));
  y=pills(g,72,y+(big?200:176),W-72,s.types.filter(okT).map(x=>[tyN[x],tyC[x],tyF[x]]),t)+10;
  const nE=Math.min(big?7:fmt==='carre'?4:6,exl.length);rrect(g,72,y,W-144,nE*76+36,28);g.fillStyle=t.card;g.fill();let yy=y+64;
  shLig(exl,nE).forEach(e=>{g.font='800 34px '+t.F;const p=e[1]?g.measureText(e[1]).width+24:0;g.font='800 36px '+t.F;g.fillStyle=t.ink;g.fillText(fitTxt(g,e[0],W-216-p),108,yy);if(e[1]){g.font='800 34px '+t.F;g.fillStyle=t.at;g.textAlign='right';g.fillText(e[1],W-108,yy);g.textAlign='left'}yy+=76});
  if(big){const ci=await charImg('thumbs');if(ci)g.drawImage(ci,W-460,H-720,420,420);statTiles(g,72,H-280,W-144,160,stats,t)}else if(fmt!=='carre')statTiles(g,72,H-250,W-144,150,stats,t);
  shFoot(g,W,H,t);shOut(c,'seance-'+s.date+'.png')}
/* ---- record (X2) ---- */
async function recCard(r,fmt){try{await document.fonts.ready}catch(e){}const F=FMT6[fmt],W=F[2],H=F[3],c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),t=shTheme();shBase(g,W,H,t);const u=unitL(r.unit),ci=await charImg('flex');
  if(fmt==='postale'){if(ci)g.drawImage(ci,40,(H-620)/2,620,620);const x0=700;g.fillStyle=t.at;g.font='900 44px '+t.F;g.fillText('NOUVEAU RECORD',x0,230);g.fillStyle=t.ink;g.font='900 70px '+t.F;g.fillText(fitTxt(g,r.name,W-x0-60),x0,320);
    g.fillStyle=t.ag;g.font='900 220px '+t.F;g.fillText(fmtN(r.v),x0,560);const w=g.measureText(fmtN(r.v)).width;g.fillStyle=t.ink;g.font='800 56px '+t.F;g.fillText(u,x0+w+20,560);if(r.prev>0){g.fillStyle=t.mute;g.font='700 38px '+t.FT;g.fillText('Ancien record : '+fmtN(r.prev)+' '+u,x0,640)}shFoot(g,W,H,t);return shOut(c,'record.png')}
  await shHead(g,72,72,t,shownName()?'Le record '+deMot(shownName()):'Mon record');const big=fmt==='story',cy=big?300:280;
  g.fillStyle=t.ag;g.font='900 '+(big?64:52)+'px '+t.F;g.fillText('NOUVEAU RECORD',72,cy);g.fillStyle=t.ink;g.font='900 '+(big?92:72)+'px '+t.F;g.fillText(fitTxt(g,r.name,W-144),72,cy+(big?110:88));
  g.fillStyle=t.ag;g.font='900 '+(big?300:220)+'px '+t.F;const ny=cy+(big?420:320);g.fillText(fmtN(r.v),72,ny);const w=g.measureText(fmtN(r.v)).width;g.fillStyle=t.ink;g.font='800 64px '+t.F;g.fillText(u,92+w,ny);
  if(r.prev>0){g.fillStyle=t.mute;g.font='700 40px '+t.FT;g.fillText('Avant : '+fmtN(r.prev)+' '+u+'   ·   +'+fmtN(Math.round((r.v-r.prev)*10)/10),72,ny+80)}
  if(ci){const sz=big?720:(fmt==='carre'?380:520);g.drawImage(ci,W-sz-30,H-sz-80,sz,sz)}g.fillStyle=t.mute;g.font='700 30px '+t.FT;g.fillText(dLong(TK),72,H-110);shFoot(g,W,H,t);shOut(c,'record.png')}
/* ---- semaine et mois (X3) ---- */
async function wkCard(wk,fmt){try{await document.fonts.ready}catch(e){}const F=FMT6[fmt],W=F[2],H=F[3],c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),t=shTheme();shBase(g,W,H,t);const D=weekData(wk),e=add(parse(wk),6),ci=await charImg('cheer');
  const tl='Ma semaine',st=parse(wk).getDate()+' – '+dLong(key(e)),big=fmt==='story',x0=fmt==='postale'?640:72;
  if(fmt==='postale'){if(ci)g.drawImage(ci,30,(H-580)/2,580,580)}else await shHead(g,72,72,t,shownName()?'La semaine '+deMot(shownName()):'Ma semaine');
  let y=fmt==='postale'?190:(big?330:270);g.fillStyle=t.at;g.font='800 34px '+t.F;g.fillText(st.toUpperCase(),x0,y);g.fillStyle=t.ink;g.font='900 '+(big?110:88)+'px '+t.F;g.fillText(tl,x0,y+(big?110:90));y+=big?190:150;
  const cw=(W-x0-72-6*14)/7;D.days.forEach((k,i)=>{const ss=sOf(k),x=x0+i*(cw+14);rrect(g,x,y,cw,cw*1.25,22);g.fillStyle=ss.length?t.a:t.card;g.fill();g.fillStyle=ss.length?t.onA:t.mute;g.font='900 '+Math.round(cw*.34)+'px '+t.F;g.textAlign='center';g.fillText(DOWI()[i],x+cw/2,y+cw*.5);g.font='800 '+Math.round(cw*.26)+'px '+t.FT;g.fillText(ss.length?'✓':String(parse(k).getDate()),x+cw/2,y+cw*1.0);g.textAlign='left'});
  y+=cw*1.25+40;statTiles(g,x0,y,W-x0-72,big?170:150,[[String(D.n),'séance'+(D.n>1?'s':'')],[fmtDur(D.dur),'au total'],[String(D.recs),'record'+(D.recs>1?'s':'')]],t);
  if(ci&&fmt!=='postale'){const sz=big?700:Math.min(330,H-82-y-150);g.drawImage(ci,big?(W-sz)/2:W-sz-40,H-sz-(big?90:70),sz,sz)}shFoot(g,W,H,t);shOut(c,'semaine-'+wk+'.png')}
async function moCard(mk,fmt){if(fmt==='album')return albumCard(mk);try{await document.fonts.ready}catch(e){}const F=FMT6[fmt],W=F[2],H=F[3],c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),t=shTheme();shBase(g,W,H,t);const [y0,m0]=mk.split('-').map(Number),D=bilanData(mk),mn=mName(y0,m0-1,'long'),big=fmt==='story',pos=fmt==='postale',x0=pos?W*.5:72,who=shownName()?'Le mois '+deMot(shownName()):'Mon mois';
  if(pos)await drawScene(g,D.pl||'street',mk+'-15',48,48,W*.5-96,H-96,34);else await shHead(g,72,72,t,who);
  let y=pos?170:(big?330:260);g.fillStyle=t.at;g.font='800 34px '+t.F;g.fillText(String(y0),x0,y);g.fillStyle=t.ink;g.font='900 '+(big?120:90)+'px '+t.F;g.fillText(mn.charAt(0).toUpperCase()+mn.slice(1),x0,y+(big?120:92));y+=big?170:130;
  /* v9.3 : les semaines tiennent toujours au-dessus des chiffres (avant : les dernières passaient dessous), et le personnage prend la place qui reste */
  const first=new Date(y0,m0-1,1),dec=Math.round((first-monday(first))/864e5),nj=new Date(y0,m0,0).getDate(),nb=Math.ceil((dec+nj)/7),cw=(W-x0-72-6*10)/7,ht=big?170:pos?130:120,bas=pos?H-112:H-98,ch=big?cw*.78:Math.min(cw*.78,(bas-ht-12-y)/nb-10);
  for(let d=1;d<=nj;d++){const i=dec+d-1,ss=sOf(mk+'-'+pad(d)),ty0=ss.length?ss[0].types.filter(okT)[0]:'',x=x0+(i%7)*(cw+10),yy=y+Math.floor(i/7)*(ch+10);
    rrect(g,x,yy,cw,ch,14);g.fillStyle=ss.length?tyC[ty0]||t.a:t.card;g.fill();g.fillStyle=ss.length?tyF[ty0]||t.onA:t.mute;g.font='800 '+Math.round(cw*.3)+'px '+t.FT;g.textAlign='center';g.fillText(String(d),x+cw/2,yy+ch/2+cw*.105);g.textAlign='left'}
  y=big?y+nb*(ch+10)+20:bas-ht;statTiles(g,x0,y,W-x0-72,ht,[[String(D.n),'séance'+(D.n>1?'s':'')],[String(D.days),D.days>1?'jours actifs':'jour actif'],[fmtDur(D.dur),'au total']],t);
  if(big){const ci=await charImg('cheer'),sz=Math.min(560,H-106-y-ht);if(ci)g.drawImage(ci,(W-sz)/2,H-90-sz,sz,sz)}
  if(pos){g.fillStyle=t.mute;g.font='700 26px '+t.FT;g.fillText(who+' · Carnet de séances',x0,H-60)}else shFoot(g,W,H,t);shOut(c,'mois-'+mk+'.png')}
/* ---- D13 : le bilan du mois en pochette d'album, avec un titre trouvé selon le mois ---- */
function albumTitle(D,mk,fam,pl,top){if(!D.n)return 'Pause bien méritée';const c=[];if(D.recs>=3)c.push('Records en série');else if(D.recs)c.push('Nouveaux records');if(D.n>=16)c.push('Inarrêtable');else if(D.n>=12)c.push('Mois énorme');if(top>=Math.max(3,D.n*.4))c.push('Énergie pure');
  c.push({pull:'Accro à la barre',dip:'Dips à la chaîne',push:'Pompes en rafale',sq:'Jambes d\'acier'}[fam]||'En rythme');c.push({street:'Street Workout Tour',garage:'Garage Sessions',salle:'Live à la salle'}[pl]||'Chaque séance compte');
  let h=0;for(const ch of mk)h=(h*31+ch.charCodeAt(0))%997;return c[h%Math.min(2,c.length)]}
async function albumCard(mk){try{await document.fonts.ready}catch(e){}const W=1080,H=1080,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),t=shTheme(),[y0,m0]=mk.split('-').map(Number),D=bilanData(mk);
  const ss=S.sessions.filter(s=>s.date.startsWith(mk)),exc={};ss.forEach(s=>s.ex.forEach(x=>exc[x]=(exc[x]||0)+1));const tracks=Object.keys(exc).sort((a,b)=>exc[b]-exc[a]).slice(0,3),top=ss.filter(s=>s.feel===3).length;
  const title=albumTitle(D,mk,D.ex?exFam(D.ex):'',D.pl,top),onA=t.onA,R=420,cx=812,cy=540,sx=40,sy=160,Z=760;
  g.fillStyle='#121214';g.fillRect(0,0,W,H);let gr=g.createRadialGradient(W*.8,H*.2,10,W*.8,H*.2,W);gr.addColorStop(0,t.a+'33');gr.addColorStop(1,t.a+'00');g.fillStyle=gr;g.fillRect(0,0,W,H);
  g.beginPath();g.arc(cx,cy,R,0,6.2832);g.fillStyle='#0c0c0e';g.fill();for(let r=R-16;r>150;r-=8){g.beginPath();g.arc(cx,cy,r,0,6.2832);g.strokeStyle='rgba(255,255,255,'+(r%24<8?.08:.035)+')';g.lineWidth=2;g.stroke()}
  gr=g.createLinearGradient(cx-R,cy-R,cx+R,cy+R);gr.addColorStop(.38,'rgba(255,255,255,0)');gr.addColorStop(.5,'rgba(255,255,255,.1)');gr.addColorStop(.62,'rgba(255,255,255,0)');g.fillStyle=gr;g.beginPath();g.arc(cx,cy,R,0,6.2832);g.fill();
  g.beginPath();g.arc(cx,cy,136,0,6.2832);g.fillStyle=t.a;g.fill();g.beginPath();g.arc(cx,cy,10,0,6.2832);g.fillStyle='#121214';g.fill();g.fillStyle=onA;g.textAlign='center';g.font='900 34px '+t.F;g.fillText(String(y0),cx+72,cy-4);g.font='800 22px '+t.FT;g.fillText(fitTxt(g,new Date(y0,m0-1,15).toLocaleDateString(LOC(),{month:'short'}).replace('.','').toUpperCase(),110),cx+72,cy+30);
  g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=44;g.shadowOffsetX=16;g.fillStyle=t.a;g.fillRect(sx,sy,Z,Z);g.restore();
  g.save();g.beginPath();g.rect(sx,sy,Z,Z);g.clip();gr=g.createLinearGradient(sx,sy,sx+Z,sy+Z);const cl=onA!=='#ffffff';gr.addColorStop(0,cl?chLt(t.a,.25):t.a);gr.addColorStop(1,chDk(t.a,cl?.08:.4));g.fillStyle=gr;g.fillRect(sx,sy,Z,Z);
  const ox=sx+Z*.44,oy=sy+Z*.76;for(let i=0;i<28;i+=2){g.beginPath();g.moveTo(ox,oy);g.arc(ox,oy,Z*1.3,i/28*6.2832,(i+1)/28*6.2832);g.closePath();g.fillStyle='rgba(255,255,255,'+(cl?.16:.06)+')';g.fill()}
  const ci=await svgImg(charSvg(myChar({pose:'cheer',ex:'grin'})));if(ci)g.drawImage(ci,sx+Z*.19,sy+Z*.34,Z*.62,Z*.62);
  g.fillStyle=onA;g.textAlign='left';let fs=96;g.font='900 '+fs+'px '+t.F;const words=trS(title).toUpperCase().split(' '),lines=[''];words.forEach(w=>{const tr=(lines[lines.length-1]+' '+w).trim();if(g.measureText(tr).width>Z-90&&lines[lines.length-1])lines.push(w);else lines[lines.length-1]=tr});
  if(lines.length>2){fs=74;g.font='900 '+fs+'px '+t.F}lines.slice(0,3).forEach((l,i)=>g.fillText(l,sx+44,sy+108+i*fs*.98));
  g.font='800 32px '+t.FT;g.globalAlpha=.92;g.fillText(fitTxt(g,shownName()||'Carnet de séances',Z-90),sx+46,sy+118+Math.min(lines.length,3)*fs*.98);g.globalAlpha=1;
  if(tracks.length){g.font='800 24px '+t.FT;g.globalAlpha=.92;g.fillText('Face A',sx+46,sy+Z-150);g.font='700 26px '+t.FT;tracks.forEach((x,i)=>g.fillText((i+1)+'. '+fitTxt(g,x,250),sx+46,sy+Z-112+i*34));g.globalAlpha=1}
  g.beginPath();g.arc(sx+Z-112,sy+Z-118,80,0,6.2832);g.fillStyle='#fff';g.fill();g.lineWidth=5;g.strokeStyle='#1b1b1f';g.stroke();g.fillStyle='#16171b';g.textAlign='center';g.font='900 64px '+t.F;g.fillText(String(D.n),sx+Z-112,sy+Z-112);g.font='900 20px '+t.FT;g.fillText(D.n>1?'SÉANCES':'SÉANCE',sx+Z-112,sy+Z-80);g.restore();
  g.lineWidth=6;g.strokeStyle='#1b1b1f';g.strokeRect(sx+3,sy+3,Z-6,Z-6);g.textAlign='left';g.fillStyle='rgba(255,255,255,.55)';g.font='700 26px '+t.FT;g.fillText('Fait avec Carnet de séances',sx,sy+Z+62);shOut(c,'pochette-'+mk+'.png')}
/* ---- D14 : fin de séance animée : le perso refait l'exercice principal en boucle ---- */
const EXFAM=[['pull',/tract|pull|chin|muscle|singe|dead hang|rowing|australi|lever|mont[ée]es? de jambes/i],['dip',/dip/i],['push',/pomp|push|pike|hindu|archer|bench|développé/i],['sq',/squat|fente|lunge|pistol|jambe|leg press|saut|jump|mollet|calf|chaise|burpee/i]];
function exFam(n){const f=EXFAM.find(x=>x[1].test(n||''));return f?f[0]:'cheer'}
function mainEx(s){const p=s.perf||{};let best=s.ex[0]||'',bv=-1;s.ex.forEach(x=>{const q=p[x]||{},v=(q.s||1)*(q.r||0)+(q.sec||0)/3+(q.kg||0)/5;if(v>bv){bv=v;best=x}});return best}
/* v6.3 : cadrage serré par exercice (le perso remplit la carte au lieu de flotter dans le vide) */
const EXVB={pull:[0,8,200,224],dip:[0,34,200,226],push:[0,102,200,142],sq:[0,52,200,200]};
function sessAnimSvg(s){const f=exFam(mainEx(s)),A=CH_ANIM[f];return charAnim(myChar({ex:f==='cheer'?'grin':'effort',vb:EXVB[f]}),A[2],A[0],A[1])}
function sessArt(s){const f=exFam(mainEx(s)),v=EXVB[f];return '<span class="bxch'+(f==='cheer'?' sq2':v&&v[2]>v[3]?' wd':'')+'"'+(v?' style="aspect-ratio:'+v[2]+'/'+v[3]+'"':'')+'>'+sessAnimSvg(s)+'</span>'}
async function sessAnim(id){const s=S.sessions.find(x=>x.id===id);if(!s)return;
  if(!(window.MediaRecorder&&HTMLCanvasElement.prototype.captureStream)){toast('Vidéo impossible sur cet appareil : voici l\'image.');return sessCard(id,'story')}
  toast('Création de la vidéo…');try{await document.fonts.ready}catch(e){}
  const W=1080,H=1920,bg=document.createElement('canvas');bg.width=W;bg.height=H;const g=bg.getContext('2d'),t=shTheme();shBase(g,W,H,t);await shHead(g,72,72,t,shownName()?'La séance '+deMot(shownName()):'Ma séance');
  const ex=mainEx(s),fam=exFam(ex),A=CH_ANIM[fam],pr=shPerf(s.perf&&s.perf[ex],ex)
  g.fillStyle=t.at;g.font='800 34px '+t.F;g.fillText(parse(s.date).toLocaleDateString(LOC(),{weekday:'long'}).toUpperCase(),72,330);g.fillStyle=t.ink;g.font='900 110px '+t.F;g.fillText(dLong(s.date),72,440);
  g.font='900 56px '+t.F;g.fillStyle=t.ink;g.fillText(fitTxt(g,ex||'Séance notée',W-144),72,540);if(pr){g.font='800 44px '+t.F;g.fillStyle=t.at;g.fillText(pr,72,600)}
  const sets=Object.values(s.perf||{}).reduce((a,q)=>a+(q.s||0),0),vol=sVol(s);statTiles(g,72,H-280,W-144,160,[[sets?String(sets):'–','séries'],[s.dur?fmtDur(s.dur):'–','durée'],[vol?fmtKg(vol):'–','soulevés']],t);shFoot(g,W,H,t);
  const o=myChar({ex:fam==='cheer'?'grin':'effort'}),N=16,fr=[];for(let i=0;i<N;i++)fr.push(await svgImg(charAt(o,A[0],A[1],.5-.5*Math.cos(Math.PI*i/(N-1)))));
  if(fr.some(x=>!x)){toast('Vidéo impossible sur cet appareil : voici l\'image.');return sessCard(id,'story')}
  const ph=CH_POSE[A[0]].H||200,cw=fam==='push'?1000:ph>200?820:900,chh=cw*ph/200,cx=(W-cw)/2,cy=H-310-chh,v=document.createElement('canvas');v.width=720;v.height=1280;const vg=v.getContext('2d'),k=720/W;
  const mime=['video/mp4;codecs=avc1','video/mp4','video/webm;codecs=vp9','video/webm'].find(m=>{try{return MediaRecorder.isTypeSupported(m)}catch(e){return false}})||'';
  const dur=A[2]*1000,total=Math.max(4200,dur*3),draw=ms=>{const q=(ms%dur)/dur,e=q<.5?q*2:2-q*2;vg.drawImage(bg,0,0,720,1280);vg.drawImage(fr[Math.round(e*(N-1))],cx*k,cy*k,cw*k,chh*k)};draw(0);
  let rec;const chunks=[];try{rec=new MediaRecorder(v.captureStream(30),mime?{mimeType:mime,videoBitsPerSecond:5e6}:{})}catch(e){toast('Vidéo impossible sur cet appareil : voici l\'image.');return sessCard(id,'story')}
  rec.ondataavailable=e=>{if(e.data&&e.data.size)chunks.push(e.data)};
  await new Promise(res=>{rec.onstop=res;rec.start(250);const t0=performance.now();(function step(){const ms=performance.now()-t0;draw(ms);if(ms<total)requestAnimationFrame(step);else rec.stop()})()});
  const type=((rec.mimeType||mime||'video/webm').split(';')[0])||'video/webm',blob=new Blob(chunks,{type});
  if(blob.size<3000){toast('Vidéo impossible sur cet appareil : voici l\'image.');return sessCard(id,'story')}
  S.cnt.cards=(S.cnt.cards||0)+1;save();const name='seance-'+s.date+(type.includes('mp4')?'.mp4':'.webm');if(sessAnim.u)URL.revokeObjectURL(sessAnim.u);const u=sessAnim.u=URL.createObjectURL(blob);
  openSheet('<h3>Ta vidéo est prête</h3><video class="vidp" src="'+u+'" autoplay muted loop playsinline></video><div class="acts"><button type="button" class="btn ghost" id="gClose">Fermer</button><button type="button" class="btn" id="vidShare">'+ico('share')+' Partager</button></div>');
  const sb=$('vidShare');if(sb)sb.onclick=()=>shareFile(blob,name)}
/* ---- autocollants à fond transparent (X4) ---- */
function stickSheet(){const ws=wStreak();openSheet('<h3>Autocollants</h3><p class="findsub">Touche un autocollant : il est copié, colle-le dans ta story (ou partage-le).</p><div class="stks"><button type="button" class="stk6" data-stk="perso">'+charSvg(myChar({pose:'flex',ex:'grin'}))+'<span>Ton perso</span></button><button type="button" class="stk6" data-stk="flame">'+flame(Math.max(1,ws))+'<span>'+ws+' sem.</span></button><button type="button" class="stk6" data-stk="done">'+ico('check')+'<span>Séance faite</span></button><button type="button" class="stk6" data-stk="medal">'+ico('medal')+'<span>Médaille</span></button></div><div class="acts"><button type="button" class="btn ghost" id="gClose">Fermer</button></div>')}
async function stickMake(k){const N=600,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),t=shTheme(),F=t.F;g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=18;g.shadowOffsetY=8;
  const label=(txt,y,col,bg)=>{g.font='900 64px '+F;const w=g.measureText(txt).width+60;g.save();g.translate(N/2,y);g.rotate(-.05);rrect(g,-w/2,-50,w,90,26);g.fillStyle='#fff';g.fill();g.shadowColor='transparent';rrect(g,-w/2+8,-42,w-16,74,20);g.fillStyle=bg||t.a;g.fill();g.fillStyle=col||t.onA;g.textAlign='center';g.fillText(txt,0,14);g.restore()};
  if(k==='perso'){const im=await svgImg(charSvg(myChar({pose:'flex',ex:'grin'})));g.save();g.beginPath();g.arc(N/2,N/2-20,250,0,6.29);g.fillStyle='#fff';g.fill();g.shadowColor='transparent';g.beginPath();g.arc(N/2,N/2-20,234,0,6.29);g.clip();g.fillStyle=t.a;g.fillRect(0,0,N,N);if(im)g.drawImage(im,N/2-234,N/2-254,468,468);g.restore();label(shownName()||'Carnet',N-90)}
  else if(k==='flame'){const ws=wStreak(),im=await svgImg(flame(Math.max(1,ws)).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" width="400" height="480" '));if(im)g.drawImage(im,N/2-170,20,340,408);label(ws+' semaine'+(ws>1?'s':''),N-80,'#fff','#ff5a1f')}
  else if(k==='done'){g.save();g.translate(N/2,N/2);g.rotate(-.08);rrect(g,-250,-170,500,340,60);g.fillStyle='#fff';g.fill();g.shadowColor='transparent';rrect(g,-234,-154,468,308,48);g.fillStyle=t.a;g.fill();g.strokeStyle=t.onA;g.lineWidth=26;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(-150,-30);g.lineTo(-90,30);g.lineTo(10,-80);g.stroke();g.fillStyle=t.onA;g.font='900 58px '+F;const lf=g.measureText('FAIT').width;if(lf>168)g.font='900 '+Math.floor(58*168/lf)+'px '+F;g.fillText('FAIT',40,-20);g.font='800 40px '+t.FT;g.fillText(dShort(TK),40,40);g.font='800 30px '+t.FT;g.fillText('SÉANCE',-150,110);g.restore()}
  else{g.save();g.translate(N/2,N/2+30);g.fillStyle='#2d6cd4';g.beginPath();g.moveTo(-120,-300);g.lineTo(-30,-60);g.lineTo(30,-60);g.lineTo(120,-300);g.lineTo(60,-300);g.lineTo(0,-150);g.lineTo(-60,-300);g.closePath();g.fill();g.beginPath();g.arc(0,40,170,0,6.29);g.fillStyle='#fff';g.fill();g.shadowColor='transparent';const gr=g.createLinearGradient(-150,-110,150,190);gr.addColorStop(0,'#ffe680');gr.addColorStop(.55,'#f5c542');gr.addColorStop(1,'#c8930f');g.beginPath();g.arc(0,40,154,0,6.29);g.fillStyle=gr;g.fill();g.fillStyle='#a87a0c';g.font='900 120px '+F;g.textAlign='center';g.fillText('★',0,82);g.restore();label('RECORD',N-60,'#111114','#f5c542')}
  c.toBlob(async b=>{if(!b)return;try{if(navigator.clipboard&&window.ClipboardItem){await navigator.clipboard.write([new ClipboardItem({'image/png':b})]);toast('Autocollant copié : colle-le dans ta story ✓');return}}catch(e){}shareFile(b,'autocollant-'+k+'.png')},'image/png')}
function LOC(){return ({fr:'fr-BE',en:'en-GB'})[S.lang]||'fr-BE'}
function DEC(){return S.lang==='en'?'.':','}
