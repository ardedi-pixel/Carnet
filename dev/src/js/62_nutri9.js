/* ===================== v9.0 : nutrition en texte libre (kcal et protéines seulement) =====================
   « 3 œufs, une boîte de sardines et un sandwich au poulet » : l'appli découpe, lit les quantités, retrouve chaque aliment
   dans sa base (FOODS : tables CIQUAL et USDA, pour 100 g) ou dans une petite liste de plats courants (valeurs moyennes),
   puis montre une liste à vérifier. Une taille ou une quantité incertaine est demandée ; un aliment inconnu se complète
   à la main ou se retire. Rien n'est ajouté au journal avant « Ajouter au jour ». Tout fonctionne hors ligne.
   Ce n'est pas un conseil : l'appli calcule ce qui est noté, sans objectif imposé. */
/* plats courants : [id, nom, kcal/100 g, prot/100 g, portions [[libellé, g]], taille variable] ; alias dans NXA */
const NX=[
 ['x_sand_poulet','Sandwich au poulet',220,11,[['petit',150],['moyen',220],['grand (demi-baguette)',300]],1],
 ['x_sand_jambon','Sandwich jambon-beurre',255,11.5,[['petit',150],['moyen',220],['grand (demi-baguette)',300]],1],
 ['x_sand_thon','Sandwich au thon',230,10.5,[['petit',150],['moyen',220],['grand (demi-baguette)',300]],1],
 ['x_sand_fromage','Sandwich au fromage',290,12,[['petit',150],['moyen',220],['grand (demi-baguette)',300]],1],
 ['x_sand','Sandwich (garniture moyenne)',240,10,[['petit',150],['moyen',220],['grand (demi-baguette)',300]],1],
 ['x_wrap','Wrap au poulet',210,11,[['1 wrap',200]],0],
 ['x_pizza','Pizza (moyenne)',250,10.5,[['1 part',120],['1 pizza entière',400]],1],
 ['x_burger','Hamburger',250,12.5,[['simple',110],['double ou maxi',220]],1],
 ['x_frites','Frites',300,3.4,[['petite',120],['moyenne',180],['grande',280]],1],
 ['x_kebab','Kebab (pita)',215,12,[['1 pita',350]],0],
 ['x_lasagne','Lasagnes',140,7.5,[['1 portion',300]],0],
 ['x_bolo','Spaghetti bolognaise',140,7,[['1 assiette',350]],0],
 ['x_croissant','Croissant',406,8.2,[['1 croissant',60]],0],
 ['x_painchoc','Pain au chocolat',414,7.5,[['1 pain au chocolat',70]],0],
 ['x_baguette','Baguette (pain blanc)',270,9,[['1 baguette',250],['1 morceau',60]],0],
 ['x_pain','Pain blanc',265,9,[['1 tranche',35]],0],
 ['x_pistolet','Pistolet (petit pain)',280,9.5,[['1 pistolet',50]],0],
 ['x_jambon','Jambon cuit',112,20,[['1 tranche',45]],0],
 ['x_fromage','Fromage (pâte pressée)',370,25,[['1 tranche',20],['1 portion',30]],0],
 ['x_gaufre','Gaufre',440,6,[['1 gaufre',90]],0],
 ['x_speculoos','Spéculoos',480,5.5,[['1 biscuit',7]],0],
 ['x_biscuit','Biscuit sec',470,6.5,[['1 biscuit',10]],0],
 ['x_cereales','Céréales du petit-déjeuner',380,8,[['1 bol',40]],0],
 ['x_barre_prot','Barre protéinée (moyenne)',360,30,[['1 barre',60]],0],
 ['x_chips','Chips',536,6.6,[['1 paquet',45]],0],
 ['x_soupe','Soupe de légumes',35,1.5,[['1 bol',300]],0],
 ['x_jus','Jus d\'orange',45,0.7,[['1 verre',200]],0],
 ['x_soda','Soda sucré',42,0,[['1 canette',330]],0],
 ['x_biere','Bière blonde',43,0.5,[['1 verre (25 cl)',250],['1 canette (33 cl)',330]],1],
 ['x_vin','Vin',83,0.1,[['1 verre',125]],0],
 ['x_cafe','Café noir',2,0.1,[['1 tasse',150]],0],
 ['x_the','Thé sans sucre',1,0,[['1 tasse',200]],0],
 ['x_eau','Eau',0,0,[['1 verre',250]],0]];
