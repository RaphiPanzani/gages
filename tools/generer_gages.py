# -*- coding: utf-8 -*-
"""Génère data/gages.json : 5000 gages répartis en 3 niveaux.

Niveau 1 = Difficile (1 pt), 2 = Super méga dur (2 pts), 3 = Enfer sur terre (3 pts).
Une partie est écrite à la main, le reste vient de modèles dont chaque morceau
a un "poids" de difficulté : la somme des poids donne le niveau.

Règles de contenu : la honte est pour celui qui fait le gage, jamais pour les autres.
Pas de moquerie, pas de contact physique avec des inconnus, pas de vidéo d'inconnus,
rien d'illégal ni de dangereux, rien qui manque de respect aux profs.

Usage : python -I tools/generer_gages.py
"""
import itertools
import json
import os
import random

R = random.Random(2026)
GAGES = {}
OBJECTIF = 5000


def niveau(poids):
    return 1 if poids <= 2 else 2 if poids <= 4 else 3


def ajouter(texte, niv):
    t = " ".join(texte.split())
    t = t[0].upper() + t[1:]
    if t[-1] not in ".!?»)":
        t += "."
    if t not in GAGES:
        GAGES[t] = niv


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
    "Dire « Bon appétit à toutes et à tous ! » très fort en entrant dans la cantine",
    "Faire une révérence au prof en sortant de cours",
    "Répondre « Présent, mon capitaine ! » à l'appel",
    "Tenir la porte à 15 personnes d'affilée en annonçant « Je vous en prie, Votre Altesse »",
    "Applaudir tout seul quand la sonnerie de fin de cours retentit",
    "Porter des lunettes de soleil pendant toute une récré, même s'il pleut",
    "Faire toute la queue de la cantine en avançant à reculons",
    "Faire le tour de la cour en marchant sur la pointe des pieds",
    "Commencer chacune de tes phrases par « Mes chers compatriotes » pendant une récré",
    "Remercier le chauffeur du bus comme s'il venait de te sauver la vie",
    "Faire signer ton cahier par 5 élèves d'autres classes « pour ta collection d'autographes »",
    "Dire « Santé ! » en levant un verre imaginaire chaque fois que quelqu'un éternue pendant une journée",
    "Écrire la date en chiffres romains en haut de toutes tes copies de la semaine",
    "Défier un élève que tu ne connais pas à pierre-feuille-ciseaux",
    "Faire un check compliqué de 5 étapes avec un des autres joueurs au milieu du couloir",
    "Demander au CDI un livre pour « apprendre à parler aux pigeons »",
    "Dire au prof en sortant : « Merci pour ce cours passionnant, je ne l'oublierai jamais »",
    "Porter tes chaussettes par-dessus ton pantalon pendant une matinée",
    "Faire un petit pas de danse à chaque fois que tu passes une porte pendant une récré",
    "Lever la main pour poser une vraie question dans chaque cours de la journée",
    "Demander à la boulangerie : « Vous auriez une baguette bien cuite, mais pas trop, mais un peu quand même ? »",
    "Saluer le personnel de la cantine par son prénom (et donc l'apprendre avant)",
    "Raconter une blague à quelqu'un qui ne fait pas partie de ton groupe d'amis",
    "Marcher comme un pingouin du portail jusqu'à l'entrée du bâtiment",
    "Prendre ton plateau à la cantine en disant « Merci chef ! » avec un salut militaire",
    "Écrire « Je suis une légende » en grand sur ta trousse et la laisser bien visible toute la journée",
    "Manger ton dessert en premier à la cantine en annonçant « Je vis dangereusement »",
    "Présenter ta trousse à ta table comme si c'était une œuvre d'art exposée au Louvre",
    "Faire 20 squats dans la cour pendant la récré",
    "Dire « Excellent choix » à chaque personne devant toi dans la queue de la cantine",
    "Te balader toute une récré avec une plante verte, comme si c'était ton chien",
    "Parler uniquement en chuchotant pendant toute une récré",
    "Serrer la main de chacun de tes potes en leur disant « Enchanté, je suis nouveau » le matin",
    "Faire le commentaire en direct d'une partie de foot de la cour, à voix haute, pendant 2 minutes",
    "Demander à un surveillant : « Quel est votre plus grand rêve ? » et écouter vraiment la réponse",
    "Mettre ton sac à dos sur le ventre toute la journée",
    "Poser ta candidature à voix haute pour être délégué de la cantine auprès de ta table",
    "Remplacer tous les « oui » par « affirmatif » et tous les « non » par « négatif » pendant une journée",
    "Faire un compliment sincère à un élève que tu ne connais pas",
    "Faire une haie d'honneur avec les autres joueurs, en applaudissant, pour quelqu'un qui sort de cours",
    "Prendre une pose de statue dans la cour et ne pas bouger pendant 2 minutes",
    "Demander à un prof quel genre d'élève il était au lycée",
    "Ne répondre qu'avec des répliques de films pendant toute une récré",
    "Commander à la boulangerie en finissant chaque phrase par « s'il vous plaît, merci, bonne journée »",
    "Demander à un inconnu dans la rue : « Excusez-moi, on est bien en 2026 ? »",
    "Manger ton repas de cantine avec une cuillère à café uniquement",
    "Faire 10 pompes devant la cantine",
    "Proposer au prof de distribuer les copies en annonçant chaque nom comme à une remise de diplômes",
    "Garder un post-it « Câlins gratuits (en paroles) » collé dans ton dos toute la matinée",
    "Écrire un poème de 4 vers sur la cantine et le lire à ta table",
]

SUPER_DUR = [
    "Faire un discours de remerciement d'une minute à ta table de cantine, comme si tu recevais un Oscar",
    "Lancer une ola à la cantine et faire participer au moins 10 personnes",
    "Chanter « Joyeux anniversaire » à un des autres joueurs devant toute une table de cantine (même si ce n'est pas son anniversaire)",
    "Demander à un prof s'il accepte de faire un selfie avec toi « pour ta collection de profs légendaires »",
    "Venir au lycée en chemise, cravate et chaussures de ville toute une journée, et dire à qui le demande que tu as « un rendez-vous d'affaires »",
    "Interviewer 5 élèves inconnus sur « le meilleur plat de la cantine » avec un micro imaginaire",
    "Manger à une table d'élèves que tu ne connais pas et participer à leur conversation",
    "Te porter volontaire pour lire à voix haute dans un cours",
    "Faire une chorégraphie de 30 secondes dans la cour avec les autres joueurs devant au moins 15 personnes",
    "Demander au CPE, très sérieusement, s'il est possible de créer un club d'observation des nuages",
    "Faire la queue de la cantine avec une couronne en carton sur la tête et te faire appeler « Majesté »",
    "Demander à 10 inconnus dans la rue de te taper dans la main",
    "Dans un supermarché, demander à un employé où se trouve le rayon « bonne humeur »",
    "Te présenter à la caisse d'un supermarché avec un seul article et dire : « Ce sera tout pour aujourd'hui, j'ai fait des folies »",
    "Annoncer debout à la cantine : « Mesdames et messieurs, le dessert d'aujourd'hui est exceptionnel »",
    "Demander à un prof de te recommander un livre, puis le lire et lui en parler la semaine suivante",
    "Passer toute une journée à parler à la troisième personne (« Raphaël a faim »)",
    "Faire rire un surveillant connu pour être sérieux",
    "Porter un déguisement complet toute une journée (si le règlement le permet)",
    "Aller voir un groupe d'élèves de terminale et leur demander conseil pour « survivre au lycée »",
    "Faire une déclaration d'amour à la cantine devant ta table… à ton plat de frites",
    "Faire la visite guidée du lycée à un des autres joueurs, comme un guide de musée, devant les gens",
    "Passer une récré entière à ne parler qu'en anglais avec un accent de lord britannique",
    "Demander à la boulangerie s'ils proposent une carte de fidélité pour « client exceptionnel comme toi »",
    "Danser 30 secondes devant le portail du lycée à la sortie des cours",
    "Faire un exposé improvisé de 2 minutes, dans la cour, sur un sujet choisi par les autres",
    "Participer à l'oral au moins une fois dans chaque cours de la journée",
    "Ramener des croissants pour ta classe et faire une petite annonce avant de les distribuer",
    "Faire le serveur à ta table de cantine pendant tout le repas, serviette sur le bras",
    "Demander à un surveillant de chronométrer ton tour de cour en courant",
    "Faire un concours de grimaces avec un inconnu (qui accepte) dans la cour",
    "Rendre un devoir avec un petit dessin de toi en super-héros dans un coin",
    "Organiser un tournoi de pierre-feuille-ciseaux avec au moins 8 élèves dans la cour",
    "Faire signer une « pétition pour plus de frites à la cantine » par 20 personnes",
    "Demander au personnel de la cantine la recette du plat du jour, en prenant des notes",
    "Demander poliment à un prof de t'apprendre un truc qui n'a rien à voir avec sa matière",
    "Venir avec un parapluie et le garder ouvert pendant toute la récré, même sous le soleil",
    "Dans le bus, annoncer chaque arrêt à voix haute comme un pilote d'avion (sans gêner le chauffeur)",
    "Faire la queue à la boulangerie en tenant une pancarte « Je cherche la meilleure baguette du monde »",
    "Demander à un inconnu de te prendre en photo en train de faire une pose de super-héros",
]

