#!/usr/bin/env python3
"""Deuxième cerveau du projet Carnet.

  status [--hook]   état court pour reprendre (--hook : reconstruit d'abord le graphe s'il est en retard)
  find "<termes>"   recherche ciblée : sections de la mémoire, descriptions curées, nœuds du graphe
  build             reconstruit le graphe Graphify (AST, sans IA) + appels entre fichiers
  check             cohérence mémoire / code (code de sortie 1 si erreur)
  changes           fichiers du code modifiés depuis la dernière synchronisation de la mémoire
  sync              marque la mémoire comme à jour avec le code actuel
  stop-hook         pour le hook Stop de Claude Code (JSON sur l'entrée standard)
  test              scénarios de continuité

Aucune donnée n'est envoyée : tout est local (git, fichiers, graphify).
"""
import difflib, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import perso

ROOT = Path(__file__).resolve().parents[3]
BRAIN = ROOT / 'dev' / 'brain'
GOUT = ROOT / 'graphify-out'
SYNC = BRAIN / 'sync.json'
GMETA = GOUT / 'brain-meta.json'
CURATION = ROOT / 'dev' / 'graph' / 'curation.json'
GRAPHIFY_VERSION = '0.9.123'
ORIGIN_COMMIT = '9080e96'          # CLAUDE.md complet d'avant le deuxième cerveau
MEM_FILES = ['CLAUDE.md'] + ['dev/brain/' + f for f in ('README.md', 'STATE.md', 'REQUIREMENTS.md', 'DECISIONS.md', 'FEATURES.md', 'ARCHITECTURE.md', 'BUGS.md')]
SEARCH_FILES = MEM_FILES + ['dev/PLAN.md']
CHARS_PER_TOKEN = 2.15             # mesuré : CLAUDE.md d'origine, 38 715 caractères = 18 026 tokens (Opus 5.5, 2026-11-30)
CLAUDE_MD_BUDGET = 8000             # octets : au-delà, le point d'entrée devient trop lourd


def reformulee(l, lignes):
    """Ligne qui citait une personne (retiré en v9.3, dépôt public) : gardée si une ligne de la mémoire contient, dans l'ordre, tous ses autres mots."""
    a, k = re.findall(r'\w+', l), 2 * len(perso.reperes(l))   # le mot lui-même et son mot de liaison (« de », « à »…)
    return bool(k) and any(len(a) - k <= len(b) and len(set(a) - set(b)) <= k and sum(x.size for x in difflib.SequenceMatcher(None, a, b, False).get_matching_blocks()) >= len(a) - k for b in lignes)


def rel(p):
    return str(Path(p).resolve().relative_to(ROOT))


def code_files():
    """Fichiers dont dépend l'état de la mémoire (le « code »)."""
    out = []
    src = ROOT / 'dev' / 'src'
    for p in sorted(src.rglob('*')):
        if p.is_file() and p.suffix in ('.js', '.mjs', '.css', '.html'):
            out.append(p)
    for f in ('dev/build.py', 'sw.js', 'version.json'):
        if (ROOT / f).exists():
            out.append(ROOT / f)
    return out


def graph_inputs():
    """Fichiers lus par le graphe (périmètre de .graphifyignore)."""
    out = list(code_files())
    out += [ROOT / f for f in MEM_FILES + ['dev/PLAN.md'] if (ROOT / f).exists()]
    out += sorted(p for p in (ROOT / 'dev' / 'tools').glob('*.py'))
    out += sorted(p for p in (BRAIN / 'tools').glob('*') if p.suffix in ('.py', '.sh'))
    return sorted(set(out))


def sha(p):
    return hashlib.sha1(Path(p).read_bytes()).hexdigest()[:12]


def hashes(files):
    return {rel(p): sha(p) for p in files}


def total(h):
    return hashlib.sha1(json.dumps(h, sort_keys=True).encode()).hexdigest()[:12]


def load(p, default):
    try:
        return json.loads(Path(p).read_text(encoding='utf8'))
    except Exception:
        return default


def git(*a):
    try:
        return subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        return ''


def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


def have_graphify():
    return shutil.which('graphify') is not None


def app_version():
    m = re.search(r"APP_V='([^']+)'", (ROOT / 'dev/src/app.js').read_text(encoding='utf8'))
    return m.group(1) if m else '?'


def diff(old, new):
    ch = [k for k in new if old.get(k) != new[k]]
    rm = [k for k in old if k not in new]
    return sorted(ch), sorted(rm)


# ---------------------------------------------------------------- sections Markdown
def sections(path):
    """[(titre, n° de ligne, lignes du corps)] d'un fichier Markdown (titres #, ##, ###)."""
    p = ROOT / path
    if not p.exists():
        return []
    lines = p.read_text(encoding='utf8').split('\n')
    out, cur = [], None
    fence = False
    for i, l in enumerate(lines, 1):
        if l.startswith('```'):
            fence = not fence
        if not fence and re.match(r'^#{1,4} ', l):
            cur = [l.lstrip('#').strip(), i, []]
            out.append(cur)
        elif cur:
            cur[2].append((i, l))
    return out


def section_text(path, title):
    for t, i, body in sections(path):
        if t == title:
            return '\n'.join(l for _, l in body)
    return ''


