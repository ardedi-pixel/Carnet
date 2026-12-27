/* ===================== v9.4 : les pin's (dessins des badges) =====================
   Un badge = une forme et une couleur par famille (elles ne changent jamais, pour le reconnaître) + un motif.
   Ce qui change avec l'appli :
   - la matière suit le thème (PN_FIN) : nickel noir en Nuit, tube lumineux en Néon, craie, acier brossé, or massif, givre, cuivre… ;
   - un petit détail suit la saison, comme la veste (seaNow()) : neige, fleur, soleil, feuille. Rien en Minimal.
   pinSvg(b,o)  le pin's gagné ; o.br = reflet qui passe, o.nu = sans ombre
   pinOff(b,g)  pas encore gagné : contour seul, ou motif gris (g)
   pinDefs()    dégradés communs, refaits quand le thème ou la saison change (à appeler avant de dessiner)
   pinCoin(b,d) le pin's en volume : face, tranche, dos avec son attache et la date */
import { S, THEMES, thKey, seaNow, chMix, esc } from './app'
export const PN_FAM={ // f : émail, l : éclat (rayons, étincelles, néon)
 r:{n:'Records',f:'#1b1b20',l:'#f2c23d'},f:{n:'Force',f:'#a83a40',l:'#ff8a85'},k:{n:'Skills',f:'#8e3f86',l:'#ee8fe0'},
 t:{n:'Minuteurs',f:'#2c5aa0',l:'#7db4ff'},d:{n:'Défis et objectifs',f:'#a04f0c',l:'#ffad4d'},p:{n:'Découverte',f:'#25704b',l:'#6fdc9c'}};