ENFER = [
    "Chanter une chanson entière, debout, au milieu de la cour pendant la récré",
    "Venir au lycée en costume complet de super-héros toute une journée (si le règlement le permet)",
    "Faire un discours de 2 minutes debout sur une chaise à la cantine, avec l'accord des surveillants",
    "Demander à un prof l'autorisation de faire une annonce de 30 secondes à toute la classe, et faire cette annonce avec un ton de président de la République",
    "Faire un flash mob dans la cour avec au moins 10 personnes que tu as recrutées toi-même",
    "Proposer au prof d'EPS un duel (sprint, panier ou jongles) devant toute la classe",
    "Chanter « Joyeux anniversaire » au personnel de la cantine avec au moins 15 personnes",
    "Porter un t-shirt « Demandez-moi pourquoi je porte ce t-shirt » toute une journée et répondre à chaque fois par une histoire différente",
    "Passer une journée entière à parler comme un chevalier du Moyen Âge, même quand un prof t'interroge",
    "Faire un spectacle de 3 minutes (blagues, magie ou chant) devant au moins 20 élèves",
    "Faire danser un surveillant avec vous",
    "Te faire appeler « Monsieur le Président » ou « Madame la Présidente » par toute ta classe pendant une journée entière",
    "Demander à faire une photo avec le proviseur ou la proviseure, poliment, et la montrer aux autres",
    "Dans la rue, faire une interview de 5 inconnus pour ta « chaîne fictive de reportages », micro imaginaire en main",
    "Venir toute une semaine avec une tenue choisie par les autres joueurs (dans les limites du règlement)",
    "Faire une déclaration solennelle d'une minute devant la grille du lycée à la sortie, sur l'importance de bien dormir",
    "Faire chanter à toute une table de cantine une chanson que tu as écrite sur le plat du jour",
    "Réciter une poésie entière, avec le ton et les gestes, au milieu de la cour",
    "Organiser une vraie course en sac (ou en sautant à pieds joints) avec au moins 6 élèves dans la cour",
    "Faire une demande en « amitié éternelle », un genou à terre, avec une fleur, à un des autres joueurs au milieu de la cour",
    "Te présenter à toute une classe qui n'est pas la tienne (avec l'accord du prof) en disant que tu es « le nouveau délégué de la bonne humeur »",
    "Demander au prof la permission de faire le cours pendant 5 minutes sur un sujet de ta matière préférée, et le faire",
    "Passer une journée entière sans dire un seul mot : tu ne communiques que par mimes et dessins",
    "Faire une vente aux enchères fictive de ta trousse dans la cour, avec un marteau imaginaire, devant au moins 15 personnes",
    "Faire 50 pompes au milieu de la cour, en plusieurs fois si besoin, avec un des autres qui compte à voix haute",
    "Chanter dans la rue pendant 2 minutes avec un chapeau posé par terre (et rendre l'argent à qui en donne, ou le donner à une association)",
]

for t in DIFFICILE:
    ajouter(t, 1)
for t in SUPER_DUR:
    ajouter(t, 2)
for t in ENFER:
    ajouter(t, 3)

# --------------------------------------------------------------------------
# 2. Modèles
# --------------------------------------------------------------------------

# --- Chanter ---------------------------------------------------------------
CHANSONS = [(c, 0) for c in [
    "« Joyeux anniversaire »", "« Au clair de la lune »", "« Frère Jacques »",
    "le refrain de « Bohemian Rhapsody »", "« Libérée, délivrée »", "« We Will Rock You »",
    "le générique de Pokémon", "« Les Champs-Élysées »", "« Alors on danse »",
    "« Ah ! les crocodiles »", "« Petit papa Noël »", "le refrain de « Don't Stop Me Now »",
    "« Il était un petit navire »", "« La Danse des canards »", "« Aux Champs-Élysées » en version opéra",
    "le refrain de « Bella ciao »", "« Une souris verte »", "« Vive le vent »",
    "le générique de Bob l'éponge", "« Happy » de Pharrell Williams",
]]
LIEUX_CHANT = [
    ("dans le couloir", 1), ("dans la queue de la cantine", 2), ("au milieu de la cour", 2),
    ("dans le bus", 2), ("à la boulangerie en attendant ton tour", 2),
    ("devant le portail du lycée à la sortie", 2), ("dans la cage d'escalier", 1),
    ("dans une rue commerçante", 2), ("dans le hall du lycée", 2),
]
MODIF_CHANT = [
    ("", 0), ("à pleins poumons", 1), ("avec une chorégraphie", 1),
    ("en version opéra", 1), ("en faisant chanter au moins 5 personnes avec toi", 2),
    ("en entier et sans t'arrêter", 2),
]
modele(420, lambda a, b, c: f"Chanter {a} {c} {b}", CHANSONS, LIEUX_CHANT, MODIF_CHANT)

