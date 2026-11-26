# -*- coding: utf-8 -*-
"""Génère data/gages.json : 5000 gages trash répartis en 3 niveaux.

Niveau 1 = Difficile (1 pt), 2 = Super méga dur (2 pts), 3 = Enfer sur terre (3 pts).
Une partie est écrite à la main, le reste vient de modèles dont chaque morceau
a un "poids" de difficulté : la somme des poids donne le niveau.

Limites : la honte est pour celui qui fait le gage (et les autres joueurs, qui jouent).
Rien de sexuel, on n'insulte ni ne vise personne d'extérieur (profs compris),
pas de contact physique avec des inconnus, pas de vidéo d'inconnus, rien de dangereux ni d'illégal.

Usage : python -I tools/generer_gages.py
"""
import itertools
import json
import os
import random
from collections import Counter

R = random.Random(2026)
GAGES = {}
FIXES = set()
OBJECTIF = 5000


def niveau(poids):
    if poids == 3:
        return 1 if R.random() < 0.45 else 2
    return 1 if poids <= 2 else 2 if poids <= 4 else 3


def propre(texte):
    t = " ".join(texte.split())
    t = t[0].upper() + t[1:]
    if t[-1] not in ".!?»)":
        t += "."
    return t


def ajouter(texte, niv, fixe=False):
    t = propre(texte)
    if t not in GAGES:
        GAGES[t] = niv
    if fixe:
        FIXES.add(t)


def modele(quota, fmt, *listes):
    """Combine des listes de (texte, poids) et garde `quota` combinaisons au hasard."""
    tout = list(itertools.product(*listes))
    R.shuffle(tout)
    for combo in tout[:quota]:
        ajouter(fmt(*[c[0] for c in combo]), niveau(sum(c[1] for c in combo)))


# --------------------------------------------------------------------------
# 1. Gages écrits à la main
# --------------------------------------------------------------------------
DIFFICILE = [
    "Roter le plus fort possible à la cantine et dire « Pardon, c'est la quiche qui parle »",
    "Renifler les aisselles de chacun des autres joueurs et donner une note d'odeur sur 10, à voix haute",
    "Garder les mêmes chaussettes 3 jours d'affilée et les faire sentir aux autres joueurs chaque soir",
    "Faire un bruit de pet avec ta main à chaque fois que quelqu'un s'assoit à ta table de cantine",
    "Répondre « Ta mère » à toutes les questions des autres joueurs pendant une récré, même quand ça n'a aucun sens",
    "Boire un verre de jus de cornichon cul sec",
    "Manger une cuillère à soupe de mayonnaise nature devant les autres joueurs",
    "Crier « J'AI FAIM MAMAN » dans le couloir",
    "Faire une danse ultra gênante de 20 secondes dans les toilettes du lycée devant les autres joueurs",
    "Te curer le nez de façon très exagérée (sans rien toucher) pendant toute une récré",
    "Rentrer en classe en disant « Wesh la famille » à la place de « Bonjour »",
    "Dire « Ah ouais, chaud » à absolument tout ce qu'on te dit pendant une heure de cantine",
    "Manger ton yaourt directement en le lapant comme un chien, à la cantine",
    "Lécher ton plateau de cantine (ta partie propre) après avoir fini ton dessert",
    "Mettre ton caleçon ou ta culotte par-dessus ton jogging pendant toute une récré",
    "Laisser les autres joueurs te dessiner une moustache au feutre lavable, et la garder une demi-journée",
    "Imiter le cri d'une chèvre qui hurle, très fort, dans la cour",
    "Annoncer à ta table : « J'ai pas pris de douche depuis mardi » et assumer jusqu'au bout",
    "Hurler « J'AI GLISSÉ, CHEF ! » à chaque fois que tu descends une marche d'escalier pendant une journée",
    "Envoyer « je t'aime bébé 🥺 » à un des autres joueurs dans le groupe de classe, sans explication",
    "Faire semblant d'avoir une diarrhée urgente et courir aux toilettes en criant « ÇA VIENT, ÇA VIENT »",
    "Mâcher ton chewing-gum la bouche ouverte, comme une vache, pendant toute une matinée",
    "Faire le bruit d'un pet à chaque fois que tu t'assois pendant une journée",
    "Demander à un des autres joueurs son pire jeu de mots, puis le raconter à 5 inconnus en riant très fort",
    "Faire un bisou sur le crâne chauve d'un des autres joueurs ou, à défaut, sur son coude, devant la cantine",
    "Te faire appeler « Le Puant » par les autres joueurs pendant une journée et répondre à chaque fois",
    "Prendre une photo de toi avec ta pire tête du matin et la mettre en fond d'écran de ton tel pendant une semaine",
    "Commander à la boulangerie « une baguette pas trop cuite, comme mes fesses »",
    "Dire « Je suis un gros porc » avant chaque bouchée de ton repas de cantine",
    "Te mettre un tampon de gros mot au stylo sur la main (« CRADO ») et le montrer à chaque personne qui te parle",
]