/*i18n-off*/ /* alias de recherche des plats (jamais affichés, donc pas traduits) */
const NXA={'x_eau':['eau','water'],
 'x_sand_poulet':['sandwich au poulet','sandwich poulet','sandwich de poulet','chicken sandwich'],
 'x_sand_jambon':['jambon beurre','sandwich au jambon','sandwich jambon','ham sandwich'],
 'x_sand_thon':['sandwich au thon','sandwich thon','tuna sandwich'],
 'x_sand_fromage':['sandwich au fromage','sandwich fromage','cheese sandwich'],
 'x_sand':['sandwich','sandwiche'],
 'x_wrap':['wrap'],
 'x_pizza':['pizza'],
 'x_burger':['hamburger','burger','cheeseburger'],
 'x_frites':['frite','fries'],
 'x_kebab':['kebab','pita','durum'],
 'x_lasagne':['lasagne','lasagna'],
 'x_bolo':['bolognaise','bolo','bolognese','spaghetti bolognese'],
 'x_croissant':['croissant'],
 'x_painchoc':['pain au chocolat','chocolatine'],
 'x_baguette':['baguette'],
 'x_pain':['pain','pain blanc','pain de mie','bread','toast'],
 'x_pistolet':['pistolet','petit pain'],
 'x_jambon':['jambon','ham'],
 'x_fromage':['fromage','gouda','emmental','cheddar','cheese'],
 'x_gaufre':['gaufre','waffle'],
 'x_speculoos':['speculoos','speculos'],
 'x_biscuit':['biscuit','cookie'],
 'x_cereales':['cereale','cereal','corn flakes','cornflakes','muesli','granola'],
 'x_barre_prot':['barre proteinee','barre de proteine','protein bar'],
 'x_chips':['chips','crisps'],
 'x_soupe':['soupe','potage','soup'],
 'x_jus':['jus d orange','jus','juice'],
 'x_soda':['coca','cola','soda','limonade'],
 'x_biere':['biere','pils','beer'],
 'x_vin':['vin','wine'],
 'x_cafe':['cafe','expresso','espresso','coffee'],
 'x_the':['the','tea']};

/* alias des aliments de la base (singulier, sans accents ; jamais affichés) */
const NA={oeuf:'oeuf',egg:'oeuf','blanc d oeuf':'blanc_oeuf','jaune d oeuf':'jaune_oeuf',sardine:'sardine_huile',saumon:'saumon_elevage','saumon sauvage':'saumon_sauvage',salmon:'saumon_elevage',maquereau:'maquereau',hareng:'hareng',cabillaud:'cabillaud','poisson blanc':'cabillaud',thon:'thon_nat',tuna:'thon_nat',crevette:'crevette',moule:'moule',
 'steak hache':'boeuf_hache15','boeuf hache':'boeuf_hache15','viande hachee':'boeuf_hache15',steak:'steak',boeuf:'steak',beef:'steak',poulet:'poulet_cuit',chicken:'poulet_cuit','cuisse de poulet':'poulet_cuisse',dinde:'dinde',turkey:'dinde',porc:'porc_filet',pork:'porc_filet','foie de volaille':'foie_volaille',foie:'foie_boeuf',
 'yaourt grec':'grec5','yaourt grec 0':'grec0',yaourt:'yaourt',yogourt:'yaourt',yogurt:'yaourt','greek yogurt':'grec5',skyr:'skyr',kefir:'kefir',cottage:'cottage','fromage blanc':'fromage_blanc0',parmesan:'parmesan',comte:'comte',feta:'feta',mozzarella:'mozza',mozza:'mozza',lait:'lait_demi',milk:'lait_demi','lait entier':'lait_entier',beurre:'beurre',butter:'beurre',
 'pomme de terre':'pdt_cuite',patate:'pdt_cuite',potato:'pdt_cuite','patate douce':'patate_douce','sweet potato':'patate_douce',riz:'riz_cuit',rice:'riz_cuit','riz complet':'riz_complet','flocon d avoine':'avoine',avoine:'avoine',porridge:'avoine',oat:'avoine',quinoa:'quinoa',pate:'pates',pasta:'pates',spaghetti:'pates',penne:'pates',tagliatelle:'pates',macaroni:'pates',fusilli:'pates','pain complet':'pain_complet',lentille:'lentilles',lentil:'lentilles','pois chiche':'pois_chiches',chickpea:'pois_chiches',
 banane:'banane',banana:'banane',pomme:'pomme',apple:'pomme',poire:'poire',orange:'orange',kiwi:'kiwi',myrtille:'myrtille',framboise:'framboise',fraise:'fraise',strawberry:'fraise',mure:'mure',mangue:'mangue',ananas:'ananas',raisin:'raisin',datte:'datte',pasteque:'pasteque',melon:'melon',miel:'miel',honey:'miel',
 epinard:'epinard',brocoli:'brocoli',broccoli:'brocoli',carotte:'carotte',carrot:'carotte',courgette:'courgette','haricot vert':'haricot_vert',poivron:'poivron',tomate:'tomate',tomato:'tomate',concombre:'concombre',salade:'salade',salad:'salade','chou fleur':'chou_fleur',kale:'kale','chou de bruxelles':'bruxelles',champignon:'champignon',oignon:'oignon',ail:'ail',asperge:'asperge','petit pois':'petits_pois',butternut:'butternut',courge:'butternut',betterave:'betterave',poireau:'poireau',
 'huile d olive':'huile_olive',huile:'huile_olive',avocat:'avocat',avocado:'avocat',olive:'olive_verte','olive noire':'olive_noire',amande:'amande',almond:'amande',noix:'noix',noisette:'noisette',cajou:'cajou','noix de cajou':'cajou','noix du bresil':'bresil','graine de courge':'graine_courge',chia:'chia','beurre de cacahuete':'beurre_cacahuete','beurre d arachide':'beurre_cacahuete','peanut butter':'beurre_cacahuete',chocolat:'chocolat',chocolate:'chocolat',whey:'whey','proteine en poudre':'whey',shaker:'whey','protein shake':'whey'}; /*i18n-on*/