# --- Inconnus au lycée -----------------------------------------------------
ELEVES = [
    ("un élève que tu ne connais pas", 1), ("un élève de seconde que tu ne connais pas", 1),
    ("un élève de terminale que tu ne connais pas", 2), ("un groupe de 4 élèves que tu ne connais pas", 2),
    ("un élève d'une autre classe, au hasard dans la cour", 1),
]
ACTIONS_ELEVE = [
    ("et lui demander : « Tu crois aux extraterrestres ? »", 0),
    ("et lui demander de noter ta coupe de cheveux sur 10", 0),
    ("et lui demander son autographe", 0),
    ("et lui demander de te raconter sa meilleure blague", 0),
    ("et lui proposer un duel de pierre-feuille-ciseaux en 3 manches", 0),
    ("et lui faire un compliment sincère sur son style", 0),
    ("et lui demander de deviner ton prénom en 3 essais", 0),
    ("et lui demander : « Pain au chocolat ou chocolatine ? Ta réponse va changer ma vie »", 1),
    ("et lui expliquer pendant une minute, très sérieusement, pourquoi les pigeons sont des espions", 2),
    ("et lui demander de t'apprendre une danse", 2),
    ("et lui faire passer un faux entretien d'embauche pour devenir ton ami", 2),
    ("et lui présenter ton stylo comme ton meilleur ami", 1),
    ("et lui demander quel super-pouvoir il ou elle choisirait", 0),
    ("et lui demander de te donner un conseil de vie", 0),
    ("et lui annoncer très sérieusement que tu viens du futur pour le ou la prévenir de ne pas manger les épinards de jeudi", 2),
    ("et lui demander de juger ton imitation de dauphin", 2),
    ("et lui demander : « Est-ce qu'un hot-dog est un sandwich ? » puis débattre 1 minute", 1),
    ("et lui proposer d'échanger ton stylo contre une idée géniale", 1),
    ("et lui faire une démonstration de ta meilleure pose de mannequin", 2),
    ("et lui demander de te donner un surnom de super-héros", 1),
    ("et lui demander : « Si tu étais un plat de la cantine, tu serais lequel ? »", 0),
    ("et lui demander de t'aider à trouver un nom pour ton futur groupe de rock", 1),
    ("et lui demander d'évaluer ta poignée de main sur 10", 1),
    ("et lui raconter, avec beaucoup d'émotion, le dernier rêve que tu as fait", 2),
    ("et lui demander de te conseiller une série", 0),
    ("et lui demander : « Tu penses que je ferais un bon président ? »", 1),
    ("et lui faire une démonstration de ton meilleur cri d'animal", 3),
    ("et lui demander de deviner ta chanson préférée en 3 essais", 0),
    ("et lui proposer un concours de regard : le premier qui cligne des yeux a perdu", 1),
    ("et lui demander de te dessiner un mouton sur ta main", 1),
    ("et lui présenter ton cartable comme ton associé dans une entreprise de chaussettes", 2),
    ("et lui demander quel animal tu serais, d'après lui ou elle", 1),
]
modele(520, lambda a, b: f"Aller voir {a} {b}", ELEVES, ACTIONS_ELEVE)

# --- Inconnus dehors -------------------------------------------------------
LIEUX_DEHORS = [
    ("À la boulangerie,", 1), ("À la caisse d'un supermarché,", 1), ("Dans un fast-food,", 1),
    ("Dans une rue commerçante,", 1), ("Au parc,", 1), ("À la gare,", 2),
    ("Dans un magasin de vêtements,", 1), ("À l'arrêt de bus,", 1),
    ("Au marché,", 1), ("Dans une librairie,", 1), ("Dans un magasin de sport,", 1),
    ("Devant le cinéma,", 1),
]
ACTIONS_DEHORS = [
    ("demander à un inconnu le chemin pour aller sur la Lune", 1),
    ("demander à un inconnu : « Quel est le meilleur conseil qu'on vous ait donné ? »", 1),
    ("demander à un inconnu de te noter ta façon de marcher sur 10 (et marcher devant lui)", 2),
    ("demander à un inconnu s'il connaît une bonne blague", 1),
    ("souhaiter une excellente journée à 10 personnes différentes", 1),
    ("demander à un inconnu de te prendre en photo en pleine pose de mannequin", 2),
    ("faire ta commande ou ta demande uniquement en rimes", 2),
    ("parler comme un robot pendant tout ton passage", 2),
    ("parler comme un chevalier du Moyen Âge pendant tout ton passage", 2),
    ("demander à un inconnu de choisir le prochain gage d'un des autres joueurs", 2),
    ("demander à un inconnu : « Chat ou chien ? Je dois prendre une décision importante »", 1),
    ("demander à un inconnu de t'apprendre un mot dans une autre langue", 1),
    ("faire un compliment sincère à 5 inconnus", 2),
    ("demander à un inconnu s'il préfère les ronds-points ou les feux rouges, et pourquoi", 1),
    ("chanter le refrain d'une chanson à voix haute pendant 20 secondes", 3),
    ("annoncer à voix haute « Je suis le client numéro un million ! » puis repartir comme si de rien n'était", 3),
    ("demander à un inconnu de deviner ton métier dans 20 ans", 1),
    ("demander à un inconnu de te raconter le meilleur repas de sa vie", 1),
    ("demander à un vendeur de te conseiller « le meilleur produit pour devenir une légende »", 1),
    ("demander à un inconnu de choisir entre deux surnoms pour toi", 1),
    ("faire une petite révérence à chaque personne qui te laisse passer", 1),
    ("demander à un inconnu : « Quel est votre super-pouvoir secret ? »", 1),
    ("demander à 3 inconnus de te dire leur mot préféré de la langue française", 2),
    ("demander à un inconnu de te donner une note sur ton sourire", 1),
    ("présenter un des autres joueurs à un inconnu comme « un champion du monde de billes »", 2),
    ("faire un discours de 20 secondes pour remercier tout le monde d'être là", 3),
    ("demander à un inconnu de deviner ce que tu as mangé ce midi", 1),
    ("demander à un inconnu de t'apprendre sa blague préférée, puis la raconter au suivant", 2),
    ("lancer une partie de pierre-feuille-ciseaux avec un inconnu qui accepte", 1),
    ("demander à un inconnu le meilleur endroit de la ville pour manger une crêpe", 0),
]
modele(520, lambda a, b: f"{a} {b}", LIEUX_DEHORS, ACTIONS_DEHORS)

# --- Commander avec un style -----------------------------------------------
COMMANDES = [
    ("Commander ta baguette à la boulangerie", 1), ("Commander ton repas au fast-food", 1),
    ("Demander ton ticket de bus", 1), ("Payer à la caisse du supermarché", 1),
    ("Commander ton plat à la cantine", 0), ("Commander un croissant", 1),
    ("Demander ton chemin à un passant", 1),
]
STYLES = [
    ("avec la voix d'un présentateur du JT", 1), ("en chuchotant comme un espion", 1),
    ("comme un chevalier du Moyen Âge", 1), ("en rimes", 2), ("comme un robot", 1),
    ("en chantant ta phrase comme à l'opéra", 3), ("comme un commentateur sportif surexcité", 2),
    ("comme un pirate", 1), ("en parlant au ralenti", 2), ("comme un coach de motivation", 2),
    ("comme si c'était la décision la plus importante de ta vie", 1),
    ("en faisant une révérence à la fin", 1), ("comme un agent secret en mission", 1),
    ("avec la voix la plus grave possible", 1), ("comme un poète romantique", 2),
]
modele(230, lambda a, b: f"{a} {b}", COMMANDES, STYLES)