# ---------------------------------------------------------------- status
def status(hook=False):
    out = []
    gi = hashes(graph_inputs())
    meta = load(GMETA, {})
    stale = meta.get('inputs') != total(gi)
    rebuilt = ''
    if hook and stale and have_graphify():
        try:
            build(quiet=True)
            meta = load(GMETA, {})
            stale = meta.get('inputs') != total(hashes(graph_inputs()))
            rebuilt = ' (reconstruit au démarrage)'
        except Exception as e:  # le hook ne doit jamais bloquer la conversation
            rebuilt = ' (reconstruction impossible : %s)' % str(e)[:80]
    branch = git('rev-parse', '--abbrev-ref', 'HEAD') or '?'
    head = git('log', '-1', '--format=%h %s')[:90]
    dirty = [l for l in git('status', '--porcelain').split('\n') if l.strip()]
    out.append('# Deuxième cerveau : Carnet (PWA du propriétaire)')
    out.append('Version du code : %s · branche %s · dernier commit : %s' % (app_version(), branch, head or '?'))
    if dirty:
        out.append('Non commité : %d fichier(s) (%s)' % (len(dirty), ', '.join(l[3:] for l in dirty[:6]) + (' …' if len(dirty) > 6 else '')))
    st = 'dev/brain/STATE.md'
    rq = section_text(st, 'Reprise rapide').strip().split('\n')
    out.append('## Reprise rapide (STATE.md)')
    out += [l for l in rq if l.strip()][:8]
    last = [l for l in section_text(st, 'Dernières tâches (plus récentes d\'abord)').split('\n') if re.match(r'^\d+\. ', l)]
    if last:
        out.append('## Dernières tâches')
        out += [re.sub(r'\*\*', '', l)[:170] for l in last[:3]]
    wait = [l for l in section_text(st, 'En attente du propriétaire').split('\n') if l.startswith('- ')]
    if wait:
        out.append('## En attente du propriétaire')
        out += [l[:170] for l in wait[:3]]
    bugs = [t for t, _, _ in sections('dev/brain/BUGS.md') if t.startswith('B-') and '[ouvert]' in t]
    out.append('## Bugs ouverts (BUGS.md) : %d' % len(bugs))
    out += ['- ' + b[:150] for b in bugs[:5]]
    fixed = [t for t, _, _ in sections('dev/brain/BUGS.md') if t.startswith('B-') and '[corrigé' in t]
    if fixed:
        out.append('Derniers corrigés : ' + ' ; '.join(f.split(' [')[0][:80] for f in fixed[:2]))
    try:  # contrôle qualité : passé sur cet index.html exact, ou à refaire (dev/tools/qualite.py)
        sys.path.insert(0, str(ROOT / 'dev' / 'tools'))
        import qualite
        out.append('## Contrôle qualité (`python3 dev/tools/qualite.py`)')
        out.append(qualite.bilan(muet=True)[1])
    except Exception as e:  # le hook ne doit jamais bloquer la conversation
        out.append('Contrôle qualité illisible : %s' % str(e)[:80])
    sy = load(SYNC, {})
    ch, rm = diff(sy.get('files', {}), hashes(code_files()))
    out.append('## Fraîcheur')
    if not sy:
        out.append('- Mémoire : jamais synchronisée (lancer `brain.py sync` après vérification)')
    elif ch or rm:
        out.append('- Mémoire : le code a changé depuis la dernière mise à jour (%s) : %s → vérifier et `/cerveau-maj`' % (sy.get('date', '?'), ', '.join((ch + rm)[:6]) + (' …' if len(ch + rm) > 6 else '')))
    else:
        out.append('- Mémoire : à jour avec le code (synchronisée le %s)' % sy.get('date', '?'))
    if not meta:
        out.append('- Graphe : absent (`brain.py build`)')
    else:
        out.append('- Graphe : %s, %s nœuds, %s liens%s' % ('EN RETARD sur les fichiers' if stale else 'à jour', meta.get('nodes'), meta.get('edges'), rebuilt))
    if not have_graphify():
        out.append('- Graphify absent : `pip install graphifyy==%s` (le graphe commité reste lisible avec brain.py find)' % GRAPHIFY_VERSION)
    out.append('Chercher : `python3 dev/brain/tools/brain.py find "<termes>"` · lire une section : `graphify section "<titre>"`')
    print('\n'.join(out))


