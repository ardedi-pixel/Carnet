/* ===================== v8.6 : glossaire des termes sportifs (Outils > Ressources, et « ? » en contexte) =====================
   Définitions courtes et neutres ; rien n'est prescrit. glSheet(k) ouvre le glossaire sur un terme ; [data-gl="k"] partout. */
/* module isolé (v8.7) : seuls glSheet et glQ sont visibles ailleurs */
import { esc, openSheet, $ } from './app'
const GLOSS=[
 ['serie','Série','Un groupe de répétitions faites à la suite, sans pause.'],
 ['rep','Répétition (rép.)','Un mouvement complet, par exemple une traction de bras tendus à menton au-dessus de la barre.'],
 ['repos','Repos','La pause entre deux séries. Le minuteur peut la compter pour toi.'],
 ['charge','Charge','Le poids soulevé en plus du corps : barre, haltères, machine.'],
 ['lest','Lest','Un poids ajouté au poids du corps (ceinture, gilet) pour rendre un exercice plus dur.'],
 ['assist','Assistance','Une aide qui allège le poids du corps (élastique, machine). Moins d\'assistance = plus difficile.'],
 ['volume','Volume','La quantité de travail : séries × répétitions × charge. Utile pour comparer des périodes, pas des séances différentes.'],
 ['rm','1RM estimé','La charge qu\'on pourrait soulever une seule fois. Dans Carnet, c\'est une estimation (formule d\'Epley) calculée à partir d\'une série de 1 à 12 répétitions avec une charge, jamais une mesure.'],
 ['rpe','RPE','L\'effort ressenti sur une série, de 1 (très facile) à 10 (impossible d\'en faire plus). Facultatif.'],
 ['rir','RIR','Les répétitions en réserve : combien tu aurais encore pu en faire à la fin de la série (0 = plus aucune). Facultatif.'],
 ['emom','EMOM','« Every minute on the minute » : au début de chaque minute, tu fais le nombre prévu de répétitions, puis tu te reposes le reste de la minute.'],
 ['amrap','AMRAP','« As many rounds as possible » : le plus de tours possible dans un temps donné.'],
 ['fortime','For Time','Un travail fixé à l\'avance, à terminer le plus vite possible.'],
 ['pyr','Pyramide','Des séries dont les répétitions montent puis redescendent (1, 2, 3… puis 3, 2, 1).'],
 ['surch','Surcharge progressive','Augmenter peu à peu la difficulté (charge, répétitions ou séries) pour continuer à progresser. Carnet propose, tu décides.'],
 ['plateau','Plateau','Une période sans progrès mesurable malgré un entraînement régulier. Carnet le signale seulement avec assez de séances.'],
 ['deload','Décharge','Une période plus légère, prévue pour récupérer.'],
 ['skill','Skill','Une figure de street workout (front lever, planche, L-sit…) apprise par étapes.'],
 ['echauff','Échauffement','Une préparation progressive des articulations et des muscles avant l\'effort.']];
function glHtml(k){return '<h3>Glossaire</h3><p class="findsub">Les termes de l\'appli, en une phrase.</p><dl class="gl8">'+GLOSS.map(g=>'<div class="gl8i'+(g[0]===k?' on':'')+'" id="gl8-'+g[0]+'"><dt>'+esc(g[1])+'</dt><dd>'+esc(g[2])+'</dd></div>').join('')+'</dl>'}
export function glSheet(k){openSheet(glHtml(k),1);if(k)setTimeout(()=>{const e=$('gl8-'+k);if(e)try{e.scrollIntoView({block:'center'})}catch(_){}},120)}
/* petit bouton « ? » à placer à côté d'un terme */
export function glQ(k,lab){return '<button type="button" class="glq" data-gl="'+k+'" aria-label="'+esc('Définition : '+(lab||(GLOSS.find(g=>g[0]===k)||[0,k])[1]))+'">?</button>'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-gl]');if(!b)return;e.preventDefault();e.stopPropagation();glSheet(b.dataset.gl)},true);
