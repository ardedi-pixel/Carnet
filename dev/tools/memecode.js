/* La page publiée dit-elle exactement la même chose que les sources, une fois les commentaires retirés ? (v9.4)
   node dev/tools/memecode.js avec-notes.html sans-notes.html
   Chaque script est relu mot par mot (acorn, fourni avec ESLint) ; les styles caractère par caractère hors commentaires et espaces ; le reste de la page aussi. */
const fs=require('fs'),path=require('path'),cp=require('child_process');
let acorn;try{const e=fs.realpathSync(cp.execSync('command -v eslint',{shell:'/bin/bash'}).toString().trim());acorn=require(require.resolve('acorn',{paths:[path.dirname(e)]}))}catch(e){console.log('ERREUR : acorn absent');process.exit(3)}
const [A,B]=process.argv.slice(2).map(f=>fs.readFileSync(f,'utf8'));
const coupe=h=>{const js=[],css=[];h=h.replace(/(<script(?![^>]*src)[^>]*>)([^]*?)(<\/script>)/g,(m,a,x,b)=>(js.push(x),a+b)).replace(/(<style[^>]*>)([^]*?)(<\/style>)/g,(m,a,x,b)=>(css.push(x),a+b));return {js,css,html:h.replace(/<!--[^]*?-->/g,'').replace(/\s+/g,' ')}};
/* mots du code : type et valeur ; retour à la ligne entre deux mots compris, car il peut changer le sens en JavaScript */
const mots=s=>{const o=[];let fin=0;for(const t of acorn.tokenizer(s,{ecmaVersion:'latest',allowHashBang:true})){const v=t.value&&t.value.pattern!==undefined?t.value.pattern+'/'+t.value.flags:String(t.value);o.push([t.type.label,v,/\n/.test(s.slice(fin,t.start)),t.start]);fin=t.end}return o};
/* styles : guillemets et adresses gardés tels quels, commentaires et espaces en trop retirés */
const styl=s=>{let o='';for(let i=0;i<s.length;){const c=s[i];if(c==='/'&&s[i+1]==='*'){const j=s.indexOf('*/',i+2);if(j<0)throw Error('commentaire de style non fermé');i=j+2;o+=' ';continue}
  if(c==='"'||c==="'"){let j=i+1;while(j<s.length&&s[j]!==c)j+=s[j]==='\\'?2:1;o+=s.slice(i,j+1);i=j+1;continue}o+=c;i++}return o.replace(/\s+/g,' ').replace(/ ?([{};]) ?/g,'$1')};
const P=[],a=coupe(A),b=coupe(B);let n=0;
if(a.js.length!==b.js.length||a.css.length!==b.css.length)P.push('nombre de scripts ou de styles différent');
else{a.js.forEach((s,i)=>{const x=mots(s),y=mots(b.js[i]);n+=x.length;for(let k=0;k<Math.max(x.length,y.length);k++)if(!x[k]||!y[k]||x[k][0]!==y[k][0]||x[k][1]!==y[k][1]||x[k][2]!==y[k][2]){P.push('script '+(i+1)+', mot '+k+' : « '+s.slice(...(x[k]?[Math.max(0,x[k][3]-40),x[k][3]+60]:[-60])).replace(/\s+/g,' ')+' »');break}});
  a.css.forEach((s,i)=>{const x=styl(s),y=styl(b.css[i]);if(x!==y){let k=0;while(x[k]===y[k])k++;P.push('style : « '+x.slice(Math.max(0,k-40),k+60)+' »')}})}
if(a.html!==b.html)P.push('le reste de la page est différent');
P.forEach(p=>console.log(' ✗ '+p));console.log('MÊME CODE : '+n+' mots comparés, '+(A.length-B.length)+' caractères de notes retirés, '+P.length+' différence(s)');process.exit(P.length?1:0);