SUPER_DUR = [
    "Crier « QUI A PÉTÉ ?! » au milieu de la cantine, puis te lever et avouer « C'était moi, désolé »",
    "Te rouler par terre dans la cour en faisant un caprice de bébé pendant 20 secondes parce qu'il n'y a plus de frites",
    "Manger une sardine à l'huile avec du Nutella dessus",
    "Te faire une coupe de cheveux choisie par les autres joueurs (avec du gel, rien de définitif) et la garder toute la journée",
    "Annoncer dans le groupe de classe : « Quelqu'un a retrouvé mon slip préféré ? Il est jaune avec des dinosaures »",
    "Faire un concours de rots avec un inconnu qui accepte, dans la cour",
    "Venir au lycée en peignoir et claquettes-chaussettes toute une matinée (si le règlement le permet)",
    "Pleurer à chaudes larmes (de faux sanglots, très bruyants) dans la queue de la cantine parce qu'il n'y a plus de dessert",
    "Envoyer un message vocal à ta mère où tu lui annonces que tu t'es fait tatouer la tête de Shrek sur la fesse",
    "Lire à voix haute, devant les autres joueurs et 5 inconnus, ton historique de recherche Google des 3 derniers jours",
    "Te laisser gifler le front avec une tranche de jambon par un des autres joueurs, au milieu de la cour",
    "Faire une déclaration d'amour ultra cringe à un des autres joueurs, à genoux, au milieu de la cour, avec un poème qui rime en « -ouille »",
    "Faire une story Instagram où tu manges ton repas comme un porc, sans les mains",
    "Mettre en photo de profil une photo de toi la bouche pleine de purée pendant une semaine",
    "Demander à un surveillant, très sérieux : « Vous auriez du papier toilette ? C'est une urgence de niveau 3 »",
    "Faire le tour de la cour avec un panneau « J'AI PÉTÉ EN COURS DE MATHS » accroché au dos",
    "Manger un oignon cru en croquant dedans comme une pomme (au moins 3 bouchées)",
    "Te faire écrire « LOSER » sur le front au feutre lavable et le garder jusqu'à la fin de la récré",
    "Rester assis par terre au milieu du couloir à te balancer en chantant « La Danse des canards » pendant 1 minute",
    "Faire une imitation de quelqu'un qui vomit (bruits compris, sans rien vomir) dans la poubelle de la cour",
    "Envoyer « Tu me manques, tu sais pourquoi » à 3 contacts au hasard, puis expliquer que c'était un gage seulement le lendemain",
    "Demander à la caisse d'un supermarché s'il y a une réduction pour les gens qui sentent mauvais",
    "Garder une chaussette sale dans ta poche toute la journée et la sortir pour te moucher dedans (faux mouchage) devant les autres",
    "Aller voir un groupe de terminale et leur demander : « Ça se voit que j'ai pas de copine/copain ? »",
]

ENFER = [
    "Faire une annonce debout sur une chaise à la cantine : « Je tiens à m'excuser, c'est moi qui pue depuis septembre »",
    "Venir au lycée avec un slip ou une culotte par-dessus ton pantalon toute une journée (si le règlement le permet)",
    "Manger un mélange préparé par les autres joueurs : yaourt, ketchup, cornichon et chocolat (rien d'autre, rien de périmé)",
    "Envoyer dans le groupe de famille : « J'ai fait caca dans mon pantalon au lycée » et attendre 1 heure avant de dire que c'est un gage",
    "Faire une chorégraphie de twerk de 30 secondes, en jogging, au milieu de la cour, sur une musique choisie par les autres",
    "Poster en story une vidéo de toi qui chantes « Les Lacs du Connemara » sous la douche (habillé, dans une douche vide)",
    "Te faire raser un sourcil… au maquillage : les autres te le cachent avec du fond de teint, et tu le gardes toute une journée",
    "Faire un discours de 1 minute devant au moins 20 élèves sur ta « relation compliquée avec les toilettes du lycée »",
    "Laisser les autres joueurs choisir et poster ta photo de profil sur tous tes réseaux pendant une semaine (rien d'illégal ni de sexuel)",
    "Faire un défilé de mode dans la cour en sac poubelle (troué pour la tête et les bras) devant au moins 15 personnes",
    "Laisser les autres joueurs écrire et envoyer un message (gênant mais pas méchant) à la personne de ton choix dans tes contacts",
    "Manger un piment entier de supermarché (pas un piment extrême), sans boire pendant 1 minute",
    "Chanter « Tchiki Tchiki Tchiki » à pleins poumons dans le bus, du premier au dernier arrêt de ton trajet",
    "Te mettre à genoux dans la cour, lever les bras au ciel et hurler « POURQUOI LA CANTINE ?! POURQUOOOOI ?! » pendant 30 secondes",
    "Passer toute une journée en ne parlant qu'en rotant ou en grognant, même avec ta famille le soir",
    "Lire à voix haute, devant les autres joueurs, tes 20 derniers messages envoyés à ta mère, avec le ton d'un acteur de tragédie",
    "Venir toute une journée habillé comme un beauf de camping : marcel, short, claquettes-chaussettes et banane (si le règlement le permet)",
    "Faire une demande en mariage, à genoux, avec une frite en guise de bague, à un des autres joueurs, au milieu de la cantine",
]

for t in DIFFICILE:
    ajouter(t, 1, fixe=True)
for t in SUPER_DUR:
    ajouter(t, 2, fixe=True)
for t in ENFER:
    ajouter(t, 3, fixe=True)

# --------------------------------------------------------------------------
# 2. Modèles
# --------------------------------------------------------------------------
LIEUX_PUBLICS = [
    ("dans le couloir", 1), ("dans la queue de la cantine", 2), ("au milieu de la cour", 2),
    ("dans le bus", 2), ("à la boulangerie", 2), ("devant le portail du lycée à la sortie", 2),
    ("dans la cage d'escalier", 1), ("dans une rue commerçante", 2), ("dans le hall du lycée", 2),
    ("dans un supermarché", 2), ("au McDo", 2), ("devant le CDI", 2),
]

# --- Crier des trucs gênants -------------------------------------------------
CRIS = [
    ("« J'AI PERDU MON SLIP ! »", 1), ("« MAMAAAAAN ! J'AI FINI ! »", 2), ("« QUI A PÉTÉ ? AVOUEZ ! »", 1),
    ("« JE SUIS ENCEINT ! »", 2), ("« J'AI UNE ENVIE PRESSANTE ! LAISSEZ PASSER ! »", 1),
    ("« J'AI MANGÉ DES HARICOTS, ÉLOIGNEZ-VOUS ! »", 1), ("« LIBÉREZ LES FRITES ! »", 0),
    ("« MON CALEÇON EST À L'ENVERS ET J'ASSUME ! »", 2), ("« JE SUIS LE ROI DES PUANTS ! »", 1),
    ("« J'AI PAS DE COPINE ET PAS DE COPAIN, ET ALORS ?! »", 2), ("« JE SUIS UN HAMSTER ! »", 1),
    ("« QUELQU'UN A VU MA DIGNITÉ ? JE L'AI PERDUE ! »", 1), ("« J'AI FAIT PIPI DANS MA CULOTTE ! »", 2),
    ("« ALERTE ROT IMMINENT ! »", 0), ("« J'AI BESOIN D'UN CÂLIN, LÀ, MAINTENANT ! »", 1),
    ("« JE SENS LE FROMAGE ET J'EN SUIS FIER ! »", 1), ("« LA CANTINE M'A TUER ! »", 0),
    ("« QUI VEUT VOIR MES ORTEILS ? »", 1), ("« JE ME SUIS PAS LAVÉ DEPUIS LUNDI ! »", 2),
    ("« ADIEU MONDE CRUEL ! »", 0),
]
MODIF_CRI = [("", 0), ("en levant les bras au ciel", 0), ("puis repartir comme si de rien n'était", 1),
             ("trois fois de suite", 1), ("en tapant du pied comme un bébé", 1)]