# --- Profs -----------------------------------------------------------------
QUESTIONS_PROF = [
    ("« Vous étiez comment au lycée ? »", 0), ("« Vous avez un talent caché ? »", 0),
    ("« Quel est votre film préféré ? »", 0), ("« Si vous étiez un légume, vous seriez lequel ? »", 1),
    ("« Pourquoi vous avez choisi ce métier ? »", 0), ("« C'est quoi le meilleur conseil que vous pourriez me donner ? »", 0),
    ("« Quelle musique vous écoutez en corrigeant les copies ? »", 1), ("« Vous préférez les chats ou les chiens ? »", 0),
    ("« Vous avez déjà eu une colle quand vous étiez élève ? »", 1), ("« Quel super-pouvoir vous choisiriez ? »", 1),
    ("« Si vous ne faisiez pas ce métier, vous feriez quoi ? »", 0), ("« Vous pouvez me recommander un livre ? »", 0),
    ("« Quelle est la question la plus bizarre qu'un élève vous ait posée ? »", 1),
    ("« Pain au chocolat ou chocolatine ? »", 1), ("« Vous avez un plat préféré à la cantine ? »", 0),
    ("« Quel est le meilleur souvenir de votre carrière ? »", 0),
    ("« Si votre matière était un animal, ce serait lequel ? »", 1),
    ("« Vous accepteriez de me noter ma poignée de main sur 10 ? »", 2),
    ("« Quel est le livre qui vous a le plus marqué ? »", 0),
    ("« Vous avez un conseil pour réussir le bac ? »", 0),
    ("« Quelle est votre chanson préférée de tous les temps ? »", 0),
    ("« Vous avez déjà rencontré quelqu'un de célèbre ? »", 0),
    ("« Quelle est la meilleure excuse qu'un élève vous ait donnée ? »", 1),
    ("« Vous feriez quoi si vous gagniez au loto ? »", 1),
    ("« C'est quoi votre plat préféré du monde entier ? »", 0),
    ("« Vous avez un animal de compagnie ? Il s'appelle comment ? »", 0),
    ("« Si vous deviez vivre dans un film, ce serait lequel ? »", 1),
    ("« Vous étiez au premier rang ou au fond de la classe ? »", 0),
    ("« Quel est le pays que vous rêvez de visiter ? »", 0),
    ("« Vous accepteriez de m'apprendre votre signature, pour mon entraînement de ministre ? »", 2),
]
MOMENTS_PROF = [
    ("à ton prof, à la fin du cours", 1), ("à un prof que tu n'as pas en cours, dans le couloir", 2),
    ("à ton prof, en levant la main au moment des questions, devant toute la classe", 3),
    ("à un surveillant", 1), ("au CPE, en passant à son bureau", 2),
    ("au prof d'EPS, pendant l'échauffement", 2), ("à la documentaliste ou au documentaliste du CDI", 1),
    ("à ton prof principal, avec une voix de journaliste", 2),
]
modele(330, lambda a, b: f"Demander {b} : {a}", QUESTIONS_PROF, MOMENTS_PROF)

PHRASES_PROF = [
    ("« Merci pour ce cours, c'était un chef-d'œuvre »", 1),
    ("« Votre cours m'a donné envie de faire ce métier »", 1),
    ("« Je vais raconter ce cours à mes petits-enfants »", 1),
    ("« Bonne journée, et que la force soit avec vous »", 1),
    ("« Merci, Maestro »", 1), ("« Je vous souhaite une soirée aussi belle que ce cours »", 1),
    ("« Je crois que c'était le meilleur cours de ma vie »", 1),
]
MOMENTS_PHRASE = [
    ("en sortant de cours, avec une poignée de main", 1),
    ("en sortant de cours, avec une petite révérence", 1),
    ("en sortant de cours, devant toute la classe", 2),
    ("à chacun de tes profs de la journée", 3),
    ("en sortant de cours, sans rire", 1),
]
modele(35, lambda a, b: f"Dire {a} à un prof {b}", PHRASES_PROF, MOMENTS_PHRASE)

# --- Tenues ----------------------------------------------------------------
TENUES = [
    ("avec un nœud papillon", 1), ("en costume ou tailleur complet", 2), ("avec une cape", 2),
    ("avec un chapeau de cow-boy", 2), ("avec une couronne en carton", 2),
    ("avec des chaussettes par-dessus ton pantalon", 1), ("avec un pull de Noël", 1),
    ("avec des lunettes de soleil sur la tête", 0), ("avec une écharpe de « Miss ou Mister Lycée » faite maison", 3),
    ("avec un t-shirt écrit à la main « J'adore la cantine »", 2), ("avec un bob de pêcheur", 1),
    ("avec une chemise hawaïenne", 1), ("avec deux chaussures différentes", 1),
    ("avec une fausse moustache", 2), ("avec un serre-tête à oreilles de chat", 2),
    ("habillé tout en jaune", 1), ("avec un t-shirt écrit à la main « Posez-moi une question sur les dauphins »", 3),
    ("avec un casque de chantier (en plastique)", 2), ("avec un tutu par-dessus ton pantalon", 3),
    ("en tenue de sport des années 80 (bandeau compris)", 2),
    ("avec un chapeau de magicien", 2), ("avec un béret et une baguette sous le bras", 2),
    ("avec une cravate dessinée sur ton t-shirt", 2), ("avec des chaussettes à orteils bien visibles", 1),
    ("avec un badge « Élève de l'année » fait maison", 1), ("avec une perruque", 3),
    ("avec une salopette", 1), ("avec un nœud dans les cheveux énorme", 2),
    ("avec un tablier de cuisine", 2), ("en tenue de randonneur (sac, bâton et chapeau)", 2),
]
DUREES_TENUE = [
    ("pendant une matinée", 0), ("toute la journée", 1), ("pendant 2 jours d'affilée", 2),
    ("toute la semaine", 3),
]
modele(240, lambda a, b: f"Venir au lycée {a} {b} (si le règlement le permet)", TENUES, DUREES_TENUE)

# --- Parler d'une façon bizarre --------------------------------------------
FACONS = [
    ("comme un robot", 1), ("uniquement en rimes", 2), ("à la troisième personne", 1),
    ("comme un présentateur du JT", 1), ("comme un chevalier du Moyen Âge", 1),
    ("comme un commentateur sportif", 1), ("uniquement en chuchotant", 1),
    ("uniquement avec des questions", 2), ("comme un pirate", 1),
    ("comme un coach de motivation", 1), ("comme un narrateur de documentaire animalier", 1),
    ("comme un vieux sage", 1), ("en finissant chaque phrase par « et c'est ça la vie »", 1),
    ("en vouvoyant tout le monde, même tes potes", 1), ("en commençant chaque phrase par « Mesdames et messieurs »", 1),
    ("comme un agent secret", 1), ("en ajoutant « mon cher » à la fin de chaque phrase", 1),
    ("comme un vendeur de télé-achat", 2), ("en chantant tout ce que tu dis", 3),
    ("comme un majordome anglais", 1),
    ("comme un GPS (« Dans 10 mètres, tournez à gauche »)", 1), ("comme un journaliste en direct", 1),
    ("en ajoutant « selon la légende » au début de chaque phrase", 1), ("comme un sportif après un match", 1),
    ("comme un professeur très savant", 1), ("comme un cowboy du Far West", 1),
    ("avec une voix de dessin animé", 2), ("comme un astronaute qui parle à la Terre", 1),
    ("comme un prince ou une princesse de conte de fées", 2), ("en ne disant que des mots de trois syllabes ou plus", 2),
]
DUREES_PARLER = [
    ("pendant une récré", 0), ("pendant tout le repas de la cantine", 1),
    ("pendant tout un trajet de bus", 1),
    ("pendant une demi-journée", 2), ("toute une journée, même quand un prof t'interroge", 4),
]
modele(200, lambda a, b: f"Parler {a} {b}", FACONS, DUREES_PARLER)

# --- Sport en public -------------------------------------------------------
EXOS = [
    ("pompes", {10: 0, 25: 1, 50: 2}), ("squats", {20: 0, 50: 1, 100: 2}),
    ("jumping jacks", {20: 0, 50: 1, 100: 2}), ("burpees", {10: 1, 20: 2, 30: 3}),
    ("fentes", {20: 0, 40: 1, 80: 2}), ("sauts sur place en criant « Énergie ! »", {10: 1, 20: 2, 40: 3}),
]
LIEUX_SPORT = [
    ("au milieu de la cour", 1), ("devant la cantine", 2), ("dans le hall du lycée", 2),
    ("devant le portail à la sortie", 2), ("devant le CDI", 2), ("dans un parc, devant les passants", 1),
]
for exo, nombres in EXOS:
    for n, w in nombres.items():
        for lieu, wl in LIEUX_SPORT:
            ajouter(f"Faire {n} {exo} {lieu}", niveau(w + wl))