# ---------------------------------------------------------------- find
def find(q, budget=500):
    terms = [t for t in re.split(r'\s+', norm(q)) if len(t) > 1]
    if not terms:
        print('Rien à chercher.')
        return
    hits = []
    for f in SEARCH_FILES:
        for title, line, body in sections(f):
            nt = norm(title)
            txt = norm(' '.join(l for _, l in body))
            found = [t for t in terms if t in nt or t in txt]
            if not found:
                continue
            inh = sum(1 for t in terms if t in nt)
            dens = sum(min(txt.count(t), 3) for t in terms) / (1 + len(txt) / 1500)
            score = len(found) * 10 + inh * 15 + dens
            if f == 'dev/PLAN.md' or title.startswith('Historique'):
                score -= 12  # historique : après la mémoire vivante
            first = next((l for _, l in body if any(t in norm(l) for t in terms) and l.strip()), '')
            hits.append((score, f, line, title, first.strip()))
    hits.sort(key=lambda h: -h[0])
    shown, plan = [], 0
    for h in hits:
        if h[1] == 'dev/PLAN.md':
            if plan >= 2:
                continue
            plan += 1
        shown.append(h)
        if len(shown) >= 8:
            break
    print('## Mémoire (%d sections trouvées ; lire une section : graphify section "<titre>")' % len(hits))
    for s, f, line, title, first in shown:
        print('- %s:%d  %s' % (f, line, title[:110]))
        if first and norm(first) != norm(title):
            print('    ' + first[:170])
    cur = load(CURATION, {})
    top_code = []
    if cur:
        ch = []
        for k, v in cur.items():
            blob = norm(k + ' ' + v.get('what', '') + ' ' + v.get('gotcha', ''))
            n = sum(1 for t in terms if t in blob)
            if n:
                ch.append((n, sum(1 for t in terms if t in norm(k)), k, v))
        ch.sort(key=lambda x: (-x[0], -x[1]))
        if ch:
            print('## Code décrit (dev/graph/curation.json, %d)' % len(ch))
            for n, _, k, v in ch[:4]:
                print('- %s : %s%s' % (k, v.get('what', '')[:180], ' [%s]' % v['issue'] if v.get('issue') else ''))
            top_code = [k.split('::')[1] for _, _, k, _ in ch[:4] if '::' in k]
    if not (have_graphify() and (GOUT / 'graph.json').exists()):
        return
    g = load(GOUT / 'graph.json', {})
    labels = {n.get('label') for n in g.get('nodes', [])}
    words = re.split(r'\s+', q)
    cands = [w if w.endswith('()') else w + '()' for w in words if re.match(r'^[A-Za-z_$][\w$]*(\(\))?$', w)]
    for s, f, line, title, first in shown[:3]:
        cands += [x if x.endswith('()') else x + '()' for x in re.findall(r'`([A-Za-z_$][\w$]*)(?:\(\))?`', title + ' ' + first)]
    cands += [c + '()' for c in top_code]
    node = next((c for c in cands if c in labels), None)
    if node:
        r = subprocess.run(['graphify', 'explain', node, '--graph', str(GOUT / 'graph.json')], cwd=ROOT, capture_output=True, text=True, timeout=60)
        txt = [l for l in r.stdout.strip().split('\n') if l.strip()]
        print('## Graphe : graphify explain "%s" (appelants, appelés, textes qui le citent)' % node)
        print('\n'.join(txt[:28]) + ('\n…' if len(txt) > 28 else ''))
    else:
        r = subprocess.run(['graphify', 'query', q, '--budget', str(budget), '--graph', str(GOUT / 'graph.json')], cwd=ROOT, capture_output=True, text=True, timeout=60)
        txt = [l for l in r.stdout.strip().split('\n') if l.strip() and not l.startswith(('[!]', '...'))]
        print('## Graphe : graphify query (budget %d)' % budget)
        print('\n'.join(txt[:20]))


# ---------------------------------------------------------------- build
def strip_js(t):
    """Retire commentaires, chaînes et expressions régulières (garde la structure des accolades)."""
    out, i, n = [], 0, len(t)
    while i < n:
        c = t[i]
        if t.startswith('/*', i):
            j = t.find('*/', i + 2); j = n if j < 0 else j + 2
            out.append(' ' + '\n' * t.count('\n', i, j)); i = j; continue  # garde les sauts de ligne (numéros de ligne justes)
        if t.startswith('//', i):
            j = t.find('\n', i); i = n if j < 0 else j; continue
        if c == '/':
            k = len(out) - 1
            while k >= 0 and out[k] in ' \n\t':
                k -= 1
            if k < 0 or out[k] in '(,=:[!&|?{};+-*%<>~^':
                i += 1; cls = False
                while i < n and (t[i] != '/' or cls):
                    if t[i] == '\\': i += 1
                    elif t[i] == '[': cls = True
                    elif t[i] == ']': cls = False
                    elif t[i] == '\n': break
                    i += 1
                i += 1
                while i < n and t[i].isalpha():
                    i += 1
                out.append('/r/'); continue
        if c in '\'"`':
            q = c; s0 = i; i += 1
            while i < n and t[i] != q:
                if t[i] == '\\': i += 1
                i += 1
            out.append('""' + '\n' * t.count('\n', s0, min(i + 1, n))); i += 1; continue
        out.append(c); i += 1
    return ''.join(out)


DECL = re.compile(r'(?:^|\n)[ \t]*(?:export\s+)?(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\(')


def bodies(text):
    """{nom: (début, fin)} des fonctions déclarées au premier niveau du fichier."""
    res = {}
    for m in DECL.finditer(text):
        nm = m.group(1); i = m.end() - 1; depth = 0
        while i < len(text):
            c = text[i]
            if c in '{([': depth += 1
            elif c in '})]':
                depth -= 1
                if depth == 0 and c == '}':
                    i += 1; break
            i += 1
        g0 = m.group(0)
        res.setdefault(nm, (m.start() + len(g0) - len(g0.lstrip('\n \t')), i))
    return res


def local_decl(chunk, name):
    """Vrai si le nom est déclaré localement dans ce morceau (variable, fonction interne ou paramètre) : il masque alors le nom global."""
    n = re.escape(name)
    return bool(re.search(r'\b(?:const|let|var)\s+(?:[^;]*?[\s,])?' + n + r'\s*=(?!=)'
                          r'|\bfunction\s+' + n + r'\s*\('
                          r'|\bfunction\s*[\w$]*\s*\([^)]*\b' + n + r'\b[^)]*\)'
                          r'|\(\s*(?:[\w$]+\s*,\s*)*' + n + r'\s*(?:,\s*[\w$]+\s*)*\)\s*=>'
                          r'|(?<![\w$.])' + n + r'\s*=>', chunk))


