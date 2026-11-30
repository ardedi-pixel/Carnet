#!/usr/bin/env bash
# Hook SessionStart du deuxième cerveau : Graphify présent, graphe à jour, état court du projet.
# Ne bloque jamais la conversation : chaque étape a un délai et ses erreurs sont ignorées.
cd "${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}" || exit 0
if ! command -v graphify >/dev/null 2>&1; then
  timeout 90 python3 -m pip install -q --disable-pip-version-check graphifyy==0.9.123 >/dev/null 2>&1 || true
  hash -r 2>/dev/null
fi
timeout 100 python3 dev/brain/tools/brain.py status --hook 2>&1 || echo "Deuxième cerveau : état indisponible (lancer python3 dev/brain/tools/brain.py status)."
exit 0