# --- Cantine ---------------------------------------------------------------
CANTINE = [
    ("faire un discours de 30 secondes pour remercier le plat du jour", 2),
    ("goûter ton plat en faisant la critique gastronomique à voix haute", 1),
    ("manger tout ton repas avec ta main non dominante", 0),
    ("porter un toast debout avec ton verre d'eau", 2),
    ("traverser la salle avec ton plateau comme un serveur de grand restaurant", 2),
    ("manger ton repas avec des baguettes ramenées de chez toi", 1),
    ("remercier le personnel en applaudissant en partant", 2),
    ("demander au personnel : « Qu'est-ce que le chef nous recommande aujourd'hui ? »", 1),
    ("décrire ton plat à ta table comme un commentateur de match", 1),
    ("faire semblant d'être un critique très sévère et prendre des notes sur chaque bouchée", 1),
    ("manger ton dessert avec une fourchette et ton entrée avec une cuillère", 0),
    ("faire un tour de table pour demander à chacun sa note du repas sur 20", 2),
    ("annoncer le menu du jour debout, comme un majordome", 3),
    ("faire une minute de silence en hommage à la frite tombée par terre", 2),
    ("lancer un « Joyeux non-anniversaire » chanté à ta table", 2),
]
EN_PLUS = [
    ("", 0), ("devant une table d'élèves que tu ne connais pas", 2),
    ("sans rire une seule fois", 1), ("avec une serviette nouée autour du cou comme un bavoir", 1),
]
modele(55, lambda a, b: f"À la cantine, {a} {b}", CANTINE, EN_PLUS)

# --- Discours sur un sujet absurde -----------------------------------------
SUJETS = [
    "l'importance des chaussettes", "pourquoi les pigeons méritent le respect", "les ronds-points",
    "le ketchup", "la vie secrète des escargots", "pourquoi la pizza à l'ananas divise le monde",
    "l'histoire de la gomme", "les dangers des lundis", "la beauté des nuages",
    "pourquoi les chats dominent Internet", "la meilleure façon de beurrer une tartine",
    "l'avenir des trottinettes", "le mystère des chaussettes qui disparaissent dans la machine",
    "pourquoi il faudrait une récré de deux heures", "les cuillères en plastique",
    "le génie incompris des ornithorynques", "la place de la raclette dans l'histoire de France",
    "pourquoi les escaliers sont une invention géniale", "les bienfaits de la sieste",
    "la guerre éternelle entre pain au chocolat et chocolatine", "le parapluie, cet ami fidèle",
    "pourquoi les dinosaures auraient été de bons profs", "le trombone de bureau",
    "la meilleure façon de manger une banane", "le rôle des moustiques dans l'univers",
    "pourquoi les lundis devraient être interdits", "les pâtes au beurre, plat national",
    "l'art de faire la queue", "la licorne, animal sous-estimé", "les secrets du gratin dauphinois",
]
FORMATS = [("un discours passionné de 30 secondes", 0), ("un discours passionné d'une minute", 1),
           ("une conférence de 2 minutes avec un tableau imaginaire", 2)]
PUBLICS = [
    ("devant les autres joueurs, dans la cour", 0), ("devant au moins 5 élèves que tu ne connais pas", 2),
    ("devant toute une table de cantine", 2), ("debout sur un banc de la cour", 3),
    ("devant ta classe avant le début du cours (avec l'accord du prof)", 4),
]
modele(420, lambda s, f, p: f"Faire {f} sur {s}, {p}", [(s, 1) for s in SUJETS], FORMATS, PUBLICS)

# --- Sondages --------------------------------------------------------------
SONDAGES = [
    "Pain au chocolat ou chocolatine ?", "Est-ce qu'un hot-dog est un sandwich ?",
    "Tu préfères affronter un cheval de la taille d'un canard ou 100 canards de la taille d'un cheval ?",
    "Les pigeons, amis ou ennemis ?", "Pizza à l'ananas : oui ou non ?",
    "Si tu étais un fromage, tu serais lequel ?", "Quel est le meilleur jour de la semaine ?",
    "Céréales avant le lait ou lait avant les céréales ?", "Tu choisirais voler ou être invisible ?",
    "Quel animal ferait le meilleur prof ?", "Les chaussettes avec des sandales, crime ou génie ?",
    "Quelle est la meilleure sauce du monde ?", "Tu préfères la mer ou la montagne ?",
    "Quel est le pire légume ?", "Plutôt dinosaure ou robot géant ?",
    "Tu mets du ketchup sur les pâtes ?", "Quelle chanson tu chanterais au karaoké ?",
    "C'est quoi la meilleure récré : celle du matin ou celle de l'après-midi ?",
    "Tu dirais quoi si tu rencontrais un extraterrestre ?", "Quel super-pouvoir tu choisirais ?",
    "Le meilleur dessert de la cantine, c'est quoi ?", "Une licorne existe-t-elle quelque part ?",
    "Si tu gagnais un million, tu achèterais quoi en premier ?", "Tu préfères l'été ou l'hiver ?",
    "Quel est le meilleur dessin animé de tous les temps ?", "Plutôt chat ou chien ?",
    "Tu sauverais quoi en premier : ton téléphone ou ton goûter ?",
    "Combien de pingouins faudrait-il pour remplir la cour ?",
    "Quel est le meilleur parfum de glace ?", "Tu préfères parler aux animaux ou parler toutes les langues ?",
    "Frites ou purée ?", "Quel métier tu ferais si l'argent n'existait pas ?",
    "Quelle est la meilleure invention de l'histoire ?", "Tu préfères vivre sans musique ou sans fromage ?",
    "Le lundi devrait-il être interdit ?", "Quel est l'animal le plus drôle ?",
    "Tu mangerais un insecte pour 10 euros ?", "Quel est le meilleur goûter de l'enfance ?",
    "Tu préfères pouvoir respirer sous l'eau ou ne jamais dormir ?", "Quelle couleur a le son d'une trompette ?",
    "Tu voyagerais dans le passé ou dans le futur ?", "Les céréales, c'est une soupe ?",
    "Quel est le meilleur prénom pour un hamster ?", "Tu préfères les escargots ou les huîtres ?",
    "Qui gagnerait un combat : un ours ou un gorille ?", "Quel est le pire jour de l'année ?",
    "Tu préfères avoir un dragon ou une licorne ?", "Combien de temps tu survivrais sans téléphone ?",
]
NOMBRES = [("5", 0), ("10", 1), ("20", 2), ("40", 3)]
OU = [("au lycée", 1), ("dans la rue", 2)]
modele(560, lambda q, n, o: f"Faire un sondage auprès de {n} inconnus {o}, carnet à la main : « {q} »",
       [(q, 0) for q in SONDAGES], NOMBRES, OU)

# --- Marcher comme... ------------------------------------------------------
DEMARCHES = [
    ("un pingouin", 1), ("un crabe", 1), ("un gorille", 2), ("un mannequin de défilé", 1),
    ("un robot", 1), ("un zombie", 2), ("un cow-boy", 1), ("un ninja", 1),
    ("un astronaute sur la Lune", 2), ("un pharaon égyptien", 2), ("une poule", 2),
    ("un super-héros qui vole", 2), ("au ralenti comme dans un film", 1), ("un garde royal anglais", 1),
    ("un dinosaure", 2),
]
TRAJETS = [
    ("dans le couloir", 0), ("à travers toute la cour", 1), ("du portail jusqu'à ta salle de cours", 1),
    ("dans la rue sur 100 mètres", 1), ("dans tout un rayon de supermarché", 1),
    ("jusqu'à la cantine", 1),
]
BRUITS = [("", 0), ("en faisant les bruitages", 1), ("en gardant un visage très sérieux", 0)]
modele(260, lambda a, b, c: f"Marcher comme {a} {b} {c}".replace("comme au ralenti", "au ralenti"),
       DEMARCHES, TRAJETS, BRUITS)

