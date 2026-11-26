# -*- coding: utf-8 -*-
"""Envoie data/gages.json dans la pioche Supabase (les doublons sont ignorés).

Usage : python -I tools/remplir_pioche.py CODE_DU_GROUPE
L'URL et la clé sont lues dans assets/config.js.
"""
import json
import os
import re
import sys
import urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.join(ICI, "..")

if len(sys.argv) != 2:
    sys.exit("Usage : python -I tools/remplir_pioche.py CODE_DU_GROUPE")
code = sys.argv[1]

config = open(os.path.join(RACINE, "assets", "config.js"), encoding="utf-8").read()
url = re.search(r'url:\s*"([^"]*)"', config).group(1).rstrip("/")
cle = re.search(r'key:\s*"([^"]*)"', config).group(1)
if not url or not cle:
    sys.exit("Remplis d'abord url et key dans assets/config.js")

gages = json.load(open(os.path.join(RACINE, "data", "gages.json"), encoding="utf-8"))
entetes = {"Content-Type": "application/json", "apikey": cle}
if cle.startswith("eyJ"):
    entetes["Authorization"] = "Bearer " + cle

total = 0
for i in range(0, len(gages), 500):
    corps = json.dumps({"p_code": code, "p_liste": gages[i:i + 500]}).encode("utf-8")
    req = urllib.request.Request(f"{url}/rest/v1/rpc/ajouter_gages", data=corps, headers=entetes, method="POST")
    try:
        with urllib.request.urlopen(req) as r:
            n = json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"Erreur {e.code} : {e.read().decode('utf-8', 'replace')}")
    total += n
    print(f"Lot {i // 500 + 1} : {n} gages ajoutés")
print(f"Terminé : {total} gages ajoutés à la pioche.")
