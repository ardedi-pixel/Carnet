#!/usr/bin/env python3
"""Hook UserPromptSubmit (à copier dans chaque projet, .claude/hooks/) : reconnaît une demande d'ajout ou de recherche
dans le cerveau central et le rappelle à l'assistant, en quelques mots. Ne lit ni n'envoie rien d'autre."""
import json, os, re, sys
from pathlib import Path

try:
    prompt = json.loads(sys.stdin.read() or '{}').get('prompt', '')
except Exception:
    sys.exit(0)
p = prompt.lower()
url = re.search(r'https?://', p)
add = re.search(r"(deuxi[eè]me cerveau|cerveau central|m[ée]moire globale|ma m[ée]moire|second brain|m[ée]morise|garde (ça|cette|ce)|conserve les connaissances)", p)
find = re.search(r"(que j'avais (enregistr|sauvegard|ajout)|dans quelle vid[ée]o|retrouve.*(enregistr|sauvegard|cerveau)|mes connaissances|connaissances (que j'ai )?enregistr)", p)
if not (add or find):
    sys.exit(0)
cands = [os.environ.get('CERVEAU_DIR', ''), str(Path.cwd().parent / 'cerveau'), '/home/user/cerveau', str(Path.home() / 'cerveau')]
where = next((c for c in cands if c and (Path(c) / 'tools' / 'cerveau.py').exists()), '')
loc = ('dossier %s' % where) if where else "dépôt GitHub privé ardedi-pixel/cerveau (pas encore dans cette session : l'attacher avec add_repo, le cloner, puis register_repo_root)"
kind = "AJOUT (procédure d'ajout d'AGENTS.md : add, lire la source, rédiger, finish, confirmer ; jamais de fausse confirmation)" if add and (url or not find) else 'RECHERCHE (find, show, citer les sources)'
print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext':
    'Cerveau central : demande de %s détectée. Emplacement : %s. Règles : %s/AGENTS.md. Ne rien y écrire de propre ou confidentiel au projet en cours.' % (kind, loc, where or 'cerveau')}}, ensure_ascii=False))
