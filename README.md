# Gages

Un jeu de gages entre potes : une pioche de 5000 gages en trois niveaux, un tableau des scores
partagé qui repart à zéro chaque jeudi à 6 h (heure de Paris), un bilan de la semaine avec des
graphiques, et un historique qui se remplit au fil des semaines.

| Niveau | Points |
| --- | --- |
| Difficile | 1 |
| Super méga dur | 2 |
| Enfer sur terre | 3 |
| Gage custom (boîte à gages) | 1 |

## Fonctionnement

- Tirer un gage le retire de la pioche pour toujours. Il passe dans « Gages en jeu ».
- Le premier joueur qui le réussit le valide et prend les points. Une validation peut être annulée pendant 30 minutes.
- « Passer » jette le gage : il ne rapporte rien à personne et disparaît.
- La boîte à gages custom permet de proposer ses propres gages pour la semaine. L'auteur ne peut pas valider le sien.
- Tout est protégé par un code de groupe : sans lui, on ne peut ni lire ni modifier quoi que ce soit.

## Technique

- Site statique hébergé sur GitHub Pages (`index.html`, `stats.html`, `assets/`).
- Base de données Supabase (Postgres) : schéma et fonctions dans `supabase/setup.sql`.
- `tools/generer_gages.py` génère `data/gages.json` ; `tools/remplir_pioche.py CODE` l'envoie dans la pioche.
- La connexion se règle dans `assets/config.js` (URL du projet + clé publique).