/* ---- formes ---- */
const rp=(P,r)=>{let d='';P.forEach((p,i)=>{const u=q=>{const x=q[0]-p[0],y=q[1]-p[1],l=Math.hypot(x,y);return (p[0]+x/l*r).toFixed(1)+' '+(p[1]+y/l*r).toFixed(1)};d+=(i?'L':'M')+u(P[(i+P.length-1)%P.length])+'Q'+p[0].toFixed(1)+' '+p[1].toFixed(1)+' '+u(P[(i+1)%P.length])});return d+'Z'};
const poly=(n,R,o)=>[...Array(n)].map((_,i)=>[R*Math.cos(o+i*2*Math.PI/n),R*Math.sin(o+i*2*Math.PI/n)]);
const scal=()=>{let d='';const n=14,R=28.5,c=a=>(R*Math.cos(a)).toFixed(2)+' '+(R*Math.sin(a)).toFixed(2);for(let i=0;i<n;i++)d+=(i?'':'M'+c(-Math.PI/n))+'A7.2 7.2 0 0 1 '+c((i+.5)*2*Math.PI/n);return d+'Z'};
const PN_SH={r:scal(),f:rp(poly(6,33,Math.PI/2),7),k:'M0-31C8-26 18-24 26-24Q28-24 28-22V2C28 17 14 27 0 32C-14 27-28 17-28 2V-22Q-28-24-26-24C-18-24-8-26 0-31Z',t:'M0-30A30 30 0 1 1 0 30A30 30 0 1 1 0-30Z',d:rp(poly(4,36,0),9),p:rp([[-28,-28],[28,-28],[28,28],[-28,28]],13)};
const GS={d:.86,k:.95};
/* ---- motifs (trait et remplissage : currentColor ; --em : couleur de l'émail) ---- */
const T=(t,y,s)=>'<text x="0" y="'+y+'" text-anchor="middle" font-family="Archivo,sans-serif" font-weight="900" font-size="'+s+'" fill="currentColor" stroke="none">'+t+'</text>';
const up=(g,n)=>'<g transform="translate(0 -9.5) scale(.62)">'+g+'</g>'+T(n,15,String(n).length>2?17:20);
const F=' fill="currentColor" stroke="none"',tete=(x,y,r)=>'<circle'+F+' cx="'+x+'" cy="'+y+'" r="'+(r||4.6)+'"/>',tr=(w,d)=>'<path stroke-width="'+w+'" d="'+d+'"/>',pl=d=>'<path'+F+' d="'+d+'"/>';
const G={
 cup:pl('M-9-13H9V-5a9 9 0 0 1-18 0z')+'<path d="M-9-10h-5v2a6 6 0 0 0 6 6M9-10h5v2a6 6 0 0 1-6 6"/>'+pl('M-2.4 2h4.8v6h-4.8zM-7.5 8h15v5h-15z'),
 x2:tr(4,'M-8-9L0-16l8 7')+T('×2',13,24),
 bar:tr(4.2,'M-19-15H19')+tr(4,'M-10-15L-7-5 0-1 7-5 10-15M0 0V13')+tete(0,-9.5),
 dips:tr(4.2,'M-20-1H-7M7-1H20M-15-1V14M15-1V14')+tr(4,'M-9-2L-5-8H5L9-2M0-8V10')+tete(0,-15),
 push:tete(-16,-8)+tr(5,'M-10-5L16 4M-9-4V8')+tr(3.6,'M-20 10H20'),
 lest:'<path stroke-width="3" stroke-dasharray="1 5" d="M-7-17L-3-9M7-17L3-9"/><circle'+F+' cx="0" cy="3" r="12.5"/><path style="stroke:var(--em)" stroke-width="3.8" d="M0-3V9M-6 3H6"/>',
 halt:tr(4.6,'M-9 0H9')+tr(6,'M-12-8V8M12-8V8')+tr(4.6,'M-18-4V4M18-4V4'),
 step1:'<path d="M-15 13V5h10v-9H5v-9h10"/>'+pl('M-15 13V5h10v8z')+'<path stroke-width="2.6" d="M-5 13H15V-13" opacity=".55"/>',
 stair:pl('M-18 12V4h12v-8H6v-8h12v24z'),
 star:pl('M0-16l4.8 10 11 1.4-8 7.7 2 10.9L0 8.7-9.8 14l2-10.9-8-7.7 11-1.4z'),
 mu:tete(0,-14,4.2)+tr(4.8,'M0-6V5M0 5L-4 15M0 5L4 15')+tr(4,'M0-6L-9-4-9 3M0-6L9-4 9 3')+tr(3.4,'M-17 4H17'),
 poi:tr(4.8,'M0 1V-7M-1-7L-3-17M1-7L3-17')+tr(4,'M0 2L-6 6-6 14M0 2L6 6 6 14')+tete(0,9.5,4)+tr(3.4,'M-14 16H14'),
 dra:tr(4,'M-13-17V17M-13-8L-3-2M-13 8L-3 0')+tr(5,'M-3-1L16-4')+tete(-3,-9,4),
 fl:tr(3.4,'M-15-13H15')+tr(4,'M-5-13L-6 3')+tr(5.2,'M-6 5H17')+tete(-14,4,4.2),
 watch:'<circle cx="0" cy="3" r="12"/><path d="M0 3l5-5M0-9v-5M-5-15h10"/>',
 pyr:pl('M-16 13V7h6V1h6v-7h8v7h6v6h6v6z'),
 loop:'<path d="M12-7A14 14 0 0 0-13-4M-12 7A14 14 0 0 0 13 4"/>'+pl('M15-14v10H5zM-15 14V4h10z'),
 bolt:pl('M4-17L-11 3h9l-3 14L11-4H2z'),
 cib:'<circle cx="0" cy="0" r="14"/><circle cx="0" cy="0" r="7"/>'+tete(0,0,2.6),
 flag:pl('M-16 14L-3-3l5 6 4-4 11 15z')+'<path d="M-3-3V-16"/>'+pl('M-3-17L9-12.5-3-8z'),
 gauge:'<path d="M-14 9A15 15 0 1 1 14 9"/>'+tr(4,'M0 5L8-6')+tete(0,5,3.6),
 book:'<rect x="-10" y="-14" width="22" height="28" rx="3.5"/><path d="M-13-7h5M-13 0h5M-13 7h5"/>'+tr(3.8,'M-4 1l4 4 7-9'),
 pins:pl('M0-16a7.5 7.5 0 0 1 7.5 7.5C7.5-3 0 3 0 3s-7.5-6-7.5-11.5A7.5 7.5 0 0 1 0-16z')+pl('M-11 0a5.5 5.5 0 0 1 5.5 5.5c0 4-5.5 8.5-5.5 8.5s-5.5-4.5-5.5-8.5A5.5 5.5 0 0 1-11 0zM11 0a5.5 5.5 0 0 1 5.5 5.5c0 4-5.5 8.5-5.5 8.5s-5.5-4.5-5.5-8.5A5.5 5.5 0 0 1 11 0z')+'<g style="fill:var(--em)" stroke="none"><circle cx="0" cy="-8.5" r="2.6"/><circle cx="-11" cy="5.5" r="1.9"/><circle cx="11" cy="5.5" r="1.9"/></g>',
 sais:'<g stroke-width="2"><path fill="#8fc7ff" d="M0 0V-15A15 15 0 0 0-15 0z"/><path fill="#8fd06a" d="M0 0H15A15 15 0 0 0 0-15z"/><path fill="#ffd23d" d="M0 0V15A15 15 0 0 0 15 0z"/><path fill="#e8792b" d="M0 0H-15A15 15 0 0 0 0 15z"/></g>'};