modele(640, lambda c, l, m: f"Crier {c} {l} {m}", CRIS, LIEUX_PUBLICS, MODIF_CRI)

# --- Rots, pets et bruits dégueu -----------------------------------------------
BRUITS = [
    ("Faire un rot sonore", 1), ("Faire un bruit de pet sous ton aisselle", 1), ("Faire semblant de vomir (bruits compris, rien de réel)", 2),
    ("Faire un bruit de pet avec ta bouche, très long", 1), ("Roter l'alphabet (au moins jusqu'à F)", 2),
    ("Renifler très fort comme un cochon", 1), ("Faire le bruit de quelqu'un qui pousse aux toilettes", 2),
    ("Imiter un pet qui dure 10 secondes", 2), ("Faire des bruits de bisous baveux", 1),
    ("Imiter un chameau qui crache (sans cracher)", 1),
]
QUAND = [("une fois", 0), ("trois fois dans la journée", 2),
         ("à chaque fois qu'un des autres joueurs claque des doigts, pendant toute une récré", 1),
         ("puis dire « Excusez-moi, c'est culturel »", 1), ("puis accuser très sérieusement un des autres joueurs", 1)]
modele(420, lambda b, l, q: f"{b} {l}, {q}", BRUITS, LIEUX_PUBLICS, QUAND)

# --- Bouffe dégueu (sans danger) ---------------------------------------------
BOUFFE = [
    ("une cuillère de moutarde pure", 1), ("un cornichon trempé dans du chocolat chaud", 1),
    ("une tartine de Nutella au thon", 2), ("une sardine à la confiture", 2), ("une gousse d'ail crue", 2),
    ("une rondelle d'oignon cru", 1), ("une chips trempée dans du yaourt", 0), ("une frite trempée dans de la compote", 0),
    ("une cuillère de ketchup nature", 0), ("une cuillère de cornichons au lait", 1), ("une banane avec la peau (un morceau)", 2),
    ("un carré de chocolat avec de la moutarde", 1), ("une tranche de citron avec la peau", 1),
    ("une cuillère de sauce soja nature", 1), ("un morceau de pain trempé dans du jus de cornichon", 1),
    ("un bonbon trempé dans du vinaigre", 1), ("une crêpe au fromage râpé et au sucre", 0),
    ("un biscuit trempé dans de la sauce barbecue", 0), ("une cuillère de pâté à la confiture de fraise", 1),
    ("un morceau de fromage qui pue (genre maroilles)", 2),
]
COMMENT = [("devant les autres joueurs", 0), ("sans grimacer", 1), ("en disant « Miam, comme chez mamie »", 0),
           ("à ta table de cantine, devant tout le monde", 1), ("les yeux fermés, au choix des autres joueurs", 1),
           ("et faire la critique gastronomique à voix haute", 1), ("en moins de 10 secondes", 1)]
modele(300, lambda b, c: f"Manger {b} {c}", BOUFFE, COMMENT)

# --- Inconnus au lycée -------------------------------------------------------
ELEVES = [
    ("un élève que tu ne connais pas", 1), ("un élève de seconde que tu ne connais pas", 1),
    ("un élève de terminale que tu ne connais pas", 2), ("un élève de première que tu ne connais pas", 1),
    ("un élève au hasard dans la cour", 1),
]
ACTIONS_ELEVE = [
    ("et lui demander de sentir ton haleine et de la noter sur 10", 1),
    ("et lui demander : « Franchement, je pue ? Sois honnête »", 1),
    ("et lui proposer de t'acheter une chaussette usagée 1 euro (sans rien vendre pour de vrai)", 2),
    ("et lui demander s'il ou elle veut voir ta collection de croûtes de nez (tu n'en as pas, rassure-toi)", 2),
    ("et lui demander de te noter ta tête sur 10, sans pitié", 1),
    ("et lui raconter ta pire honte de toute ta vie, en détail", 2),
    ("et lui demander : « Tu penses que j'ai l'air d'un mec ou d'une meuf qui a déjà vomi en bus ? »", 1),
    ("et lui proposer un concours de rots", 2),
    ("et lui demander s'il ou elle a un mouchoir parce que « ça coule »", 1),
    ("et lui annoncer très sérieusement que tu viens de péter et que tu t'excuses officiellement", 2),
    ("et lui demander de te dire ce qu'il ou elle pense vraiment de ta coupe", 1),
    ("et lui demander : « Tu préfères un pet silencieux mais mortel ou un pet bruyant sans odeur ? »", 1),
    ("et lui demander de t'apprendre l'insulte la plus nulle qu'il ou elle connaît (pas méchante)", 1),
    ("et lui faire un câlin… à son sac (avec sa permission)", 2),
    ("et lui demander de choisir le prochain gage d'un des autres joueurs, le plus trash possible", 1),
    ("et lui présenter un des autres joueurs comme « ton ex qui ne s'en remet pas »", 2),
    ("et lui demander un conseil pour « arrêter de manger mes crottes de nez »", 3),
    ("et lui demander de deviner la couleur de ton caleçon ou de ta culotte", 2),
    ("et lui demander : « Tu crois que je peux devenir influenceur avec ma tête ? »", 1),
    ("et lui demander s'il ou elle a déjà fait pipi dans une piscine, puis avouer en premier", 2),
]
modele(560, lambda a, b: f"Aller voir {a} {b}", ELEVES, ACTIONS_ELEVE)