# --- Compliments -----------------------------------------------------------
for n, w in [(5, 1), (10, 2), (20, 3), (30, 4)]:
    for ou, wo in [("au lycée", 0), ("dans la rue", 1), ("parmi les élèves de terminale", 1),
                   ("parmi le personnel du lycée", 1), ("dans les commerces de ton quartier", 1)]:
        ajouter(f"Faire un compliment sincère à {n} personnes différentes {ou} dans la même journée",
                niveau(w + wo))

# --- Objet de compagnie ----------------------------------------------------
OBJETS = [
    ("une plante en pot", 1), ("une banane", 1), ("un caillou aux yeux dessinés", 1),
    ("une peluche", 2), ("un ballon de baudruche", 1), ("une baguette de pain", 1),
    ("une poupée ou figurine", 2), ("une boîte en carton", 1), ("un ananas", 2),
    ("une chaussure", 2),
]
ROLES = [
    ("ton animal de compagnie", 0), ("ton conseiller personnel, à qui tu demandes son avis", 1),
    ("ton petit frère", 0), ("ton garde du corps", 0), ("ton meilleur ami", 0),
    ("ton avocat, qui parle à ta place", 2),
]
DUREES_OBJ = [("pendant une récré", 0), ("toute la journée", 1), ("pendant 2 jours", 2)]
modele(170, lambda o, r, d: f"Te promener avec {o} {d} en présentant ce compagnon à tout le monde comme {r}",
       OBJETS, ROLES, DUREES_OBJ)

# --- Mots à placer en cours ------------------------------------------------
MOTS = [
    "ornithorynque", "saperlipopette", "anticonstitutionnellement", "hippopotame", "tartiflette",
    "trampoline", "moustache", "cucurbitacée", "croquignolesque", "kangourou", "pétanque",
    "raclette", "licorne", "dinosaure", "quiche lorraine", "astrophysique", "moonwalk",
    "parapluie", "gratin dauphinois", "zigouigoui", "brontosaure", "farfadet", "trottinette",
    "papillote", "flibustier", "fromage à raclette", "Pikachu", "chouquette", "hamster",
    "boomerang",
]
for _ in range(500):
    k = R.choice([1, 1, 2, 3])
    mots = R.sample(MOTS, k)
    if k == 1:
        ajouter(f"Placer le mot « {mots[0]} » dans une réponse à l'oral en cours, sans rire", 1)
    elif k == 2:
        ajouter(f"Placer les mots « {mots[0]} » et « {mots[1]} » dans la même réponse à l'oral en cours", 2)
    else:
        ajouter(f"Placer les mots « {mots[0]} », « {mots[1]} » et « {mots[2]} » dans une seule réponse à l'oral en cours, sans que le prof devine que c'est un gage", 3)
    if len([g for g in GAGES if g.startswith("Placer")]) >= 260:
        break

# --- Entre joueurs ---------------------------------------------------------
CHOIX_AMIS = [
    ("choisir ta tenue du lendemain (dans les limites du règlement)", 2),
    ("choisir ta photo de profil pour une semaine", 2),
    ("choisir ta coiffure du lendemain", 2),
    ("choisir trois mots que tu dois placer dans tes réponses en cours demain", 2),
    ("choisir ce que tu manges au goûter", 0),
    ("choisir la chanson que tu dois chanter dans le couloir", 2),
    ("choisir un surnom par lequel tout le monde doit t'appeler pendant une journée", 1),
    ("écrire ta prochaine story (rien de méchant envers personne)", 3),
    ("choisir l'accessoire ridicule que tu dois porter toute la journée", 2),
    ("choisir ta façon de marcher pendant toute une récré", 1),
    ("décider de ta phrase d'au revoir à tous tes profs de la journée", 2),
    ("choisir ta sonnerie de téléphone pour une semaine (et la laisser en vrai)", 1),
]
QUI = [("Laisser les autres joueurs", 0), ("Laisser un des autres joueurs, tiré au sort,", 0)]
modele(24, lambda q, c: f"{q} {c}", QUI, CHOIX_AMIS)

# --- Téléphone / réseaux ---------------------------------------------------
TEL = [
    ("Appeler un de tes grands-parents et lui chanter une chanson en entier", 1),
    ("Appeler un de tes parents et lui annoncer très sérieusement que tu veux devenir dresseur de pigeons, puis lui avouer la blague", 1),
    ("Envoyer un message vocal de 30 secondes à un membre de ta famille en chantant ce que tu as mangé à midi", 1),
    ("Changer ta photo de profil pour une photo de toi en grimace choisie par les autres, pendant 3 jours", 2),
    ("Changer ta photo de profil pour une pomme de terre pendant une semaine", 2),
    ("Poster en story une vidéo de toi en train de chanter le refrain d'une chanson choisie par les autres", 3),
    ("Poster en story une photo de toi déguisé avec la légende « Mon nouveau style »", 3),
    ("Écrire un poème de 8 vers pour un des autres joueurs et le lui envoyer en message vocal, lu avec émotion", 2),
    ("Mettre une sonnerie de canard sur ton téléphone pendant une semaine (et laisser le son quand c'est autorisé)", 1),
    ("Poster en story ta meilleure imitation d'animal", 3),
    ("Envoyer à ta famille un message pour annoncer que tu as pris la décision de devenir mime professionnel", 1),
    ("Mettre « Roi des pigeons » ou « Reine des pigeons » en statut pendant une semaine", 2),
    ("Écrire une fausse critique 5 étoiles de ta propre chambre et l'envoyer à tes parents", 1),
    ("Faire un appel vidéo à un des autres joueurs en étant déguisé, depuis un lieu public", 2),
]
for t, n in TEL:
    ajouter(t, n)

# --- Bouffe ----------------------------------------------------------------
BOUFFE = [
    ("Manger un citron en quartier sans grimacer", 2), ("Manger ta compote avec une fourchette", 1),
    ("Manger un yaourt avec un couteau (sans te blesser)", 1), ("Boire un verre d'eau avec une paille en faisant le moins de bruit possible pendant que tout le monde te regarde", 1),
    ("Goûter un mélange choisi par les autres (uniquement des aliments normaux et sans allergie)", 2),
    ("Manger un cornichon au chocolat (préparé à la maison)", 2),
    ("Manger une tartine de moutarde (une seule, pas énorme)", 2),
    ("Manger tout ton repas de cantine en silence total pendant que ta table essaye de te faire rire", 1),
    ("Manger une pomme entière sans les mains, à ta table de cantine", 2),
    ("Faire la critique gastronomique d'un paquet de chips devant un des autres joueurs qui filme (toi seulement)", 1),
]
for t, n in BOUFFE:
    ajouter(t, n)