def cross_file_calls(g):
    """Appels entre fichiers JavaScript : build.py garantit qu'un nom de premier niveau est unique, donc
    `nom(` dans un fichier vers une fonction déclarée dans un autre fichier est sans ambiguïté."""
    nodes = g['nodes']
    by_file = {}
    for n in nodes:
        sf = n.get('source_file') or ''
        if sf.startswith('dev/src/') and sf.endswith(('.js', '.mjs')) and n.get('label', '').endswith('()'):
            by_file.setdefault(sf, {})[n['label'][:-2]] = n['id']
    file_node = {n.get('source_file'): n['id'] for n in nodes if n.get('label') == Path(n.get('source_file') or 'x').name}
    owner = {}
    for sf, d in by_file.items():
        exported = None
        if sf.endswith('.mjs'):  # module isolé : seuls ses noms exportés sont visibles ailleurs
            exported = set(re.findall(r'export\s+(?:async\s+)?(?:function|const|let)\s+([A-Za-z_$][\w$]*)', (ROOT / sf).read_text(encoding='utf8')))
        for name, nid in d.items():
            if exported is None or name in exported:
                owner.setdefault(name, []).append((sf, nid))
    owner = {k: v[0] for k, v in owner.items() if len(v) == 1}
    have = {(e['source'], e['target']) for e in g['links']}
    added = []
    call = re.compile(r'(?<![\w$.])([A-Za-z_$][\w$]*)\s*\(')
    for sf in by_file:
        text = strip_js((ROOT / sf).read_text(encoding='utf8'))
        B = bodies(text)
        covered = sorted(B.values())
        spans = [(by_file[sf].get(nm), a, b) for nm, (a, b) in B.items() if by_file[sf].get(nm)]
        rest, p = [], 0
        for a, b in covered:
            rest.append(text[p:a]); p = max(p, b)
        rest.append(text[p:])
        if sf in file_node:
            spans.append((file_node[sf], None, '\n'.join(rest)))
        for src_id, a, b in spans:
            chunk = text[a:b] if a is not None else b
            line = text[:a].count('\n') + 1 if a is not None else 1
            for name in set(call.findall(chunk)):
                if name not in owner or owner[name][0] == sf or local_decl(chunk, name):
                    continue
                tgt = owner[name][1]
                if (src_id, tgt) in have or src_id == tgt:
                    continue
                have.add((src_id, tgt))
                e = {'source': src_id, 'target': tgt, 'relation': 'calls', 'confidence': 'INFERRED', 'confidence_score': 0.9,
                     'resolver': 'global-name', 'source_file': sf, 'source_location': 'L%d' % line, 'weight': 1.0}
                if a is None:
                    e['context'] = 'handler'
                added.append(e)
    g['links'] += added
    return len(added)


def attach_curation(g):
    cur = load(CURATION, {})
    idx = {}
    for k, v in cur.items():
        f, _, s = k.partition('::')
        idx[('dev/src/' + f, s)] = v
    n = 0
    for node in g['nodes']:
        v = idx.get((node.get('source_file'), node.get('label', '').rstrip('()').rstrip('(')))
        if v:
            node['description'] = v.get('what', '')
            if v.get('issue'):
                node['issue'] = v['issue']
            n += 1
    return n


def build(quiet=False):
    if not have_graphify():
        raise SystemExit('graphify absent : pip install graphifyy==%s' % GRAPHIFY_VERSION)
    if not (ROOT / '.graphifyignore').exists():
        raise SystemExit('.graphifyignore manquant à la racine')
    t0 = time.time()
    env = dict(os.environ, GRAPHIFY_FORCE='1')
    r = subprocess.run(['graphify', 'update', '.', '--force'], cwd=ROOT, capture_output=True, text=True, timeout=300, env=env)
    if r.returncode != 0 or not (GOUT / 'graph.json').exists():
        raise SystemExit('graphify update a échoué :\n' + (r.stdout + r.stderr)[-1500:])
    gp = GOUT / 'graph.json'
    g = json.loads(gp.read_text(encoding='utf8'))
    added = cross_file_calls(g)
    desc = attach_curation(g)
    gp.write_text(json.dumps(g, ensure_ascii=False), encoding='utf8')
    r = subprocess.run(['graphify', 'cluster-only', '.', '--no-label'], cwd=ROOT, capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        raise SystemExit('graphify cluster-only a échoué :\n' + (r.stdout + r.stderr)[-1500:])
    g = json.loads(gp.read_text(encoding='utf8'))
    meta = {'inputs': total(hashes(graph_inputs())), 'built': time.strftime('%Y-%m-%d %H:%M'), 'commit': git('rev-parse', '--short', 'HEAD'),
            'nodes': len(g['nodes']), 'edges': len(g['links']), 'cross_file_calls': added, 'curated_nodes': desc,
            'graphify': GRAPHIFY_VERSION, 'seconds': round(time.time() - t0, 1)}
    GMETA.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding='utf8')
    if not quiet:
        print('Graphe : %(nodes)s nœuds, %(edges)s liens (dont %(cross_file_calls)s appels entre fichiers ajoutés), %(curated_nodes)s nœuds décrits, %(seconds)s s' % meta)


# ---------------------------------------------------------------- check
GRAPH_WORDS = {'references', 'calls', 'contains', 'INFERRED', 'EXTRACTED', 'global-name',
               'ardedi-pixel/cerveau', 'cerveau.py', 'AGENTS.md'}  # dépôt séparé du cerveau central : références externes
FILE_EXT = ('.js', '.mjs', '.css', '.py', '.html', '.json', '.md', '.sh', '.png', '.jpg', '.txt', '.woff2', '.svg')