/* « bar 10 » : motif et nombre dessous */
const motif=g=>{const [k,n]=g.split(' ');return n?up(G[k],n):G[k]};
/* ---- matières, une par thème : m = métal (clair → foncé), b = trait extérieur, z = taille de l'émail (métal plus ou moins large),
   s / v = émail assombri / éclairci, o = éclat, gl = reflet, g = couleur du motif ---- */
const OR=['#fff4c0','#eebf45','#a87413','#f0cc62','#8c5f0c'];
const PN_FIN={
 nuit:{m:['#f7f8fb','#8f95a1','#3a3d45','#a4aab6','#24262c'],b:'#050507',z:.83,s:.1,gl:.42},
 neon:{neon:1,b:'#0b0819'},
 beton:{m:['#e3e5e7','#a3a7ac','#7b7f85','#b7babf','#63676d'],b:'#1b1d20',z:.8,gris:.3,gl:0,mat:1},
 craie:{craie:1,b:'#22332c'},
 minimal:{plat:1,b:'#ffffff'},
 sunset:{m:['#ffe3a8','#ff9f5f','#d64d74','#ff9466','#6d2d85'],b:'#2a0d2c',z:.83,s:.05,gl:.4,soir:1},
 or:{m:['#fff8dc','#f4cd55','#a87413','#fbe08a','#8c5f0c'],b:'#3a2705',z:.74,s:.32,gl:.34,g:'#ffe08a',ray:1},
 aurore:{m:['#c6fff2','#46dcbd','#5b78ea','#b684ff','#1f8f86'],b:'#04202a',z:.83,s:.12,gl:.4,voile:1},
 printemps:{m:['#fff0ea','#f2b8aa','#c8786b','#f9d0c4','#a5574e'],b:'#5e2a26',z:.83,v:.03,gl:.5},
 ete:{m:OR,b:'#3a2705',z:.83,vif:1,gl:.6},
 automne:{m:['#ffd8ae','#cd7c40','#75391a','#dc955d','#54280f'],b:'#2a1206',z:.81,s:.06,chaud:.12,gl:.3},
 hiver:{m:['#ffffff','#d3e6f8','#7e9cbc','#eaf4fd','#5a799b'],b:'#1d3149',z:.83,froid:.1,gl:.55}};
const fin=()=>PN_FIN[thKey()]||PN_FIN.nuit;
const lum=h=>{const c=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255).map(v=>v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4));return .2126*c[0]+.7152*c[1]+.0722*c[2]};
const ctr=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
/* couleurs d'une famille dans la matière du moment : e = émail, h = partie éclairée, d = partie sombre, g = motif, l = éclat. Le motif reste lisible sur l'émail (4,5:1), partie éclairée comprise (3:1) */
export function pinCol(f){const c=PN_FAM[f],M=fin(),L=c.l;
  if(M.neon)return {e:chMix('#0b0819',c.f,.22),h:chMix('#0b0819',c.f,.3),d:'#0b0819',g:chMix(L,'#ffffff',.35),l:L};
  if(M.craie){const e=chMix('#22332c',c.f,f==='r'?0:.34);return {e,h:e,d:e,g:'#f6f3e6',l:chMix(L,'#f6f3e6',.35)}}
  let e=c.f;if(M.gris)e=chMix(e,'#5a5d62',M.gris);if(M.chaud)e=chMix(e,'#8a4a12',M.chaud);if(M.froid)e=chMix(e,'#2f5f96',M.froid);if(M.s)e=chMix(e,'#000000',M.s);if(M.v)e=chMix(e,'#ffffff',M.v);
  const g=M.g||(f==='r'?'#ffd766':'#fff6e8');while(ctr(e,g)<4.6)e=chMix(e,'#000000',.06);
  if(M.plat)return {e,h:e,d:e,g,l:L};
  let k=M.vif?.36:.28,h=chMix(e,L,k);while(ctr(h,g)<3.1&&k>.02){k-=.03;h=chMix(e,L,k)}
  return {e,h,d:chMix(e,'#000000',M.mat?.12:.28),g,l:L}}
