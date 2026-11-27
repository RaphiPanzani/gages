# -*- coding: utf-8 -*-
"""Lit data/mes_gages.txt et le met en ligne.

Usage :
  python -I tools/importer_gages.py --verifier               lit le fichier et affiche le bilan, n'envoie rien
  python -I tools/importer_gages.py CODE                     ajoute les gages à la pioche actuelle
  python -I tools/importer_gages.py CODE --remplacer         vide la pioche (gages pas encore tirés) puis ajoute

Les gages déjà tirés, faits ou passés, et donc tout l'historique, ne sont jamais touchés.
"""
import json
import os
import re
import sys
import urllib.request

RACINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def lire_fichier():
    gages, erreurs, vus = [], [], set()
    niveau = None
    chemin = os.path.join(RACINE, "data", "mes_gages.txt")
    for num, ligne in enumerate(open(chemin, encoding="utf-8-sig"), 1):
        t = " ".join(ligne.split())
        if not t or t.startswith("#"):
            continue
        m = re.fullmatch(r"\[([123])\]", t)
        if m:
            niveau = int(m.group(1))
            continue
        if t.lower().startswith("exemple :"):
            continue
        if niveau is None:
            erreurs.append(f"ligne {num} : gage avant tout [1], [2] ou [3]")
            continue
        if t[-1] not in ".!?»)":
            t += "."
        t = t[0].upper() + t[1:]
        if not 5 <= len(t) <= 300:
            erreurs.append(f"ligne {num} : {len(t)} caractères (il en faut entre 5 et 300)")
            continue
        if t.lower() in vus:
            continue
        vus.add(t.lower())
        gages.append({"texte": t, "niveau": niveau})
    return gages, erreurs


def appeler(url, cle, fn, corps):
    entetes = {"Content-Type": "application/json", "apikey": cle}
    if cle.startswith("eyJ"):
        entetes["Authorization"] = "Bearer " + cle
    req = urllib.request.Request(f"{url}/rest/v1/rpc/{fn}", data=json.dumps(corps).encode("utf-8"),
                                 headers=entetes, method="POST")
    try:
        with urllib.request.urlopen(req) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"Erreur {e.code} sur {fn} : {e.read().decode('utf-8', 'replace')}")


def main():
    args = sys.argv[1:]
    gages, erreurs = lire_fichier()
    compte = {n: sum(1 for g in gages if g["niveau"] == n) for n in (1, 2, 3)}
    print(f"{len(gages)} gages lus | Difficile : {compte[1]} | Super méga dur : {compte[2]} | Enfer : {compte[3]}")
    for e in erreurs:
        print("  ⚠", e)
    if not args or args[0] == "--verifier":
        return
    if not gages:
        sys.exit("Aucun gage dans le fichier, rien n'est envoyé.")
    code = args[0]
    config = open(os.path.join(RACINE, "assets", "config.js"), encoding="utf-8").read()
    url = re.search(r'url:\s*"([^"]*)"', config).group(1).rstrip("/")
    cle = re.search(r'key:\s*"([^"]*)"', config).group(1)

    if "--remplacer" in args:
        n = appeler(url, cle, "vider_pioche", {"p_code": code})
        print(f"Pioche vidée : {n} anciens gages retirés.")
    total = 0
    for i in range(0, len(gages), 500):
        total += appeler(url, cle, "ajouter_gages", {"p_code": code, "p_liste": gages[i:i + 500]})
    print(f"Terminé : {total} gages ajoutés à la pioche.")


main()
