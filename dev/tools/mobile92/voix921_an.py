# 9.2.1 : phrases dictées -> exercices et séries (analyse seule, environ 10 s)
import os,json,sys
from playwright.sync_api import sync_playwright
P=json.load(open('voix921_phrases.json',encoding='utf-8'));SEED=json.load(open('../../seed.json'));n=0
def txt(L):
    o=[]
    for i in L:
        s=('' if i['on'] else '?')+i['x']+('*' if i['neu'] else '')
        if i['fm']=='emom':s+=' emom'+''.join(' '+k+str(i['em'][q]) for k,q in(('n','n'),('r','rpm'),('t','tot')) if i['em'].get(q))
        elif i['fm']=='pyr':s+=' pyr %s-%s %s'%(i['py']['a'],i['py']['b'],i['py']['sh'])
        else:s+=(' max' if i['fm']=='max' else '')+''.join(' '+(str(z['sec'])+'s' if z.get('sec') else str(z.get('r','')))+('@'+str(z['kg']) if z.get('kg') else '')+('r'+str(z['rir']) if z.get('rir') is not None else '') for z in i['sets'])
        o.append(s+(' note:'+i['n'] if i['n'] else ''))
    return ' | '.join(o) or '-'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    for lg in('fr','en'):
        c=b.new_context();c.add_init_script('localStorage.setItem("carnet-seances",'+json.dumps(json.dumps(dict(SEED,lang=lg)))+')');g=c.new_page();g.goto(os.environ.get('CARNET','http://127.0.0.1:8768/'));g.wait_for_timeout(1500)
        for l,t,w in P:
            if l!=lg:continue
            r=txt(g.evaluate('t=>__t9.voxParse(t)',t));n+=r==w
            if r!=w or '-v' in sys.argv:print('OK  ' if r==w else 'FAIL',t,'\n     obtenu :',r,*([] if r==w else ['\n     voulu  :',w]))
        c.close()
    b.close()
print('TOTAL',n,'/',len(P))