const NNUM={un:1,une:1,a:1,an:1,one:1,deux:2,two:2,trois:3,three:3,quatre:4,four:4,cinq:5,five:5,six:6,sept:7,seven:7,huit:8,eight:8,neuf:9,nine:9,dix:10,ten:10,onze:11,douze:12,twelve:12,quinze:15,vingt:20,demi:.5,demie:.5,half:.5};
/* unités : masse (g par unité) ou portion (mot cherché dans les portions de l'aliment, sinon poids habituel) */
const NU=[[/^(kg|kilos?)\b/,'m',1000],[/^(g|gr|grammes?|grams?)\b/,'m',1],[/^(ml|millilitres?)\b/,'m',1],[/^(cl|centilitres?)\b/,'m',10],[/^(l|litres?|liters?)\b/,'m',1000],
 [/^(boites?|boxes?|cans?|conserves?)\b/,'boite',0],[/^(tranches?|slices?)\b/,'tranche',30],[/^(portions?|servings?)\b/,'portion',0],[/^(pots?)\b/,'pot',125],[/^(verres?|glass(es)?)\b/,'verre',250],[/^(bols?|bowls?)\b/,'bol',250],[/^(tasses?|cups?)\b/,'tasse',200],
 [/^(poignees?|handfuls?)\b/,'poignee',30],[/^(cuilleres? a soupe|c a soupe|cas|tbsp)\b/,'c a soupe',15],[/^(cuilleres? a cafe|c a cafe|cac|tsp)\b/,'c a cafe',5],[/^(parts?)\b/,'part',120],[/^(filets?)\b/,'filet',0],[/^(carres?)\b/,'carre',10],[/^(doses?|scoops?|mesurettes?)\b/,'dose',30],
 [/^(morceaux?|pieces?|pieces?)\b/,'morceau',0],[/^(assiettes?|plates?)\b/,'assiette',300],[/^(canettes?)\b/,'canette',330],[/^(bouteilles?|bottles?)\b/,'bouteille',500],[/^(barres?|bars?)\b/,'barre',50],[/^(paquets?|sachets?|packs?)\b/,'paquet',45]];