def check():
    errs, warns, oks = [], [], []
    src_text = '\n'.join(p.read_text(encoding='utf8', errors='ignore') for p in code_files())
    tools_text = '\n'.join(p.read_text(encoding='utf8', errors='ignore') for p in (ROOT / 'dev').rglob('*.py') if 'out' not in p.parts)
    all_names = {p.name for p in ROOT.rglob('*') if '.git' not in p.parts}
    # 1. noms de code cités dans la mémoire
    missing = []
    branches = set(git('branch', '-a', '--format=%(refname:short)').split()) | {'claude/determined-hawking-qaqngc'}
    branches |= {b.split('/', 1)[1] for b in list(branches) if b.startswith('origin/')}
    for f in MEM_FILES:
        for i, l in enumerate((ROOT / f).read_text(encoding='utf8').split('\n'), 1):
            if re.search(r'\[(retiré|obsolète)|ancien|exemple|absents? du catalogue', l, re.I):
                continue
            for span in re.findall(r'`([^`\n]+)`', l):
                s = span.strip()
                if ' ' in s or len(s) < 3 or s[0] in '/~.' or 'NN_' in s or s in branches or s.startswith(('dev/brain/sync.json', 'graphify-out/')) or '..' in s or s.endswith('/') or s in GRAPH_WORDS:
                    continue  # commande /x, chemin personnel, extension seule, gabarit, branche, fichier produit par l'outil
                if s.endswith(FILE_EXT) or '/' in s:
                    base = s.rstrip('/').split('/')[-1].split('*')[0]
                    if '*' in s or '<' in s or base in all_names or (ROOT / s).exists():
                        continue
                    missing.append('%s:%d `%s`' % (f, i, s))
                elif re.match(r'^(S\.)?[A-Za-z_$][\w$.]*(\(\))?$', s):
                    name = s[2:] if s.startswith('S.') else s
                    name = name.rstrip('()').split('.')[0]
                    tail = '' if re.match(r'^[a-z]+\d$', name) else r'(?![\w$])'  # préfixe de classes CSS (sp7, pl7…)
                    if re.search(r'(?<![\w$])' + re.escape(name) + tail, src_text + tools_text):
                        continue
                    missing.append('%s:%d `%s`' % (f, i, s))
    (errs if missing else oks).append('Noms de code cités dans la mémoire : ' + ('%d introuvables : %s' % (len(missing), '; '.join(missing[:12])) if missing else 'tous présents dans le code'))
    # 2. versions
    v = app_version()
    vals = {'APP_V': v,
            'version.json': load(ROOT / 'version.json', {}).get('v', '?'),
            'sw.js': (re.search(r'carnet-v(\d+-\d+-\d+)', (ROOT / 'sw.js').read_text(encoding='utf8')) or [None, '?'])[1].replace('-', '.')}
    if len(set(vals.values())) > 1:
        errs.append('Versions différentes : %s' % vals)
    else:
        oks.append('Versions cohérentes : %s partout' % v)
    stv = re.search(r'Version publiée : \*\*([\d.]+)\*\*', (BRAIN / 'STATE.md').read_text(encoding='utf8'))
    if not stv or stv.group(1) != v:
        warns.append('STATE.md annonce la version %s, le code est en %s (normal pendant une version en cours ; sinon mettre STATE.md à jour)' % (stv.group(1) if stv else '?', v))
    # 3. contenu d'origine du CLAUDE.md conservé
    old = subprocess.run(['git', 'show', ORIGIN_COMMIT + ':CLAUDE.md'], cwd=ROOT, capture_output=True, text=True).stdout
    if old:
        mem = '\n'.join((ROOT / f).read_text(encoding='utf8') for f in MEM_FILES)
        lignes = [re.findall(r'\w+', x) for x in mem.split('\n')]
        lost = [l for l in old.split('\n') if l.strip() and l.strip() not in mem and not reformulee(l, lignes)]
        (errs if lost else oks).append("CLAUDE.md d'origine (%s) : " % ORIGIN_COMMIT + ('%d lignes perdues, ex. %r' % (len(lost), lost[0][:90]) if lost else 'chaque ligne conservée dans la mémoire'))
    else:
        warns.append("CLAUDE.md d'origine introuvable dans git (clone partiel) : contrôle de conservation sauté")
    # 4. secrets et données personnelles
    pat = re.compile(r'(sk-ant-[\w-]{10,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,})')
    leaks = []
    for f in MEM_FILES + ['graphify-out/graph.json', 'graphify-out/GRAPH_REPORT.md', 'dev/graph/curation.json', 'dev/graph/data.json']:
        p = ROOT / f
        if p.exists():
            for m in pat.finditer(p.read_text(encoding='utf8', errors='ignore')):
                leaks.append('%s : %s…' % (f, m.group(0)[:6]))
    (errs if leaks else oks).append('Secrets et adresses e-mail : ' + ('trouvés : %s' % leaks[:5] if leaks else 'aucun dans la mémoire ni le graphe'))
    found = perso.cherche()
    (errs if found else oks).append('Détails personnels (dépôt public) : ' + ('%d, ex. %s' % (len(found), ', '.join(found[:5])) if found else 'aucun'))
    # 5. fraîcheur du graphe et synchronisation
    meta = load(GMETA, {})
    if not meta:
        warns.append('Graphe absent : `brain.py build`')
    elif meta.get('inputs') != total(hashes(graph_inputs())):
        warns.append('Graphe en retard sur les fichiers (`brain.py build`)')
    else:
        oks.append('Graphe à jour (%s nœuds, %s liens)' % (meta['nodes'], meta['edges']))
    sy = load(SYNC, {})
    ch, rm = diff(sy.get('files', {}), hashes(code_files()))
    if not sy:
        warns.append('Mémoire jamais synchronisée (`brain.py sync`)')
    elif ch or rm:
        warns.append('Code modifié depuis la dernière mise à jour de la mémoire : %s' % ', '.join((ch + rm)[:8]))
    else:
        oks.append('Mémoire synchronisée avec le code (%s)' % sy.get('date'))
    # 6. taille du point d'entrée
    size = (ROOT / 'CLAUDE.md').stat().st_size
    (warns if size > CLAUDE_MD_BUDGET else oks).append('CLAUDE.md : %d octets (budget %d)' % (size, CLAUDE_MD_BUDGET))
    # 7. identifiants uniques et étiquettes
    ids, dup, untag = {}, [], []
    for f in MEM_FILES:
        for t, line, _ in sections(f):
            m = re.match(r'^((?:[DBFR])-[\w.-]+)', t)
            if not m:
                continue
            k = m.group(1)
            if k in ids:
                dup.append('%s (%s et %s:%d)' % (k, ids[k], f, line))
            ids[k] = '%s:%d' % (f, line)
            need = {'D': r'\[décision\]', 'B': r'\[(ouvert|corrigé)', 'F': r'\[(fait|envisagé|demande|retiré)', 'R': r'\[(décision|demande|fait)'}[k[0]]
            if not re.search(need, t):
                untag.append('%s:%d %s' % (f, line, t[:50]))
    (errs if dup else oks).append('Identifiants des entrées : ' + ('doublons %s' % dup[:5] if dup else '%d, tous uniques' % len(ids)))
    (errs if untag else oks).append('Étiquettes de statut : ' + ('manquantes : %s' % untag[:5] if untag else 'présentes sur chaque entrée'))
    # 8. une demande ou une piste n'est jamais présentée comme faite
    bad = []
    for f in MEM_FILES:
        for i, l in enumerate((ROOT / f).read_text(encoding='utf8').split('\n'), 1):
            if len(set(re.findall(r'\[(code|test|décision|demande|fait|envisagé|refusé|retiré|hypothèse|obsolète)', l))) >= 4:
                continue  # ligne de légende des étiquettes
            if re.search(r'\[(envisagé|hypothèse)', l) and re.search(r'\[fait v', l):
                bad.append('%s:%d' % (f, i))
    (errs if bad else oks).append('Envisagé / fait : ' + ('mélangés : %s' % bad[:5] if bad else 'jamais mélangés sur une même ligne'))
    # 8b. un « code mort » signalé ne doit avoir aucun appelant dans le graphe (leçon de B-003, 2026-11-30)
    g = load(GOUT / 'graph.json', {})
    if g:
        lab = {n['id']: n.get('label', '') for n in g['nodes']}
        callers = {}
        for e in g['links']:
            if e.get('relation') in ('calls', 'indirect_call') and not str(lab.get(e['source'], '')).endswith('.md'):
                callers.setdefault(lab.get(e['target']), set()).add(lab.get(e['source']))
        false_dead = []
        for t, line, _ in sections('dev/brain/BUGS.md'):
            if 'code mort' in t and '[ouvert]' in t:
                for name in re.findall(r'`([A-Za-z_$][\w$]*)`', t):
                    c = callers.get(name + '()', set()) - {None}
                    if c:
                        false_dead.append('%s (appelée par %s)' % (name, ', '.join(sorted(c)[:3])))
        (errs if false_dead else oks).append('Code mort signalé : ' + ('faux, la fonction a des appelants : %s' % false_dead if false_dead else 'confirmé par le graphe (aucun appelant)'))
    # 9. descriptions curées (dev/graph) encore valables
    cur = load(CURATION, {})
    if cur:
        orphan, moved = [], set()
        for k, v in cur.items():
            f, _, s = k.partition('::')
            p = ROOT / 'dev' / 'src' / f
            if not p.exists():
                orphan.append(k); continue
            if s and not re.search(r'(function\s+|const\s+|let\s+|[,{]\s*)' + re.escape(s) + r'\b', p.read_text(encoding='utf8')):
                orphan.append(k)
            if v.get('sha') and v['sha'] != sha(p):
                moved.add(f)
        if orphan:
            errs.append('Graphe curé : %d descriptions sans fonction : %s' % (len(orphan), orphan[:5]))
        elif moved:
            warns.append('Graphe curé : fichiers modifiés depuis la curation, descriptions à relire : %s' % sorted(moved))
        else:
            oks.append('Graphe curé : %d descriptions valables (fichiers inchangés depuis la curation)' % len(cur))
    # 10. intégration Claude Code
    st = load(ROOT / '.claude' / 'settings.json', None)
    if not st:
        errs.append('.claude/settings.json absent ou invalide')
    else:
        cmds = json.dumps(st.get('hooks', {}))
        miss = [x for x in ('session_start.sh', 'stop-hook', 'hook-guard search', 'hook-guard read') if x not in cmds]
        (errs if miss else oks).append('Hooks Claude Code : ' + ('manquants %s' % miss if miss else 'démarrage, fin de tour, Graphify'))
    for c in ('cerveau', 'cerveau-maj', 'reprise'):
        if not (ROOT / '.claude' / 'commands' / (c + '.md')).exists():
            errs.append('Commande /%s absente' % c)
    if not have_graphify():
        warns.append('graphify non installé ici (pip install graphifyy==%s)' % GRAPHIFY_VERSION)
    for o in oks:
        print('OK       ' + o)
    for w in warns:
        print('ATTENTION ' + w)
    for e in errs:
        print('ERREUR   ' + e)
    print('Bilan : %d OK, %d attention, %d erreur(s)' % (len(oks), len(warns), len(errs)))
    return 1 if errs else 0


