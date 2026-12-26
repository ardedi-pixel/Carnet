// Toutes les phrases composées du code, avec leurs trous (« '+'+n+' séance'+(n>1?'s':'') » → « +# séance », « +# séances ») : le contrôle des textes
// (i18n_static.py, phrases()) les remplit avec des exemples et demande à l'appli de les traduire. v9.3, B-092 : « 4/10 reps · 3 restants · fin 10:45 ».
// Sortie JSON : [[fichier, ligne, [morceau, …]]] ; morceau : texte, 1 (valeur inconnue), 2 (déjà traduit par trS)
const acorn=require('/opt/node-tools/node_modules/acorn'),fs=require('fs'),SRC=__dirname+'/../src/';
const F=['app.js',...fs.readdirSync(SRC+'js').filter(f=>/\.m?js$/.test(f)&&f!=='94_dict.js').map(f=>'js/'+f)];
const PASSE=new Set(['esc','emo','noEmo','String']),TRAD=new Set(['trS','spS','spJ']),IMG=/^(ico|ic|stk6?)$/,MOT=/\p{L}{2}/u,out=[];
let gr=7,S='';const alea=()=>(gr=gr*48271%2147483647)/2147483647,src=n=>S.slice(n.start,n.end),plus=n=>n.type==='BinaryExpression'&&n.operator==='+'||n.type==='TemplateLiteral';
const nom=n=>n.callee.type==='Identifier'?n.callee.name:n.callee.type==='MemberExpression'&&!n.callee.computed?n.callee.property.name:'';
const chaine=n=>n&&n.type==='Literal'&&typeof n.value==='string';
/* [a,b].filter(Boolean).join(' · ') : le tableau, ou rien */
function liste(n){if(n.type!=='CallExpression'||nom(n)!=='join'||!chaine(n.arguments[0]))return null;let T=n.callee.object;
  while(T.type==='CallExpression'&&T.callee.type==='MemberExpression'&&(nom(T)==='filter'||nom(T)==='map'&&/^(esc|String)$/.test(T.arguments[0]&&src(T.arguments[0]))))T=T.callee.object;return T.type==='ArrayExpression'?T:null}
const mots=n=>plus(n)?n.type==='TemplateLiteral'||mots(n.left)||mots(n.right):n.type==='ConditionalExpression'?mots(n.consequent)||mots(n.alternate):n.type==='CallExpression'||chaine(n);
/* choix(test) : quelle branche d'une condition est prise dans ce tirage */
function lire(n,choix){if(!n)return [1];
  if(n.type==='Literal')return [typeof n.value==='string'?n.value:n.value===null||typeof n.value==='boolean'?'':String(n.value)];
  if(n.type==='TemplateLiteral')return n.quasis.flatMap((q,i)=>[q.value.cooked,...(i<n.expressions.length?lire(n.expressions[i],choix):[])]);
  if(plus(n))return mots(n)?[...lire(n.left,choix),...lire(n.right,choix)]:[1]; /* « r+1 » : un calcul */
  if(n.type==='ConditionalExpression')return lire(choix(src(n.test))?n.consequent:n.alternate,choix);
  if(n.type==='LogicalExpression')return n.operator==='||'&&chaine(n.right)&&n.right.value&&!choix(src(n.left))?[n.right.value]:[1];
  if(n.type==='Identifier')return /^[A-Z]{3,}$/.test(n.name)?['<i>']:[1]; /* PLAY, TRASH : un dessin */
  if(n.type!=='CallExpression')return [1];
  const f=nom(n),L=liste(n);if(PASSE.has(f)&&n.arguments.length)return lire(n.arguments[0],choix);if(f==='deMot')return [choix('#de')?'d\'':'de ',...lire(n.arguments[0],choix)];if(TRAD.has(f))return [2];if(IMG.test(f))return ['<i>'];if(!L)return [1];
  const e=L.elements.map(x=>!x||x.type==='SpreadElement'?[1]:lire(x,choix)).filter(q=>q.some(z=>z!=='')),g=e.filter((_,i)=>e.length<2||choix('#'+n.start+'.'+i));
  return (g.length?g:e).flatMap((q,i)=>i?[n.arguments[0].value,...q]:q)}
const texte=n=>{let r=false;(function w(x){if(r||!x)return;if(chaine(x))r=MOT.test(x.value);else if(x.type==='TemplateLiteral')r=x.quasis.some(q=>MOT.test(q.value.cooked));else if(plus(x)){w(x.left);w(x.right)}
  else if(x.type==='ConditionalExpression'){w(x.consequent);w(x.alternate)}else if(x.type==='CallExpression'){x.arguments.forEach(w);const L=liste(x);if(L)L.elements.forEach(w)}})(n);return r};
/* branches d'une suite de conditions : si l'une est une phrase, les autres sont des textes aussi (« hier », seul, à côté de « il y a '+n+' jours ») */
const feuilles=n=>n.type==='ConditionalExpression'?[...feuilles(n.consequent),...feuilles(n.alternate)]:n.type==='LogicalExpression'&&n.operator==='||'?[...feuilles(n.left),...feuilles(n.right)]:[n];
for(const f of F){S=fs.readFileSync(SRC+f,'utf8');
  const a=acorn.parse(S,{ecmaVersion:'latest',sourceType:f.endsWith('.mjs')?'module':'script',allowReturnOutsideFunction:true,allowAwaitOutsideFunction:true,locations:true}),dire=(n,m)=>out.push([f.replace('js/',''),n.loc.start.line,m]);
  /* dans : on est déjà à l'intérieur d'une phrase (les conditions, esc(…) et les listes jointes en font partie) */
  (function voir(n,dans){const ph=plus(n)||liste(n),c=n.type==='ConditionalExpression';
    if(ph&&!dans&&texte(n)){const vus=new Set();for(let i=0;i<240&&!(i>15&&vus.size<3);i++){const M={},m=lire(n,i<2?()=>!i:t=>M[t]===undefined?(M[t]=alea()<.5):M[t]),j=JSON.stringify(m);if(!vus.has(j)){vus.add(j);dire(n,m)}}}
    if(c&&!dans){const L=feuilles(n);if(L.some(x=>plus(x)&&texte(x)||chaine(x)&&/\p{L}{2,} \S/u.test(x.value)))L.filter(x=>chaine(x)&&MOT.test(x.value)).forEach(x=>dire(x,[x.value]))}
    const d=ph||dans&&(c||n.type==='LogicalExpression'||n.type==='CallExpression'&&PASSE.has(nom(n)));
    for(const k in n){const v=n[k];if(k==='loc'||k==='test'&&c&&v){if(k==='test')voir(v,false);continue}if(Array.isArray(v))v.forEach(x=>x&&typeof x.type==='string'&&voir(x,!!d));else if(v&&typeof v.type==='string')voir(v,!!d)}})(a,false)}
process.stdout.write(JSON.stringify(out));