const n9Sing=t=>t.split(' ').map(w=>w.length>3&&/[sx]$/.test(w)&&!/(ss|ous|ais|nanas|ananas|cottage|noix|riz)$/.test(w)?w.slice(0,-1):w).join(' ');
const n9Norm=s=>nrm(s).replace(/[’'`]/g,' ').replace(/(\d),(\d)/g,'$1.$2').replace(/[^a-z0-9.,;+\/\n ]/g,' ').replace(/[ \t]+/g,' ');
let N9A=null;
function n9Alias(){if(N9A)return N9A;const L=[];Object.entries(NA).forEach(([a,id])=>{if(nfMap()[id])L.push([n9Sing(a),'f',id])});NX.forEach(x=>(NXA[x[0]]||[]).forEach(a=>{if(a!=='the'||S.lang!=='en')L.push([n9Sing(nrm(a)),'x',x[0]])})); /* v9.3 : « the » en anglais est un article, pas du thé */
  arr(S.nut&&S.nut.my).forEach(u=>{if(u&&u.id&&u.n)L.push([n9Sing(n9Norm(u.n).trim()),'f',u.id])});N9A=L.sort((a,b)=>b[0].length-a[0].length);return L}
function n9Food(kind,id){if(kind==='x'){const x=NX.find(q=>q[0]===id);return x?{id,n:x[1],k:x[2],p:x[3],por:x[4],amb:!!x[5],est:1}:null}const f=nf(id);return f?{id,n:f.n,k:+f.k||0,p:+f.p||0,por:f.por||[],amb:false}:null}
/* un morceau de texte → un élément à vérifier */
function n9Item(raw){let s=' '+n9Norm(raw).trim()+' ';
  s=s.replace(/ (j ai|jai|i had|i ate|mange|mangé|bu|pris|ce matin|ce midi|ce soir|au petit dejeuner|au dejeuner|au diner|au souper|environ|a peu pres|genre|about|around) /g,' ').replace(/ (j ai|mange|bu|pris) /g,' ').trim();
  let num=null,unit=null,g=0,m;
  if((m=s.match(/^(un|une|a|an|one) (demi|demie|half)\b\s*/))){num=.5;s=s.slice(m[0].length)}
  else if((m=s.match(/^(\d+(?:\.\d+)?)\s*\/\s*(\d+)\s*/))){num=+m[1]/(+m[2]||1);s=s.slice(m[0].length)}
  else if((m=s.match(/^(\d+(?:\.\d+)?)\s*/))){num=+m[1];s=s.slice(m[0].length)}
  else if((m=s.match(/^([a-z]+)\b\s*/))&&NNUM[m[1]]!==undefined&&!(m[1]==='a'&&!/^a [a-z]/.test(s))){num=NNUM[m[1]];s=s.slice(m[0].length)}
  else if((m=s.match(/^(quelques|plusieurs|un peu|some|a few)\b\s*/))){num=-1;s=s.slice(m[0].length)}
  if(num!==null&&num>0){for(const u of NU){const k=s.match(u[0]);if(k){unit=u;s=s.slice(k[0].length).trim();break}}}
  s=s.replace(/^(de la|de l|du|des|de|d|of)\b\s*/,'').replace(/^(la|le|les|l)\b\s*/,'').trim();
  if(!unit){const t=s.match(/(\d+(?:\.\d+)?)\s*(kg|g|gr|grammes?|ml|cl)\b/);if(t){const u=NU.find(q=>q[1]==='m'&&q[0].test(t[2]));g=+t[1]*(u?u[2]:1);s=(s.slice(0,t.index)+' '+s.slice(t.index+t[0].length)).replace(/\b(de|d)\s*$/,'').trim();num=null}}
  if(unit&&unit[1]==='m'){g=num*unit[2];unit=null;num=null}
  const txt=' '+n9Sing(s)+' ',hit=n9Alias().find(a=>txt.includes(' '+a[0]+' '));
  const it={raw:String(raw).trim(),q:s,n:num===null||num<0?null:num,g,unit:unit?unit[1]:'',k:null,p:null,need:'',pi:-1};
  if(!hit){it.need='unk';it.name=String(raw).trim().replace(/^\s*\d+(?:[.,]\d+)?\s*/,'')||String(raw).trim();return it}
  const f=n9Food(hit[1],hit[2]);it.f=f;it.name=f.n;
  if(g>0)return n9Calc(it);
  if(num===null||num<0){it.n=num<0?null:null;it.need='qty';return it}
  if(unit){const u=unit[1],L=f.por.map(([l,w])=>[nrm(l).replace(/\./g,''),w]),i=L.findIndex(([l])=>(' '+n9Sing(l)+' ').includes(' '+u+' '));
    if(i>=0){it.pi=i;it.g=num*f.por[i][1];return n9Calc(it)}
    const w=unit[2]||(f.por[0]&&f.por[0][1]);if(w&&!f.amb){it.g=num*w;it.est=1;return n9Calc(it)}}
  if(f.amb){it.need='size';return it}
  if(f.por[0]){it.pi=0;it.g=num*f.por[0][1];return n9Calc(it)}
  it.need='qty';return it}
function n9Calc(it){if(it.f&&it.g>0){it.k=it.f.k*it.g/100;it.p=it.f.p*it.g/100;it.need=''}return it}
function n9Parse(text){const t=n9Norm(text).replace(/\b(et|puis|ainsi que|and|then|plus)\b/g,',');return t.split(/[,;+\n]/).map(x=>x.trim()).filter(x=>x&&/[a-z]/.test(x)).map(n9Item)}
/* quantité lisible pour le journal : « 3 · 150 g », « 1 moyen · 220 g » */
function n9Qty(it){const c=it.n&&it.n>0?(it.n===.5?'1/2':fmtN(it.n)):'',por=it.pi>=0&&it.f&&it.f.por[it.pi]?it.f.por[it.pi][0]:'',u=it.unit&&!por?it.unit:'';
  const a=por?(c&&c!=='1'?c+' × '+por.replace(/^1 /,''):por):[c,u].filter(Boolean).join(' ');return [a,it.g>0?gfmt(it.g)+' g':''].filter(Boolean).join(' · ')}
/* ---- écran : champ de texte, liste à vérifier ---- */
let NT=null;
function n9Html(){const L=NT&&NT.items||[];
  let h='<div class="nt9"><label class="nt9l" for="nt9in">Qu\'as-tu mangé ?</label><div class="nt9a"><input id="nt9in" autocomplete="off" maxlength="300" enterkeyhint="go" placeholder="3 œufs, 100 g de riz" value="'+esc(NT&&NT.text||'')+'"><button type="button" class="btn sm" data-nt9="go">Calculer</button></div>';
  if(L.length){const ok=L.filter(it=>!it.need&&it.k!==null),tk=ok.reduce((a,it)=>a+it.k,0),tp=ok.reduce((a,it)=>a+it.p,0),wait=L.filter(it=>it.need).length;
    h+='<div class="nt9v" role="group" aria-label="À vérifier avant d\'ajouter"><div class="nl7h"><span>À vérifier</span>'+nl7x('Kcal','Prot')+'</div>'+L.map((it,i)=>n9Row(it,i)).join('')
      +'<div class="nl7s"><span>Total</span>'+nl7x(nfmt(tk),gfmt(tp))+'</div>'
      +(wait?'<p class="nt9w">'+esc(wait===1?'Une précision à donner avant d\'ajouter.':wait+' précisions à donner avant d\'ajouter.')+'</p>':'')
      +'<div class="nt9b"><button type="button" class="btn ghost sm" data-nt9="clear">Effacer</button><button type="button" class="btn sm" data-nt9="add"'+(ok.length&&!wait?'':' disabled')+'>Ajouter au jour</button></div>'
      +'<p class="nt9s">Valeurs moyennes (tables CIQUAL et USDA, plats : estimation). Touche une valeur pour la corriger.</p></div>'}
  return h+'</div>'}
function n9Row(it,i){const tag=it.f&&(it.f.est||it.est)?' <small class="nt9e">estimation</small>':'',num=(k,v,st)=>'<input type="text" inputmode="decimal" autocomplete="off" min="0" step="'+st+'" value="'+(v===null?'':esc(String(k==='k'?Math.round(v):r1(v))))+'" data-nt9v="'+i+':'+k+'" aria-label="'+esc(it.name+' · '+(k==='k'?'kcal':'protéines (g)'))+'">';
  let h='<div class="nt9r'+(it.need?' need':'')+'"><span class="nl7n"><span>'+esc(it.name)+tag+'</span><small>'+esc(it.need==='unk'?'Pas trouvé : entre les valeurs ou retire-le':it.need?'« '+it.raw+' »':n9Qty(it).replace(/ g$/,'\u00a0g'))+'</small></span>'
    +'<span class="nl7x">'+(it.need&&it.need!=='unk'?'':num('k',it.k,'1')+num('p',it.p,'0.1'))+'<button type="button" class="ib sm2" data-nt9rm="'+i+'" aria-label="'+esc('Retirer '+it.name)+'">'+ico('close')+'</button></span></div>';
  if(it.need==='size'||it.need==='qty'){const c=it.n&&it.n>0?it.n:1;
    h+='<div class="nt9q"><span>'+esc(it.need==='size'?(c>1?fmtN(c)+' × quelle taille ?':'Quelle taille ?'):'Combien ?')+'</span><div class="chips">'+it.f.por.map((p,j)=>'<button type="button" class="chip" data-nt9p="'+i+':'+j+'">'+esc(p[0]+' · '+gfmt(p[1]*(it.need==='size'?c:1))+' g')+'</button>').join('')
      +'<label class="nt9g"><input type="text" inputmode="decimal" autocomplete="off" min="1" step="1" placeholder="g" data-nt9g="'+i+'" aria-label="'+esc(it.name+' · grammes')+'"><span>g</span></label></div></div>'}
  return h}
function n9Draw(){const b=$('nt9box');if(b)b.innerHTML=n9Html()}
function n9Go(){const i=$('nt9in'),t=i?i.value.trim():'';if(!t){if(i)i.focus();return}N9A=null;NT={text:t,items:n9Parse(t)};n9Draw();
  const f=document.querySelector('.nt9r.need input,.nt9q .chip');if(!f){const a=document.querySelector('[data-nt9="add"]');if(a)a.focus({preventScroll:true})}}
function n9Add(){if(!NT)return;const L=NT.items.filter(it=>!it.need&&it.k!==null);if(!L.length||NT.items.some(it=>it.need))return;const day=nutD||TK,slot=nDayW(day)[day===TK?nutSlot():'d'],t=Date.now(),added=[];
  L.forEach((it,j)=>{const c={f:'q',n:it.name,q:n9Qty(it),g:100,v:[r1(it.k),r1(it.p||0),0,0,0],t:t+j};slot.push(c);added.push(c)});NT=null;nSave();nutRefresh();
  snack(added.length===1?'1 aliment ajouté':added.length+' aliments ajoutés','Annuler',()=>{added.forEach(c=>{const j=slot.indexOf(c);if(j>=0)slot.splice(j,1)});nSave();nutRefresh()})}
document.addEventListener('click',e=>{const b=e.target.closest('[data-nt9],[data-nt9rm],[data-nt9p]');if(!b)return;const d=b.dataset;
  if(d.nt9==='go'){n9Go();return}if(d.nt9==='add'){n9Add();return}if(d.nt9==='clear'){NT=null;n9Draw();const i=$('nt9in');if(i){i.value='';i.focus()}return}
  if(!NT)return;if(d.nt9rm!==undefined){if(!once9('rm',450))return;NT.items.splice(+d.nt9rm,1);if(!NT.items.length)NT=null;n9Draw();return}
  if(d.nt9p!==undefined){const [i,j]=d.nt9p.split(':').map(Number),it=NT.items[i];if(!it||!it.f)return;const c=it.need==='size'&&it.n>0?it.n:1;it.pi=j;it.n=c;it.g=c*it.f.por[j][1];n9Calc(it);n9Draw()}});
document.addEventListener('change',e=>{const t=e.target;if(!NT||!t.dataset)return;
  if(t.dataset.nt9g!==undefined){const it=NT.items[+t.dataset.nt9g],v=parseFloat(String(t.value).replace(',','.'));if(it&&v>0&&v<=5000){it.g=v;it.n=null;it.pi=-1;n9Calc(it);n9Draw()}return}
  if(t.dataset.nt9v!==undefined){const [i,k]=t.dataset.nt9v.split(':'),it=NT.items[+i],v=parseFloat(String(t.value).replace(',','.'));if(!it)return;
    if(String(t.value).trim()===''){if(k==='p')it.p=0;else return}else if(!(v>=0&&v<=(k==='k'?5000:500))){toast(k==='k'?'Entre des kcal entre 0 et 5000':'Entre des protéines entre 0 et 500 g');return}else it[k]=v;
    if(it.need==='unk'&&it.k!==null){it.need='';if(it.p===null)it.p=0}it.est=it.est||0;n9Draw()}});
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.id==='nt9in'){e.preventDefault();n9Go()}});