# ---------------------------------------------------------------- changes / sync / stop-hook
def changes():
    """Ce qui a changé dans le code depuis la dernière mise à jour de la mémoire, au niveau des fonctions,
    et les entrées de la mémoire à relire : de quoi faire /cerveau-maj sans relire les fichiers."""
    sy = load(SYNC, {})
    ch, rm = diff(sy.get('files', {}), hashes(code_files()))
    print('Dernière synchronisation de la mémoire : %s (commit %s)' % (sy.get('date', 'jamais'), sy.get('commit', '?')))
    if not (ch or rm):
        print('Aucun fichier du code modifié depuis : rien à mettre à jour.')
        return
    old_f, new_f = sy.get('functions'), func_hashes()
    if old_f is None:  # ancienne synchronisation sans empreintes de fonctions : on compare au commit synchronisé
        old_f = {}
        for f in ch + rm:
            if f.endswith(('.js', '.mjs')) and sy.get('commit'):
                src = git('show', '%s:%s' % (sy['commit'], f))
                if src:
                    tx = strip_js(src)
                    old_f[f] = {nm: hashlib.sha1(tx[a:b].encode()).hexdigest()[:10] for nm, (a, b) in bodies(tx).items()}
    touched = []
    for f in ch + rm:
        o, n = old_f.get(f, {}), new_f.get(f, {})
        if f.endswith(('.js', '.mjs')) and (o or n):
            mod = sorted(k for k in n if k in o and n[k] != o[k])
            add = sorted(k for k in n if k not in o)
            dele = sorted(k for k in o if k not in n)
            cap = lambda L: ', '.join(L[:12]) + (' (+%d)' % (len(L) - 12) if len(L) > 12 else '')
            parts = (['modifiées : ' + cap(mod)] if mod else []) + (['ajoutées : ' + cap(add)] if add else []) + (['supprimées : ' + cap(dele)] if dele else [])
            print('- %s : %s' % (f, ' ; '.join(parts) if parts else 'hors fonctions (gestionnaires, constantes ou textes)'))
            touched += mod + add + dele
        else:
            print('- %s : %s' % (f, 'supprimé' if f in rm else 'modifié'))
    st = git('diff', '--stat', '--', 'dev/src', 'dev/build.py', 'sw.js', 'version.json', 'dev/t16.py')
    if st:
        print('git diff --stat :\n' + '\n'.join('  ' + l for l in st.split('\n')[-8:]))
    if touched:
        m = mem_mentions(touched)
        print('Mémoire qui cite ces fonctions (à relire / mettre à jour) :')
        for n in touched[:20]:
            for h in m.get(n, [])[:4]:
                print('  %s → %s' % (n, h))
        none = [n for n in touched if n not in m]
        if none:
            print('  sans entrée dans la mémoire : %s (en ajouter une seulement si c\'est important)' % ', '.join(none[:12]))
        cur = load(CURATION, {})
        cc = [k for k in cur if k.split('::')[-1] in touched]
        if cc:
            print('Descriptions curées à relire (dev/graph/curation.json) : ' + ', '.join(cc))
    if sy.get('commit'):
        log = git('log', '--oneline', sy['commit'] + '..HEAD')
        if log:
            print('Commits depuis :\n' + log)