# --- Inconnus dehors ---------------------------------------------------------
LIEUX_DEHORS = [
    ("À la boulangerie,", 1), ("À la caisse d'un supermarché,", 1), ("Au McDo,", 1), ("Dans un kebab,", 1),
    ("Dans une rue commerçante,", 1), ("Au parc,", 1), ("À la gare,", 2), ("Dans un magasin de vêtements,", 1),
    ("À l'arrêt de bus,", 1), ("Au marché,", 1), ("Dans un magasin de sport,", 1),
]
ACTIONS_DEHORS = [
    ("demander s'il y a une réduction pour les gens qui sentent mauvais", 1),
    ("demander à un inconnu s'il a du papier toilette « parce que c'est une urgence »", 1),
    ("demander à un vendeur s'ils vendent des caleçons « déjà portés, pour le confort »", 2),
    ("annoncer à voix haute « Désolé pour l'odeur, c'est moi » en entrant", 2),
    ("commander « le truc le plus gras que vous avez, je suis en dépression »", 1),
    ("demander à un inconnu de te noter ta façon de marcher sur 10 (et marcher comme un pingouin devant lui)", 2),
    ("faire un rot sonore puis dire « C'était pas moi » en regardant ailleurs", 2),
    ("demander un Happy Meal « pour mon fils imaginaire, Kevin »", 1),
    ("demander à un inconnu de deviner ce que tu as mangé à midi en sentant ton haleine (de loin)", 2),
    ("chanter le refrain de « Djadja » à voix haute pendant que tu attends", 3),
    ("demander au vendeur s'il te trouve beau ou belle, sans rire", 2),
    ("demander très sérieusement si on peut payer « en câlins »", 1),
    ("faire tes courses en poussant un caddie et en faisant des bruits de moto", 2),
    ("parler comme un vieux beauf au PMU pendant tout ton passage", 1),
    ("demander à un inconnu de te prendre en photo en pleine pose de bodybuilder ridicule", 2),
    ("pleurer (pour de faux) parce qu'il n'y a plus ton produit préféré, pendant 20 secondes", 3),
    ("demander à un inconnu : « Excusez-moi, j'ai une crotte de nez ? » en approchant ta tête", 2),
    ("demander s'ils ont des préservatifs… pour tes doigts, parce que tu as froid", 3),
]
ACTIONS_DEHORS = [a for a in ACTIONS_DEHORS if "préservatif" not in a[0]]
modele(560, lambda a, b: f"{a} {b}", LIEUX_DEHORS, ACTIONS_DEHORS)

# --- Profs : questions culottées (jamais insultantes) ------------------------
QUESTIONS_PROF = [
    ("« Vous étiez le genre d'élève relou au lycée ? »", 0), ("« Vous avez déjà eu une colle ? Pour quoi ? »", 0),
    ("« C'est quoi la pire bêtise que vous avez faite à mon âge ? »", 1), ("« Vous avez déjà vomi dans un bus scolaire ? »", 2),
    ("« Vous avez déjà copié en contrôle ? Soyez honnête »", 1), ("« Vous nous détestez parfois ? Un petit peu ? »", 1),
    ("« Vous faites quoi le week-end, vous allez en boîte ? »", 2), ("« C'est quoi votre pire honte de prof ? »", 1),
    ("« Vous avez un surnom chez les profs ? »", 1), ("« Vous avez déjà eu un fou rire en plein cours ? »", 0),
    ("« Vous avez déjà dormi pendant une réunion ? »", 1), ("« C'est quoi l'excuse la plus nulle qu'un élève vous a sortie ? »", 0),
    ("« Si vous deviez mettre une note à notre classe, ce serait combien sur 20 ? »", 1),
    ("« Vous avez déjà dit un gros mot devant une classe ? »", 1), ("« Vous écoutez du rap en corrigeant nos copies ? »", 1),
    ("« Vous avez déjà regretté d'être devenu prof ? Même un jour ? »", 2),
    ("« Vous mangez à la cantine, vous ? Vous survivez comment ? »", 1),
    ("« Vous êtes plutôt pet silencieux ou rot bruyant ? »", 3),
]
MOMENTS_PROF = [
    ("à ton prof, à la fin du cours", 1), ("à un prof que tu n'as pas en cours, dans le couloir", 2),
    ("à ton prof, en levant la main au moment des questions, devant toute la classe", 3),
    ("à un surveillant", 1), ("au CPE, en passant à son bureau", 2), ("au prof d'EPS, pendant l'échauffement", 2),
]
modele(240, lambda a, b: f"Demander {b} : {a}", QUESTIONS_PROF, MOMENTS_PROF)

# --- Tenues trash ------------------------------------------------------------
TENUES = [
    ("en claquettes-chaussettes", 1), ("en peignoir", 2), ("en pyjama", 2), ("avec ton caleçon ou ta culotte par-dessus ton jogging", 3),
    ("en tenue de beauf de camping (marcel, short, banane)", 2), ("avec un sac poubelle en guise de veste", 2),
    ("avec une fausse moustache dégueu dessinée au feutre lavable", 2), ("avec les cheveux gominés comme un mafieux", 1),
    ("avec un bonnet de bain", 2), ("avec un collier de saucisses en plastique", 2), ("avec un t-shirt écrit à la main « JE PUE »", 2),
    ("avec un t-shirt écrit à la main « CÉLIBATAIRE ET DÉSESPÉRÉ »", 3), ("en pantalon de survêt rentré dans les chaussettes", 1),
    ("avec ton t-shirt à l'envers et l'étiquette bien visible", 0), ("avec un bob Ricard (ou n'importe quel bob ringard)", 1),
    ("avec une banane portée sur le front", 2), ("avec des lunettes de soleil de beauf", 0), ("avec une auréole de sueur dessinée sous les bras au feutre lavable", 2),
    ("avec une couche-culotte en papier toilette par-dessus ton pantalon", 3), ("avec un tutu par-dessus ton jogging", 2),
]
DUREES_TENUE = [("pendant une récré", 0), ("pendant une matinée", 1), ("toute la journée", 2), ("pendant 2 jours d'affilée", 3)]
modele(240, lambda a, b: f"Venir au lycée {a} {b} (si le règlement le permet)", TENUES, DUREES_TENUE)