const grad=(id,L,x)=>'<linearGradient id="'+id+'" '+(x||'x1="0" y1="0" x2="1" y2="1"')+'>'+L.map((c,i)=>'<stop offset="'+(L.length>1?i/(L.length-1):0).toFixed(2)+'" stop-color="'+c+'"/>').join('')+'</linearGradient>';
const blanc=(id,L,x)=>'<linearGradient id="'+id+'" '+(x||'')+'>'+L.map(s=>'<stop offset="'+s[0]+'" stop-color="#fff" stop-opacity="'+s[1]+'"/>').join('')+'</linearGradient>';
let fait='';
export function pinDefs(){const M=fin(),k=thKey();let o=document.getElementById('pnDefs');if(o&&fait===k)return;fait=k;
  if(!o){o=document.createElementNS('http://www.w3.org/2000/svg','svg');o.id='pnDefs';o.setAttribute('width','0');o.setAttribute('height','0');o.setAttribute('aria-hidden','true');document.body.appendChild(o)}
  const m=M.m||['#e9ebef','#7d838e','#c3c7cf'];
  o.innerHTML='<defs>'+grad('pnM',m)+grad('pnN',m.slice().reverse())+grad('pnO',OR)+grad('pnB',['#e9ebef','#7d838e','#c3c7cf'])
   +blanc('pnR',[[0,M.gl||0],[.5,(M.gl||0)*.14],[.51,0]],'x1="0" y1="0" x2=".5" y2="1"')+blanc('pnW',[[0,0],[.5,.9],[1,0]])
   +'<linearGradient id="pnV" x1="0" y1=".2" x2="1" y2=".6"><stop offset="0" stop-color="#5cffc8" stop-opacity="0"/><stop offset=".3" stop-color="#5cffc8" stop-opacity=".2"/><stop offset=".65" stop-color="#8f7bff" stop-opacity=".34"/><stop offset="1" stop-color="#8f7bff" stop-opacity="0"/></linearGradient>'
   +Object.keys(PN_FAM).map(f=>{const c=pinCol(f);return (M.soir?grad('pnE'+f,[c.h,c.e,chMix(c.e,'#3b1450',.45)],'x1="0" y1="0" x2="0" y2="1"'):'<radialGradient id="pnE'+f+'" cx=".35" cy=".25" r=".95"><stop offset="0" stop-color="'+c.h+'"/><stop offset=".6" stop-color="'+c.e+'"/><stop offset="1" stop-color="'+c.d+'"/></radialGradient>')
     +'<clipPath id="pnC'+f+'"><path transform="scale('+(M.z||.9)+')" d="'+PN_SH[f]+'"/></clipPath><clipPath id="pnS'+f+'"><path transform="scale(.985)" d="'+PN_SH[f]+'"/></clipPath>'}).join('')+'</defs>'}