# --- Performances plus grosses ---------------------------------------------
SPECTACLES = [
    ("un tour de magie", 1), ("un sketch de 2 minutes", 2), ("un rap improvisé sur la cantine", 2),
    ("une imitation d'animal pendant 30 secondes", 1), ("un numéro de mime", 1),
    ("une danse de la victoire", 1), ("un slam sur la vie au lycée", 2),
    ("un récital de poésie avec le ton dramatique", 2), ("une démonstration de beatbox", 1),
    ("un défilé de mode avec ta tenue du jour", 1), ("une scène de film culte rejouée en solo", 2),
    ("une publicité inventée pour ta trousse", 1),
]
PUBLIC_SPECTACLE = [
    ("devant les autres joueurs", -1), ("devant au moins 5 élèves", 1), ("devant au moins 15 élèves", 2),
    ("au milieu de la cour, pendant la récré", 2), ("devant une table de cantine", 2),
    ("dans un parc, devant des passants", 2), ("devant ta classe (avec l'accord du prof)", 3),
]
modele(84, lambda s, p: f"Faire {s} {p}", SPECTACLES, PUBLIC_SPECTACLE)

# --- Défis de courage social ----------------------------------------------
SOCIAL = [
    ("Te présenter à une table de la cantine que tu ne connais pas et demander si tu peux manger avec eux", 2),
    ("Dire bonjour avec un grand sourire à toutes les personnes que tu croises dans le couloir pendant 5 minutes", 1),
    ("Demander à une classe entière de t'applaudir en entrant (avec l'accord du prof)", 3),
    ("Apprendre une poignée de main secrète à un inconnu", 2),
    ("Lancer une conversation avec quelqu'un à l'arrêt de bus et la tenir 2 minutes", 2),
    ("Aider le personnel de la cantine à débarrasser une table, en le proposant poliment", 1),
    ("Demander à un groupe d'élèves de terminale de te donner une note de « coolitude » sur 10", 2),
    ("Faire un high five à 20 personnes différentes dans la journée", 2),
    ("Demander à un inconnu de t'aider à choisir entre deux goûters, en lui expliquant ton dilemme", 1),
    ("Proposer à un prof de l'aider à porter ses affaires jusqu'à sa salle", 1),
    ("Remercier personnellement chaque adulte du lycée que tu croises dans la journée", 2),
    ("Demander à la vie scolaire s'il y a un concours du meilleur sourire, et proposer ta candidature", 2),
    ("Demander l'heure à 10 personnes différentes pendant la même récré", 2),
    ("Inviter un élève seul à jouer ou discuter avec vous pendant la récré", 1),
    ("Lancer un applaudissement général dans le bus pour le chauffeur", 3),
    ("Faire un discours de remerciement au chauffeur de bus en descendant", 2),
]
for t, n in SOCIAL:
    ajouter(t, n)

# --- Imitations ------------------------------------------------------------
IMITATIONS = [
    ("Dark Vador qui commande un croissant", 1), ("Gollum qui a perdu son trésor", 1), ("Yoda qui donne un cours", 1),
    ("un T-Rex qui a faim", 1), ("un présentateur météo dans une tempête", 1), ("un GPS perdu", 1),
    ("un mime coincé dans une boîte", 0), ("un pirate qui a trouvé un trésor", 1), ("un robot en panne", 0),
    ("une sirène d'alarme", 2), ("un commentateur de course hippique", 1), ("un chanteur d'opéra", 2),
    ("un chat qui voit un concombre", 1), ("un vendeur de télé-achat", 1), ("un mannequin qui trébuche", 1),
    ("un astronaute qui marche sur la Lune", 1), ("un dauphin qui fait la fête", 2), ("un zombie qui a sommeil", 1),
    ("un chevalier qui découvre le wifi", 1), ("un coq qui se réveille en retard", 2),
]
modele(320, lambda i, c: f"Faire ta meilleure imitation d'{i} {c}" if i[0] in "aeiouéAEIOU" else f"Faire ta meilleure imitation de {i} {c}",
       IMITATIONS, CONTRAINTES := [
    ("au milieu de la cour", 1), ("dans la queue de la cantine", 1), ("devant le portail du lycée", 1),
    ("dans le bus", 1), ("devant au moins 10 personnes", 2), ("dans une rue commerçante", 1),
    ("devant un groupe d'élèves que tu ne connais pas", 2), ("au parc devant les passants", 1),
    ("devant la salle des profs", 2), ("dans le hall du lycée", 1), ("devant une table de cantine", 2),
    ("pendant 30 secondes devant les autres joueurs", 0), ("dans un supermarché", 2),
])

# --- Lettres d'amour -------------------------------------------------------
AMOURS = ["à la cantine", "à ton cartable", "aux frites", "au radiateur de la salle", "à ta chaise", "au lundi",
          "à ton stylo préféré", "à la sonnerie de la récré", "au distributeur", "à la photocopieuse",
          "au tableau blanc", "aux vacances", "à ta trousse", "au wifi", "au goûter"]
LECTURES = [("à ta table de cantine", 2), ("aux autres joueurs, avec beaucoup d'émotion", 0),
            ("dans la cour devant au moins 5 personnes", 3), ("debout sur un banc de la cour", 4),
            ("devant ta classe (avec l'accord du prof)", 4)]
for a in AMOURS:
    for l, w in LECTURES:
        ajouter(f"Écrire une lettre d'amour {a} et la lire {l}", niveau(w + 1))

# --- Faire la promo d'un produit absurde -----------------------------------
PRODUITS = ["de l'air en bouteille", "une gomme qui efface les lundis", "des lacets sans chaussures",
            "un parapluie troué « pour la climatisation »", "une machine à remonter le temps en carton",
            "des chaussettes pour poisson rouge", "ton stylo « qui écrit tout seul »", "ta newsletter sur les pigeons",
            "un caillou de compagnie", "une cuillère « qui rend intelligent »", "une baguette magique en crayon",
            "un abonnement à tes blagues quotidiennes", "un nuage en sachet", "des lunettes pour voir le futur",
            "un ticket pour la Lune"]
for p in PRODUITS:
    for n, w in [(3, 1), (5, 2), (10, 3), (20, 5)]:
        for o, wo in [("au lycée", 0), ("dans la rue", 1)]:
            ajouter(f"Faire la promo de {p} auprès de {n} inconnus {o}, comme un vrai vendeur (sans rien vendre pour de vrai)",
                    niveau(w + wo))

# --- Raconter une histoire -------------------------------------------------
HISTOIRES = [
    "ta rencontre (inventée) avec un ours dans la forêt", "le jour où tu as sauvé un pigeon",
    "ton voyage imaginaire sur Mars", "la légende de la frite dorée", "ta carrière secrète d'agent double",
    "ton combat épique contre un moustique", "ta chaussette mystérieusement disparue",
    "ta vie antérieure de pirate", "l'histoire de la première tartine de l'humanité",
    "ta victoire au championnat du monde de pierre-feuille-ciseaux", "le jour où ta trousse a pris vie",
    "l'invention de la récré", "ta rencontre avec un extraterrestre à l'arrêt de bus",
    "ta course-poursuite avec un canard", "ton entraînement pour devenir chevalier",
]
PUBLIC_HISTOIRE = [("aux autres joueurs, avec le ton d'un conteur", 0), ("à une table de cantine", 2),
                   ("à 3 élèves que tu ne connais pas", 2), ("dans la cour, debout sur un banc", 4),
                   ("devant ta classe (avec l'accord du prof)", 4), ("à un surveillant qui veut bien écouter", 2)]
for h in HISTOIRES:
    for p, w in PUBLIC_HISTOIRE:
        ajouter(f"Raconter l'histoire de {h} {p}".replace("de le jour", "du jour"), niveau(w + 1))

# --- Surnoms ---------------------------------------------------------------
SURNOMS = ["« Capitaine »", "« Professeur »", "« Votre Majesté »", "« le Boss »", "« Chef »", "« Maestro »",
           "« Docteur »", "« Monseigneur »", "« Champion »", "« la Légende »", "« Amiral »", "« Mon Général »"]