def func_hashes():
    """{fichier: {fonction: empreinte du corps}} pour le JavaScript de dev/src."""
    out = {}
    for p in code_files():
        if p.suffix in ('.js', '.mjs'):
            text = strip_js(p.read_text(encoding='utf8'))
            out[rel(p)] = {nm: hashlib.sha1(text[a:b].encode()).hexdigest()[:10] for nm, (a, b) in bodies(text).items()}
    return out


def mem_mentions(names):
    """Entrées de la mémoire (titre) qui citent ces noms entre accents graves."""
    hits = {}
    for f in MEM_FILES:
        for title, line, body in sections(f):
            txt = title + '\n' + '\n'.join(l for _, l in body)
            for n in names:
                if re.search(r'`' + re.escape(n) + r'(\(\))?`', txt):
                    hits.setdefault(n, []).append('%s:%d %s' % (f, line, title[:70]))
    return hits


def sync():
    h = hashes(code_files())
    data = {'date': time.strftime('%Y-%m-%d %H:%M'), 'commit': git('rev-parse', '--short', 'HEAD'), 'code': total(h), 'files': h,
            'memory': total(hashes([ROOT / f for f in MEM_FILES])), 'functions': func_hashes()}
    SYNC.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf8')
    print('Mémoire marquée à jour avec le code (%d fichiers, %s).' % (len(h), data['date']))


def stop_hook():
    try:
        inp = json.loads(sys.stdin.read() or '{}')
    except Exception:
        inp = {}
    if inp.get('stop_hook_active'):
        return 0
    sy = load(SYNC, {})
    now = hashes(code_files())
    ch, rm = diff(sy.get('files', {}), now)
    if not (ch or rm):
        return 0
    key = total(now)
    mark = Path(tempfile.gettempdir()) / ('carnet-brain-stop-%s.txt' % re.sub(r'\W', '', str(inp.get('session_id', 'x')))[:40])
    if mark.exists() and mark.read_text() == key:
        return 0
    mark.write_text(key)
    files = ', '.join((ch + rm)[:6]) + (' …' if len(ch + rm) > 6 else '')
    print(json.dumps({'decision': 'block', 'reason':
        'Deuxième cerveau : le code a changé depuis la dernière mise à jour de la mémoire (%s). '
        'Si la tâche est terminée ou à une étape importante, fais /cerveau-maj (STATE.md, BUGS/DECISIONS/FEATURES si concernés, '
        'puis brain.py build, check, sync). Sinon, continue simplement : ce rappel ne reviendra pas pour ces changements.' % files}, ensure_ascii=False))
    return 0