# --- Parler comme… ----------------------------------------------------------
FACONS = [
    ("comme un vieux beauf au PMU", 1), ("comme un influenceur qui vend des formations en crypto", 1),
    ("comme un commentateur de foot qui a trop bu de café", 1), ("comme un bébé qui fait un caprice", 2),
    ("comme un chanteur de rap qui fait son ego trip", 1), ("en rotant au milieu de chaque phrase", 3),
    ("en ajoutant « sa race » à la fin de chaque phrase (jamais devant un adulte)", 1),
    ("en remplaçant chaque mot par « prout » une fois sur trois", 2), ("comme un candidat de télé-réalité", 1),
    ("comme un coach de muscu qui hurle", 2), ("comme un vieux pervers de dessin animé… non, comme un vieux grincheux", 1),
    ("comme un chevalier du Moyen Âge qui a la gueule de bois", 1), ("avec la voix la plus aiguë possible", 2),
    ("en reniflant très fort entre chaque phrase", 1), ("comme un pirate qui a perdu son perroquet", 1),
    ("en parlant de toi à la troisième personne et en t'appelant « le Gros »", 2),
    ("comme un vendeur de télé-achat qui vend ta propre odeur", 2), ("comme une racaille de dessin animé des années 90", 1),
    ("uniquement avec des grognements d'homme des cavernes", 3), ("comme si tu avais une patate chaude dans la bouche", 1),
]
FACONS = [f for f in FACONS if "pervers" not in f[0] and "racaille" not in f[0]]
DUREES_PARLER = [("pendant une récré", 0), ("pendant tout le repas de la cantine", 1), ("pendant tout un trajet de bus", 1),
                 ("pendant une demi-journée", 2), ("toute une journée, même quand un prof t'interroge (en restant poli)", 4)]
modele(200, lambda a, b: f"Parler {a} {b}", FACONS, DUREES_PARLER)

# --- Sport humiliant --------------------------------------------------------
EXOS = [
    ("pompes en grognant comme un animal à chaque montée", {10: 0, 25: 1, 50: 2}),
    ("squats en criant « JE SUIS UNE BÊTE »", {20: 0, 50: 1, 100: 2}),
    ("jumping jacks en slip… non, en tenue normale mais en chantant du Céline Dion", {20: 0, 50: 1, 100: 2}),
    ("burpees en hurlant le nom d'un des autres joueurs", {10: 1, 20: 2, 30: 3}),
    ("pompes avec le sac d'un des autres joueurs sur le dos", {10: 1, 20: 2, 40: 3}),
    ("fentes en marchant comme un canard", {20: 0, 40: 1, 80: 2}),
]
EXOS = [(e.replace("en slip… non, en tenue normale mais ", ""), n) for e, n in EXOS]
LIEUX_SPORT = [("au milieu de la cour", 1), ("devant la cantine", 2), ("dans le hall du lycée", 2),
               ("devant le portail à la sortie", 2), ("devant le CDI", 2), ("dans un parc, devant les passants", 1)]
for exo, nombres in EXOS:
    for n, w in nombres.items():
        for lieu, wl in LIEUX_SPORT:
            ajouter(f"Faire {n} {exo} {lieu}", niveau(w + wl))

# --- Cantine trash ----------------------------------------------------------
CANTINE = [
    ("manger tout ton plat sans couverts, avec les mains", 1), ("manger comme un chien, sans les mains, juste la bouche", 2),
    ("faire un rot à la fin du repas et dire « Mes compliments au chef »", 1),
    ("mélanger ton plat et ton dessert dans la même assiette et tout finir", 2),
    ("annoncer à ta table que tu as pété sur les haricots", 1), ("lécher ton assiette jusqu'à ce qu'elle brille", 2),
    ("boire ton verre d'eau en faisant le bruit d'un évier qui se vide", 1), ("faire un concours de qui mange le plus vite, et perdre exprès en vomissant (pour de faux)", 2),
    ("parler la bouche pleine pendant tout le repas, en postillonnant (sur les autres joueurs seulement)", 1),
    ("faire une déclaration d'amour à ton steak haché devant ta table", 1), ("pleurer (pour de faux) devant ton plat en disant « Il me rappelle mon ex »", 2),
    ("demander à la table voisine si elle veut tes restes, en tendant ton assiette à moitié mangée", 3),
    ("te mettre de la purée sur le nez et la garder jusqu'à la fin du repas", 2), ("manger ta compote avec une fourchette en grognant", 1),
]
EN_PLUS = [("", 0), ("devant une table d'élèves que tu ne connais pas", 2), ("sans rire une seule fois", 1),
           ("avec une serviette nouée autour du cou comme un bavoir", 1)]
modele(56, lambda a, b: f"À la cantine, {a}" + (f", {b}" if b else ""), CANTINE, EN_PLUS)

# --- Discours trash ---------------------------------------------------------
SUJETS = [
    "ta relation compliquée avec les toilettes du lycée", "pourquoi les pets devraient être un sport olympique",
    "l'odeur de tes pieds et son évolution depuis la sixième", "ta plus grosse honte de toute ta vie",
    "pourquoi tu es célibataire (analyse détaillée)", "le jour où tu as vomi le plus loin",
    "les crottes de nez, nourriture ou déchet", "tes 5 pires coupes de cheveux", "pourquoi la cantine veut ta mort",
    "le meilleur endroit pour péter discrètement au lycée", "ta technique secrète pour ne pas te doucher",
    "pourquoi le kebab est supérieur à l'amour", "le pire râteau de ta vie (vrai ou inventé)",
    "pourquoi tu sens le fromage", "ton plan pour devenir le roi des beaufs", "la fois où tu as fait pipi dans ton lit (vraie ou pas)",
    "l'importance du rot dans la culture française", "pourquoi un des autres joueurs est un gros nul",
    "tes chaussettes et leur vie secrète", "le caca, ce sujet qu'on n'ose jamais aborder", "ton historique YouTube le plus honteux",
    "la meilleure façon de manger un kebab sans en mettre partout", "pourquoi tu es la personne la plus moche du lycée (ironiquement)",
    "les poils, ces amis qui nous veulent du mal", "le jour où ta mère t'a grillé",
]
FORMATS = [("un discours passionné de 30 secondes", 0), ("un discours passionné d'une minute", 1),
           ("une conférence de 2 minutes avec un tableau imaginaire", 2)]
PUBLICS = [("devant les autres joueurs, dans la cour", 0), ("devant au moins 5 élèves que tu ne connais pas", 2),
           ("devant toute une table de cantine", 2), ("debout sur un banc de la cour", 3),
           ("devant au moins 20 personnes", 4)]
modele(380, lambda s, f, p: f"Faire {f} sur {s}, {p}", [(s, 1) for s in SUJETS], FORMATS, PUBLICS)