for s in SURNOMS:
    for n, w in [(3, 0), (5, 1), (10, 2)]:
        for d, wd in [("pendant une récré", 0), ("toute la journée", 1), ("toute la semaine", 3)]:
            ajouter(f"Te faire appeler {s} par {n} personnes {d}", niveau(1 + w + wd))

# --- Danser ----------------------------------------------------------------
DANSES = [("la macarena", 0), ("le moonwalk", 0), ("la danse des canards", 0), ("la tecktonik", 1),
          ("la danse du robot", 0), ("une valse avec un partenaire imaginaire", 1), ("le flamenco", 1),
          ("du breakdance (même raté)", 1), ("la danse de la pluie", 1), ("le Gangnam Style", 1),
          ("la danse du ventre", 2), ("un slow avec ton sac à dos", 2), ("la chenille", 1),
          ("un tango avec un balai", 2)]
LIEUX_DANSE = [("dans la cour", 1), ("dans la queue de la cantine", 2), ("devant le portail du lycée", 2),
               ("dans une rue commerçante", 2), ("devant le CDI", 2), ("au parc", 1), ("à l'arrêt de bus", 2),
               ("dans le couloir entre deux cours", 1)]
MODIF_DANSE = [("pendant 30 secondes", 0), ("pendant une minute entière", 1), ("avec les autres joueurs", 0),
               ("en entraînant au moins 3 inconnus avec toi", 2)]
modele(320, lambda d, l, m: f"Danser {d} {l} {m}", DANSES, LIEUX_DANSE, MODIF_DANSE)

# --- Divers ----------------------------------------------------------------
DIVERS = [
    ("Servir le dîner à ta famille comme un serveur de grand restaurant, serviette sur le bras", 1),
    ("Faire un discours de remerciement à ta famille avant le repas", 1),
    ("Dessiner le portrait d'un inconnu (qui accepte) en 2 minutes et le lui offrir", 2),
    ("Apprendre à dire bonjour dans 10 langues et dire bonjour à 10 personnes, chacune dans une langue différente", 2),
    ("Apprendre un tour de magie et le présenter à 5 personnes que tu ne connais pas", 3),
    ("Lire un poème à voix haute à l'arrêt de bus", 2),
    ("Apporter un gâteau fait maison et le partager avec une classe qui n'est pas la tienne", 3),
    ("Dessiner une fresque à la craie (lavable) sur le trottoir devant chez toi et la montrer aux voisins", 1),
    ("Apprendre par cœur une tirade de théâtre et la déclamer dans la cour", 3),
    ("Garder le même visage très sérieux pendant que les autres joueurs essaient de te faire rire pendant 3 minutes", 1),
    ("Écrire une chanson sur la cantine et la chanter devant au moins 10 personnes", 3),
    ("Faire un tour de la cour en roulant une brouette imaginaire et en criant « Attention, ça passe ! »", 2),
    ("Faire un exposé de 3 minutes sur un des autres joueurs, comme si c'était un personnage historique", 2),
    ("Écrire une critique de film sur le dernier cours que tu as eu et la lire aux autres", 1),
    ("Construire un avion en papier, écrire un compliment dessus et l'offrir à un inconnu", 1),
    ("Faire un jeu de rôle de 2 minutes où tu joues un touriste perdu dans ton propre lycée", 2),
]
for t, n in DIVERS:
    ajouter(t, n)

# --------------------------------------------------------------------------
# 3. Compléter jusqu'à 5000 avec des combinaisons "défi + contrainte"
# --------------------------------------------------------------------------
BASES = [
    ("Réciter l'alphabet à l'envers", 1), ("Faire une imitation d'otarie", 1), ("Danser la macarena", 1),
    ("Faire un moonwalk", 1), ("Réciter une table de multiplication en chantant", 1),
    ("Faire une révérence royale", 0), ("Crier « Victoire ! » les bras en l'air", 1),
    ("Imiter une sirène de pompiers", 2), ("Faire la danse du robot", 1),
    ("Raconter l'histoire de ta vie en 30 secondes", 1), ("Faire semblant de diriger un orchestre", 1),
    ("Mimer un combat contre un moustique invisible", 1), ("Présenter la météo du jour", 1),
    ("Faire le cri de Tarzan", 2), ("Annoncer ton propre nom comme un boxeur qui entre sur le ring", 2),
    ("Faire un discours de vainqueur des Jeux olympiques", 2), ("Imiter une poule qui a pondu un œuf", 2),
    ("Faire une démonstration de yoga", 1), ("Jouer de la guitare imaginaire en faisant le son", 1),
    ("Faire un tour sur toi-même en chantant « Tournez manèges »", 1),
    ("Faire la danse des canards", 1), ("Lire une page de ton cours comme une bande-annonce de film d'action", 1),
    ("Faire le poirier ou essayer pendant 30 secondes", 1), ("Imiter un singe qui découvre un téléphone", 2),
("Faire un salut de chevalier à chaque personne qui passe pendant 1 minute", 2),
    ("Réciter le début d'une poésie avec le ton d'un acteur de tragédie", 2),
    ("Faire semblant d'être une statue vivante pendant 2 minutes", 1), ("Jouer un solo de batterie imaginaire", 1),
    ("Faire la danse de la pluie", 2), ("Mimer un pêcheur qui attrape un poisson géant", 1),
    ("Faire une démonstration de karaté au ralenti", 1), ("Présenter les infos du jour comme un JT", 1),
    ("Faire un tour d'honneur en saluant une foule imaginaire", 2), ("Faire un concert de air guitar de 30 secondes", 1),
    ("Imiter un T-Rex qui essaye de lacer ses chaussures", 2), ("Faire un défilé de mode avec ton sac comme accessoire", 1),
    ("Hurler « Je suis le roi du monde ! » les bras écartés", 3), ("Faire un salto imaginaire suivi d'une révérence", 1),
    ("Lire la liste des ingrédients d'un paquet de biscuits comme un poème", 1),
    ("Faire une imitation de vache qui apprend à danser", 2), ("Jouer un match de tennis imaginaire avec le son", 1),
]
REPETE = [("une fois", 0), ("trois fois dans la journée", 1), ("une fois par jour pendant toute une semaine", 2)]
modele(OBJECTIF, lambda b, c, r: f"{b} {c}, {r}", BASES, CONTRAINTES, REPETE)

# --------------------------------------------------------------------------
# 4. Ramener à exactement 5000 (on garde tout ce qui a été écrit à la main)
# --------------------------------------------------------------------------
liste = [{"texte": t, "niveau": n} for t, n in GAGES.items()]
print("Avant ajustement :", len(liste))
if len(liste) > OBJECTIF:
    fixes = set(DIFFICILE) | set(SUPER_DUR) | set(ENFER)
    fixes = {t[0].upper() + t[1:] + ("" if t[-1] in ".!?»)" else ".") for t in fixes}
    garde = [g for g in liste if g["texte"] in fixes]
    reste = [g for g in liste if g["texte"] not in fixes]
    R.shuffle(reste)
    liste = garde + reste[: OBJECTIF - len(garde)]
R.shuffle(liste)

from collections import Counter
c = Counter(g["niveau"] for g in liste)
print("Total :", len(liste), "| difficile :", c[1], "| super méga dur :", c[2], "| enfer :", c[3])

dossier = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
os.makedirs(dossier, exist_ok=True)
with open(os.path.join(dossier, "gages.json"), "w", encoding="utf-8") as f:
    json.dump(liste, f, ensure_ascii=False, indent=0)