/* ---- détail de saison, posé sur le métal ---- */
const POSD={r:[21,21],f:[21.5,19],k:[20.5,17],t:[21,21],d:[17,17],p:[21.5,21.5]},DYN={r:-2,f:-3.4,k:1,t:-1.6,d:-3,p:1};
function detail(f){const M=fin();if(M.plat)return '';const s=seaNow(),cr=M.craie,[x,y]=POSD[f],ol=cr?'none':'rgba(0,0,0,.45)';
  if(s==='winter')return '<g clip-path="url(#pnS'+f+')"><g transform="translate(0 '+DYN[f]+')">'+(cr?'':'<path d="M-39-39H39V-17C31-13 28-20 20-18.5C13-16 9-22.5 2-20C-6-16.5-10-23-17-19.5C-24-15.5-29-21-39-15Z" fill="#9db9d6"/>')+'<path d="M-39-39H39V-19C31-15 28-22 20-20.5C13-18 9-24.5 2-22C-6-18.5-10-25-17-21.5C-24-17.5-29-23-39-17Z" fill="#fff"'+(cr?' opacity=".85"':'')+'/></g></g>';
  let d='';
  if(s==='spring')d=[0,72,144,216,288].map(a=>'<path transform="rotate('+a+')" d="M0-1.5C-4.4-3.5-4.2-8.8-1.4-9.3L0-8.2 1.4-9.3C4.2-8.8 4.4-3.5 0-1.5Z" fill="'+(cr?'#f6cfd8':'#ffc4d6')+'" stroke="'+ol+'" stroke-width=".9"/>').join('')+'<circle r="2.3" fill="#ffd23d"/>';
  else if(s==='summer')d='<path d="'+[0,45,90,135,180,225,270,315].map(a=>{const c=Math.cos(a*Math.PI/180),q=Math.sin(a*Math.PI/180);return 'M'+(c*7).toFixed(1)+' '+(q*7).toFixed(1)+'L'+(c*10).toFixed(1)+' '+(q*10).toFixed(1)}).join('')+'" stroke="#ffb21f" stroke-width="2.6" stroke-linecap="round" fill="none"/><circle r="5.6" fill="#ffe14a" stroke="'+(cr?'none':'#d9860a')+'" stroke-width="1"/>';
  else d='<g transform="rotate(38)"><path d="M0 11V5M0 5C-3 6-8 5-9 1C-6 1-6-1-9-4C-5-4-4-5-4-8C-2-7-1-8 0-11C1-8 2-7 4-8C4-5 5-4 9-4C6-1 6 1 9 1C8 5 3 6 0 5Z" fill="'+(cr?'#f0b98a':'#f0872f')+'" stroke="'+(cr?'#f0b98a':'#7a2c0a')+'" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"/><path d="M0 5V-6M0 1L-4-2M0 1L4-2" stroke="'+(cr?'#22332c':'#8f3a10')+'" stroke-width=".9" fill="none" stroke-linecap="round"/></g>';
  return '<g transform="translate('+x+' '+y+')">'+d+'</g>'}
const VB=' viewBox="-39 -39 78 78" aria-hidden="true" focusable="false"';
const gly=(b,c,e,w)=>'<g color="'+c+'" style="--em:'+e+'" fill="none" stroke="currentColor" stroke-width="'+(w||3.2)+'" stroke-linecap="round" stroke-linejoin="round" transform="scale('+(GS[b.f]||1)+')">'+motif(b.g)+'</g>';
const RAY=[...Array(24)].map((_,i)=>{const a=i*Math.PI/12;return 'M'+(Math.cos(a)*15).toFixed(1)+' '+(Math.sin(a)*15).toFixed(1)+'L'+(Math.cos(a)*38).toFixed(1)+' '+(Math.sin(a)*38).toFixed(1)}).join('');
const GRAIN=[...Array(26)].map((_,i)=>'<circle cx="'+((i*37)%54-27)+'" cy="'+((i*23+7)%54-27)+'" r="'+(i%3?.7:1.1)+'"/>').join('');
const HACH=[...Array(12)].map((_,i)=>'M'+(-44+i*8)+' 34L'+(-10+i*8)+'-34').join('');
export function pinSvg(b,o){o=o||{};const f=b.f,s=PN_SH[f],M=fin(),c=pinCol(f),omb=o.nu?'':'<path transform="translate(0 2.6)" d="'+s+'" fill="#000" opacity="'+(M.plat?.14:.28)+'"/>',br=o.br?'<g clip-path="url(#pnC'+f+')"><rect class="pnw" x="-17" y="-50" width="34" height="100" fill="url(#pnW)" transform="translate(-90 0) rotate(24)"/></g>':'';let h;
  if(M.neon)h=omb+'<path d="'+s+'" fill="'+M.b+'"/><g fill="none" stroke="'+c.l+'"><path transform="scale(.88)" d="'+s+'" stroke-width="9" opacity=".22"/><path transform="scale(.88)" d="'+s+'" stroke-width="5" opacity=".4"/><path transform="scale(.88)" d="'+s+'" stroke-width="2.6"/><path transform="scale(.88)" d="'+s+'" stroke="#fff" stroke-width=".9" opacity=".85"/></g><g class="om" opacity=".32">'+gly(b,c.l,M.b,7.5)+'</g>'+gly(b,c.g,M.b);
  else if(M.craie)h=omb+'<path d="'+s+'" fill="'+c.e+'"/><g clip-path="url(#pnC'+f+')"><path d="'+HACH+'" stroke="'+c.l+'" stroke-width="1.5" opacity=".3" fill="none"/></g><g fill="none" stroke="'+c.l+'" stroke-linecap="round"><path transform="scale(.93)" d="'+s+'" stroke-width="2.6" stroke-dasharray="17 1.5 7 1 11 2"/><path transform="scale(.9) rotate(1.5)" d="'+s+'" stroke-width="1.3" stroke-dasharray="5 2 12 3" opacity=".6"/></g>'+gly(b,c.g,c.e,3);
  else if(M.plat)h=omb+'<path d="'+s+'" fill="'+M.b+'"/><path transform="scale(.92)" d="'+s+'" fill="'+c.e+'"/>'+gly(b,c.g,c.e);
  else h=omb+'<path d="'+s+'" fill="url(#pnM)" stroke="'+M.b+'" stroke-width="1.4"/><path transform="scale('+((1+M.z)/2-.03).toFixed(3)+')" d="'+s+'" fill="url(#pnN)"/><path transform="scale('+M.z+')" d="'+s+'" fill="url(#pnE'+f+')"/>'
    +'<g clip-path="url(#pnC'+f+')">'+(M.ray?'<path d="'+RAY+'" stroke="#f5c542" stroke-width=".9" opacity=".5"/>':'')+(M.voile?'<path d="M-39 2C-22-20-8 14 8-6S30-16 39-10V14C24 6 16 24 2 20S-24 22-39 26Z" fill="url(#pnV)"/>':'')+(M.mat?'<g fill="#000" opacity=".3">'+GRAIN+'</g>':'')+(M.soir?'<path d="M-39 19H39M-39 24H39M-39 29H39" stroke="#ffb35c" stroke-width="1.5" opacity=".5"/>':'')+'</g>'
    +'<g class="om" transform="translate(0 1.2)" opacity=".4">'+gly(b,'#000','transparent')+'</g>'+gly(b,c.g,c.e)+(M.gl?'<g clip-path="url(#pnC'+f+')"><path d="M-39-39H39V-4C14-14-14-8-39 8z" fill="url(#pnR)"/></g>':'');
  return '<svg'+VB+'>'+h+detail(f)+br+'</svg>'}