# --- Sondages trash ---------------------------------------------------------
SONDAGES = [
    "Tu préfères péter devant ton crush ou roter devant ta grand-mère ?",
    "Tu as déjà fait pipi sous la douche ?", "Crotte de nez : tu manges ou tu colles ?",
    "Tu te laves tous les jours ? Vraiment tous les jours ?", "Tu préfères puer des pieds ou de la bouche pendant un an ?",
    "Le pire plat de la cantine, c'est quoi ?", "Tu as déjà vomi en public ?",
    "Tu préfères manger un ver de terre ou lécher une poubelle ?", "Combien de temps tu peux tenir sans te doucher ?",
    "Tu as déjà mis le même caleçon deux jours de suite ?", "Kebab sauce blanche ou samouraï ?",
    "Tu préfères ne plus jamais manger de pizza ou ne plus jamais te brosser les dents ?",
    "Tu as déjà fait semblant d'être malade pour sécher ?", "Tu préfères avoir des aisselles qui puent ou des pieds qui puent ?",
    "C'est quoi ta pire honte au lycée ?", "Tu préfères qu'on lise tes messages ou ton historique de recherche ?",
    "Pet silencieux mais mortel, ou pet bruyant sans odeur ?", "Tu as déjà pleuré devant un film nul ?",
    "Tu préfères chanter du Céline Dion dans la cour ou danser la Macarena en cours ?",
    "Tu as déjà mangé un truc tombé par terre ?", "Tu préfères perdre tes cheveux ou tes sourcils ?",
    "Ton pire râteau, c'était quoi ?", "Tu as déjà été grillé par tes parents en train de faire un truc gênant ?",
    "Tu préfères une semaine sans téléphone ou une semaine sans douche ?",
]
NOMBRES = [("5", 0), ("10", 1), ("20", 2), ("40", 3)]
OU = [("au lycée", 1), ("dans la rue", 2)]
modele(380, lambda q, n, o: f"Faire un sondage auprès de {n} inconnus {o}, carnet à la main : « {q} »",
       [(q, 0) for q in SONDAGES], NOMBRES, OU)

# --- Démarches ridicules -----------------------------------------------------
DEMARCHES = [
    ("quelqu'un qui a une diarrhée urgente", 2), ("un pingouin bourré", 1), ("un gorille en rut… en colère", 2),
    ("un mannequin qui s'est fait dessus", 2), ("un zombie qui a la gastro", 2), ("un cow-boy qui a des hémorroïdes", 2),
    ("un vieux qui a perdu son dentier", 1), ("un crabe qui a trop mangé", 1), ("un bébé qui vient d'apprendre à marcher", 2),
    ("une poule qui va pondre", 2), ("quelqu'un qui a un caillou dans le slip", 2), ("un sumo", 1),
    ("au ralenti comme dans un film d'action raté", 1), ("un robot qui a besoin d'aller aux toilettes", 1),
]
DEMARCHES = [(d.replace(" en rut… en colère", " en colère"), w) for d, w in DEMARCHES]
TRAJETS = [("dans le couloir", 0), ("à travers toute la cour", 1), ("du portail jusqu'à ta salle de cours", 1),
           ("dans la rue sur 100 mètres", 1), ("dans tout un rayon de supermarché", 1), ("jusqu'à la cantine", 1)]
SONS = [("", 0), ("en faisant les bruitages", 1), ("en gardant un visage très sérieux", 0)]
modele(240, lambda a, b, c: f"Marcher comme {a} {b} {c}".replace("comme au ralenti", "au ralenti"), DEMARCHES, TRAJETS, SONS)

# --- Téléphone et réseaux ---------------------------------------------------
MESSAGES = [
    ("« J'ai fait caca dans mon pantalon, venez me chercher »", 2), ("« Je crois que je suis amoureux de mon prof de maths… de ses équations »", 1),
    ("« J'ai décidé d'arrêter le lycée pour devenir rappeur »", 1), ("« Je me suis fait tatouer ton prénom sur la fesse »", 2),
    ("« Quelqu'un a vu mon slip ? Il est où ?? »", 2), ("« Je t'aime bébé 🥺 tu me manques trop »", 2),
    ("« Je viens de péter dans le bus et tout le monde me regarde »", 1), ("« J'ai mangé un ver de terre, je me sens bizarre »", 1),
    ("« Je suis enceint (je sais pas comment) »", 1), ("« J'ai vomi sur la prof, je fais quoi ? »", 2),
    ("« Bonne nuit mon petit chou à la crème 😘 »", 1), ("« Je pue tellement que mon chien m'évite »", 1),
]
DESTINATAIRES = [("à un des autres joueurs", -1), ("dans le groupe de classe", 2), ("dans le groupe de famille", 2),
                 ("à un de tes parents", 1), ("à 3 contacts au hasard", 2), ("à un de tes grands-parents", 2)]
ATTENTE = [("et expliquer tout de suite que c'est un gage", 0), ("et attendre 30 minutes avant de dire que c'est un gage", 1),
           ("et ne rien expliquer avant le lendemain", 2)]
modele(200, lambda m, d, a: f"Envoyer {m} {d}, {a}", MESSAGES, DESTINATAIRES, ATTENTE)

PROFILS = [("une photo de toi la bouche pleine de purée", 1), ("une photo de ton pied (le plus moche possible)", 1),
           ("ta pire photo choisie par les autres joueurs", 2), ("une photo de toi en train de faire un double menton", 1),
           ("un selfie de toi en train de faire semblant de pleurer", 1), ("une photo de toi avec des crottes de nez… en pâte à modeler", 2),
           ("une photo de toi déguisé en beauf", 1), ("une photo de toi avec une couche en papier toilette", 2)]
DUREES_PROFIL = [("pendant 3 jours", 0), ("pendant une semaine", 1), ("pendant deux semaines", 2)]
for p, w in PROFILS:
    for d, wd in DUREES_PROFIL:
        ajouter(f"Mettre en photo de profil {p} {d}", niveau(w + wd + 1))
        ajouter(f"Poster en story {p}, avec la légende « Mon meilleur profil », et la laisser 24 h", niveau(w + 2))