# ---------------------------------------------------------------- test
def run_self(args, cwd=None, inp=None):
    r = subprocess.run([sys.executable, str(Path(cwd or ROOT) / 'dev/brain/tools/brain.py')] + args, cwd=cwd or ROOT,
                       capture_output=True, text=True, timeout=300, input=inp)
    return r.stdout + r.stderr


def test():
    res = []

    def ok(name, cond, out='', detail=''):
        res.append((name, bool(cond)))
        print('%s %s%s%s' % ('OK    ' if cond else 'ÉCHEC ', name, (' · %d car. ≈ %d tokens' % (len(out), len(out) / CHARS_PER_TOKEN)) if out else '', (' · ' + detail) if detail else ''))

    o = run_self(['find', 'reporter séance prévue'])
    ok('1. Architecture sans tout relire (reporter une séance)', 'plMoveTo' in o and '67_plan.js' in o, o)
    o = run_self(['find', 'caveman émojis'])
    ok('2. Préférences (caveman, pas d\'émojis)', 'REQUIREMENTS.md' in o and 'caveman' in o.lower(), o)
    o = run_self(['find', 'nutrition coach objectif'])
    ok('3. Décision passée (nutrition : pas un coach)', 'D-v7.2' in o or 'Nutrition « carnet »' in o, o)
    o = run_self(['find', 'rapport coach PDF'])
    ok('4. Fonctionnalité existante (rapport coach, faite en v8.8.0)', 'F-coach' in o and 'fait v8.8.0' in o, o)
    o = run_self(['find', 'voix allemandes'])
    ok('5. Bug corrigé retrouvé (voix allemandes)', 'B-v7.2-1' in o, o)
    feats = [t for t, _, _ in sections('dev/brain/FEATURES.md') if t.startswith('F-')]
    env = section_text('dev/brain/STATE.md', 'Envisagé, jamais fait (non décidé)')
    ok('6. Terminé et prévu distingués', feats and all(re.search(r'\[(fait|retiré)', t) for t in feats) and '[fait v' not in env and '[envisagé]' in env,
       detail='%d fonctionnalités étiquetées, section « Envisagé » sans [fait]' % len(feats))
    o = run_self(['status'])
    ok('7. Dernières tâches au démarrage', '## Dernières tâches' in o and 'Bugs ouverts' in o, o)
    o = run_self(['find', 'PBKDF2'])
    ok('9. Recherche ciblée d\'un détail (PBKDF2)', '89_crypt' in o or 'PBKDF2' in o, o)
    cm = (ROOT / 'CLAUDE.md').read_text(encoding='utf8')
    ok('10. Contraintes chargées à chaque conversation', all(k in cm for k in ('accord explicite', 'généré', 'EXTRA', "n'est pas un coach", 'trS()', 'testé')),
       detail='CLAUDE.md %d octets' % len(cm.encode()))
    # 8. mise à jour après modification, dans une copie jetable du dépôt
    tmp = Path(tempfile.mkdtemp(prefix='carnet-brain-test-'))
    try:
        dst = tmp / 'repo'
        shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns('.git', 'out', 'node_modules', '*.png', '*.jpg', 'fonts', 'art'))
        subprocess.run(['git', 'init', '-q'], cwd=dst)
        subprocess.run(['git', 'add', '-A'], cwd=dst)
        subprocess.run(['git', '-c', 'user.email=t@t', '-c', 'user.name=t', 'commit', '-qm', 'copie'], cwd=dst)
        run_self(['sync'], cwd=dst)
        f = dst / 'dev/src/js/67_plan.js'
        f.write_text(f.read_text(encoding='utf8') + '\nfunction plTestBrain(){return plAct()}\n', encoding='utf8')
        s1 = run_self(['status'], cwd=dst)
        sid = 't8-%d' % int(time.time() * 1000)  # identifiant unique : un rappel déjà donné lors d'une exécution précédente ne doit pas compter
        h1 = run_self(['stop-hook'], cwd=dst, inp='{"session_id":"%s"}' % sid)
        h2 = run_self(['stop-hook'], cwd=dst, inp='{"session_id":"%s"}' % sid)
        b = run_self(['build'], cwd=dst) if have_graphify() else ''
        e = run_self(['find', 'plTestBrain'], cwd=dst) if have_graphify() else ''
        run_self(['sync'], cwd=dst)
        s2 = run_self(['status'], cwd=dst)
        h3 = run_self(['stop-hook'], cwd=dst, inp='{"session_id":"%s-b"}' % sid)
        cond = ('le code a changé' in s1 and '"decision": "block"' in h1 and h2.strip() == '' and 'à jour avec le code' in s2 and h3.strip() == ''
                and (not have_graphify() or ('plAct()' in e and 'Graphe :' in b)))
        ok('8. Mise à jour après une modification (détection, rappel unique, graphe, synchronisation)', cond,
           detail='rappel=%s, 2e rappel=%s, graphe=%s' % ('oui' if 'block' in h1 else 'non', 'non' if not h2.strip() else 'oui', 'relie plTestBrain → plAct' if 'plAct()' in e else '?'))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    n = sum(1 for _, c in res if c)
    print('Scénarios : %d/%d réussis' % (n, len(res)))
    return 0 if n == len(res) else 1


def main():
    a = sys.argv[1:]
    cmd = a[0] if a else 'status'
    if cmd == 'status':
        return status(hook='--hook' in a)
    if cmd == 'find':
        return find(' '.join(x for x in a[1:] if not x.startswith('--')))
    if cmd == 'build':
        return build()
    if cmd == 'check':
        return check()
    if cmd == 'changes':
        return changes()
    if cmd == 'sync':
        return sync()
    if cmd == 'stop-hook':
        return stop_hook()
    if cmd == 'test':
        return test()
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main() or 0)