/* pas encore gagné : deux traits (un clair, un foncé) pour se voir sur les quatre vestes ; g = motif gris (dans la liste) */
export function pinOff(b,g){return '<svg'+VB+' class="pnoff'+(g?' g':'')+'"><path class="a" transform="scale(.94)" d="'+PN_SH[b.f]+'"/><path class="b" transform="scale(.94)" d="'+PN_SH[b.f]+'"/>'+(g?gly(b,'currentColor','transparent'):'')+'</svg>'}
/* le pin's en volume, pour l'animation : dos, tranche, face (data-c : r = face, v = dos ; la bonne est choisie par l'angle, 72_badges.mjs) */
export function pinCoin(b,d){const s=PN_SH[b.f],M=fin(),m=M.m||(M.plat?['#fff','#d9dade','#a9acb3','#fff','#8f939b']:M.craie?['#dfe6df','#8fa297','#5d7267','#c8d3ca','#46584f']:['#5a4b8c','#3a2f66','#1d1740','#4b3e7c','#120e2a']);
  return '<svg'+VB+' data-c="v" style="transform:translateZ(-6px) rotateY(180deg)"><path d="'+s+'" fill="url(#pnB)" stroke="#3a3d44" stroke-width="1.4"/><path transform="scale(.86)" d="'+s+'" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.5"/><circle cy="-4" r="9.5" fill="url(#pnO)" stroke="#5a3e08"/><circle cy="-4" r="3.2" fill="#5a3e08"/><path d="M-9.5-4C-18-13-18 5-9.5-4M9.5-4C18-13 18 5 9.5-4" fill="url(#pnO)" stroke="#5a3e08"/><text y="17" text-anchor="middle" font-family="Archivo,sans-serif" font-weight="800" font-size="6" fill="#26292f">'+esc(d)+'</text></svg>'
   +[-5,-3,-1,1,3,5].map(z=>'<svg'+VB+' style="transform:translateZ('+z+'px)"><path d="'+s+'" fill="'+m[z>3?1:2]+'"/></svg>').join('')+pinSvg(b,{br:1,nu:1}).replace('<svg','<svg data-c="r" style="transform:translateZ(6px)"')}