# --- Défis entre joueurs ---------------------------------------------------
ENTRE = [
    ("Laisser les autres joueurs te dessiner ce qu'ils veulent sur le visage au feutre lavable (rien de sexuel), et le garder une heure", 2),
    ("Laisser les autres joueurs choisir ta coiffure du lendemain (gel, élastiques, tout est permis tant que ça part)", 2),
    ("Laisser les autres joueurs fouiller ta galerie photo pendant 30 secondes et montrer la photo de leur choix", 3),
    ("Laisser les autres joueurs envoyer un message vocal gênant (pas méchant) à la personne de leur choix depuis ton tel", 3),
    ("Te laisser renifler les pieds par les autres joueurs et écouter leur verdict sans broncher", 1),
    ("Renifler les chaussettes d'un des autres joueurs après le sport", 2),
    ("Laisser un des autres joueurs te mettre une gifle… avec une tranche de jambon", 1),
    ("Porter le caleçon ou la culotte propre d'un des autres joueurs sur la tête pendant 1 minute", 2),
    ("Lire à voix haute, devant les autres joueurs, la dernière conversation de ton choix avec ta mère", 2),
    ("Laisser les autres joueurs choisir ta sonnerie de téléphone pour une semaine, le pire bruit possible", 1),
    ("Laisser les autres joueurs choisir ta photo de profil pour une semaine (rien de sexuel ni de méchant)", 2),
    ("Montrer aux autres joueurs les 10 dernières recherches de ton historique YouTube", 2),
    ("Masser les pieds d'un des autres joueurs pendant 1 minute, à la récré", 2),
    ("Te faire lécher… non, te faire péter dessus par un des autres joueurs (au moins essayer)", 2),
    ("Laisser les autres joueurs choisir 3 mots grossiers (mais pas des insultes) que tu dois glisser dans tes conversations avec ta famille au dîner", 2),
    ("Avouer aux autres joueurs ta plus grosse honte de toute ta vie, sans mentir", 1),
    ("Raconter aux autres joueurs ton pire râteau, avec tous les détails", 1),
    ("Faire un bisou sur la joue de chacun des autres joueurs devant le portail, en disant « Bonne journée mes amours »", 2),
]
for t, n in ENTRE:
    t = t.replace("Te faire lécher… non, te faire péter dessus", "Te faire péter dessus")
    ajouter(t, n)

# --- Chansons trash --------------------------------------------------------
CHANSONS = [(c, 0) for c in [
    "« Les Sardines »", "« Les Lacs du Connemara »", "« Tchiki Tchiki Tchiki »", "« La Chenille »",
    "« Djadja »", "« Femme Like U »", "« Les Démons de minuit »", "« Joe le taxi »", "« Le Bal masqué »",
    "« Mon truc en plumes »", "« Ah ! Les petits pois »", "« La Bonne du curé »",
    "« Alexandrie Alexandra »", "« Je te survivrai »", "« Freed from Desire »", "« Wannabe »",
    "« My Heart Will Go On »", "« Barbie Girl »", "« Gangnam Style »", "« Le Lion est mort ce soir »",
]]
MODIF_CHANT = [("", 0), ("à pleins poumons", 1), ("en remuant les fesses", 1), ("en version yaourt (paroles inventées)", 1),
               ("en entier et sans t'arrêter", 2), ("en faisant chanter au moins 5 personnes avec toi", 2),
               ("en rotant le refrain", 2)]
modele(420, lambda a, c, b: f"Chanter {a} {c} {b}", CHANSONS, MODIF_CHANT, LIEUX_PUBLICS)

# --- Danses gênantes -------------------------------------------------------
DANSES = [("le twerk", 2), ("la danse du ventre", 1), ("la Macarena", 0), ("le moonwalk", 0), ("la danse des canards", 0),
          ("la tecktonik", 1), ("un slow avec un balai", 1), ("le Gangnam Style", 0), ("une danse de stripteaseur… en restant habillé, en mimant juste des bras", 2),
          ("la danse du robot", 0), ("du breakdance raté (en te roulant par terre)", 2), ("la chenille, tout seul", 1),
          ("la danse de la victoire d'un footballeur", 0), ("le floss", 0)]
DANSES = [d for d in DANSES if "stripteaseur" not in d[0]]
LIEUX_DANSE = [("dans la cour", 1), ("dans la queue de la cantine", 2), ("devant le portail du lycée", 2),
               ("dans une rue commerçante", 2), ("devant le CDI", 2), ("au parc", 1), ("à l'arrêt de bus", 2),
               ("dans le couloir entre deux cours", 1), ("dans un supermarché", 2)]
MODIF_DANSE = [("pendant 30 secondes", 0), ("pendant une minute entière", 1), ("avec les autres joueurs", 0),
               ("en entraînant au moins 3 inconnus avec toi", 2)]
modele(320, lambda d, l, m: f"Danser {d} {l} {m}", DANSES, LIEUX_DANSE, MODIF_DANSE)

# --- Surnoms humiliants ----------------------------------------------------
SURNOMS = ["« le Puant »", "« Crotte de nez »", "« Pet foireux »", "« le Beauf »", "« Gros Bébé »", "« Caleçon sale »",
           "« Haleine de chacal »", "« Pied d'athlète »", "« Kevin du camping »", "« Roi des rots »", "« Patate molle »",
           "« Saucisse »"]
for s in SURNOMS:
    for qui, w in [("par les autres joueurs", 0), ("par 5 personnes", 1), ("par 10 personnes", 2)]:
        for d, wd in [("pendant une récré", 0), ("toute la journée", 1), ("toute la semaine", 3)]:
            ajouter(f"Te faire appeler {s} {qui} {d}, et répondre à chaque fois", niveau(1 + w + wd))

# --- Imitations ------------------------------------------------------------
IMITATIONS = [
    ("un bébé qui fait caca dans sa couche", 2), ("un vieux beauf qui regarde le foot", 1), ("un chien qui se lèche", 2),
    ("un influenceur qui fait un unboxing de chaussettes sales", 1), ("une vache qui accouche… non, une vache qui meugle très fort", 1),
    ("quelqu'un qui a mangé un piment trop fort", 1), ("un zombie qui a la gastro", 2), ("un chat qui recrache une boule de poils", 2),
    ("un pigeon qui se bat pour une frite", 1), ("un gorille qui découvre son reflet", 1), ("un mec bourré qui chante au karaoké", 1),
    ("un sumo qui se prépare au combat", 1), ("un T-Rex qui essaye de se gratter le dos", 1), ("un bébé qui fait un caprice", 2),
    ("une chèvre qui hurle", 1), ("un phoque qui applaudit", 1),
]
IMITATIONS = [(i.replace("une vache qui accouche… non, ", ""), w) for i, w in IMITATIONS]
CONTRAINTES = [("au milieu de la cour", 1), ("dans la queue de la cantine", 1), ("devant le portail du lycée", 1),
               ("dans le bus", 1), ("devant au moins 10 personnes", 2), ("dans une rue commerçante", 1),
               ("devant un groupe d'élèves que tu ne connais pas", 2), ("au parc devant les passants", 1),
               ("dans le hall du lycée", 1), ("devant une table de cantine", 2),
               ("pendant 30 secondes devant les autres joueurs", 0), ("dans un supermarché", 2)]
modele(320, lambda i, c: (f"Faire ta meilleure imitation d'{i} {c}" if i[0] in "aeiouéAEIOU" else f"Faire ta meilleure imitation de {i} {c}"),
       IMITATIONS, CONTRAINTES)

# --- Pubs absurdes ---------------------------------------------------------
PRODUITS = ["tes chaussettes sales « édition limitée »", "ton haleine en bouteille", "un parfum « Sueur de sport »",
            "tes crottes de nez de collection (imaginaires)", "un caleçon « déjà rodé »", "des pets en bocal",
            "l'eau de ta douche de ce matin", "un abonnement à tes rots quotidiens", "une mèche de tes cheveux gras",
            "un bout de ton ongle de pied (imaginaire)", "ta dignité, presque neuve", "un kebab entamé"]
for p in PRODUITS:
    de = "d'" if p[0] in "aeiouéu" else "de "
    for n, w in [(3, 1), (5, 2), (10, 3), (20, 5)]:
        for o, wo in [("au lycée", 0), ("dans la rue", 1)]:
            ajouter(f"Faire la promo {de}{p} auprès de {n} inconnus {o}, comme un vendeur de télé-achat (sans rien vendre pour de vrai)",
                    niveau(w + wo))

# --- Aveux publics ---------------------------------------------------------
AVEUX = [("ta plus grosse honte", 1), ("ton pire râteau", 1), ("la dernière fois que tu as fait pipi dans ton lit", 2),
         ("ta pire odeur corporelle", 1), ("ton crush de primaire", 1), ("la chose la plus dégueu que tu aies mangée", 0),
         ("le truc le plus gênant de ton historique de recherche", 2), ("la fois où tes parents t'ont grillé", 1),
         ("ta pire gastro", 1), ("ton pire caca de l'histoire", 2), ("la chanson nulle que tu écoutes en boucle en secret", 0),
         ("la fois où tu as pleuré pour un truc complètement con", 1)]
PUBLIC_AVEU = [("aux autres joueurs", 0), ("à une table de cantine", 2), ("à 3 élèves que tu ne connais pas", 2),
               ("debout sur un banc de la cour", 3), ("à un surveillant qui veut bien écouter", 2)]
for a, w in AVEUX:
    for p, wp in PUBLIC_AVEU:
        ajouter(f"Raconter {a} {p}, sans rien cacher", niveau(w + wp))

# --- Grosse finition : défi + lieu + répétition ----------------------------
BASES = [
    ("Faire un rot de l'alphabet", 2), ("Faire la danse de la diarrhée (en te tenant les fesses)", 2),
    ("Hurler « JE SUIS UN GROS PORC ! »", 2), ("Faire un caprice de bébé par terre", 2), ("Faire ton meilleur twerk", 2),
    ("Imiter quelqu'un qui pousse très fort aux toilettes", 2), ("Faire semblant de te gratter les fesses très fort", 1),
    ("Lécher ta main et te recoiffer avec", 1), ("Renifler ton aisselle et t'évanouir pour de faux", 1),
    ("Faire un discours de victoire comme si tu avais gagné le concours du plus gros pet", 2),
    ("Mimer une scène de ménage entre toi et ta chaussette", 1), ("Pleurer comme un bébé pendant 15 secondes", 2),
    ("Faire 10 pompes en criant « J'AI BESOIN D'AMOUR ! »", 2), ("Faire le cri du cochon égorgé… non, d'un cochon content", 1),
    ("Faire une révérence en lâchant un faux pet avec ta bouche", 1), ("Mimer quelqu'un qui marche sur une crotte et pète un câble", 1),
    ("Faire un air guitar sur « Highway to Hell » à genoux", 1), ("Faire la poule qui pond un œuf", 2),
    ("Annoncer ton propre nom comme un boxeur qui entre sur le ring, en te tenant les fesses", 2),
    ("Faire semblant de vomir dans ton sac (bruits compris)", 2), ("Faire un mime de toi en train de manger un kebab qui coule partout", 1),
    ("Faire le bruit d'un pet qui dure 10 secondes", 2),
]
BASES = [(b.replace("cochon égorgé… non, d'un ", ""), w) for b, w in BASES]
REPETE = [("une fois", 0), ("trois fois dans la journée", 1), ("une fois par jour pendant toute une semaine", 2)]
modele(OBJECTIF, lambda b, c, r: f"{b} {c}, {r}", BASES, CONTRAINTES, REPETE)

# --------------------------------------------------------------------------
# 3. Ramener à exactement 5000 (on garde tout ce qui a été écrit à la main)
# --------------------------------------------------------------------------
liste = [{"texte": t, "niveau": n} for t, n in GAGES.items()]
print("Avant ajustement :", len(liste))
if len(liste) > OBJECTIF:
    garde = [g for g in liste if g["texte"] in FIXES]
    reste = [g for g in liste if g["texte"] not in FIXES]
    R.shuffle(reste)
    liste = garde + reste[: OBJECTIF - len(garde)]
R.shuffle(liste)

c = Counter(g["niveau"] for g in liste)
print("Total :", len(liste), "| difficile :", c[1], "| super méga dur :", c[2], "| enfer :", c[3])

dossier = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
os.makedirs(dossier, exist_ok=True)
with open(os.path.join(dossier, "gages.json"), "w", encoding="utf-8") as f:
    json.dump(liste, f, ensure_ascii=False, indent=0)
