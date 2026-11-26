// Page "Cette semaine"
let etat = null;
let signature = "";
let occupe = false;
let nouveauId = null;
const ouvert = {}; // id -> "valider" | "passer"
let graphBilan = null;

const $ = id => document.getElementById(id);
const moi = () => lire("gages-moi") || "";

async function actualiser(force = false) {
  try {
    const e = await chargerEtat();
    const sig = JSON.stringify(e.gages) + JSON.stringify(e.restants) + e.semaine;
    etat = e;
    if (force || sig !== signature) { signature = sig; afficher(); }
    else afficherEntete();
  } catch (err) {
    $("scores").replaceChildren(el("p", { class: "chargement", text: err.message }));
  }
}

async function action(fn, args, succes) {
  if (occupe) return;
  occupe = true;
  const boutons = document.querySelectorAll("#pioche button, #cours button, #fil button, #boite button");
  boutons.forEach(b => b.disabled = true);
  try {
    const r = await rpc(fn, args);
    if (succes) succes(r);
  } catch (err) {
    toast(err.message, "erreur");
  } finally {
    occupe = false;
    document.querySelectorAll("#boite button").forEach(b => b.disabled = false);
    await actualiser(true);
  }
}

// ---------- rendu ----------
function afficherEntete() {
  $("semaine").replaceChildren("Semaine ", el("b", { text: libelleSemaine(etat.semaine) }));
  $("reset").replaceChildren("Remise à zéro dans ", el("b", { text: compteARebours(prochainReset(etat.semaine)) }));
}

function afficher() {
  afficherEntete();
  const { parSemaine } = calculerSemaines(etat);
  const cette = parSemaine[etat.semaine];

  // sélecteurs de joueur
  for (const [id, valeur, vide] of [["moi", moi(), "…"], ["custom-auteur", $("custom-auteur").value || moi(), null]]) {
    const s = $(id);
    const opts = (vide ? [el("option", { value: "", text: vide })] : [])
      .concat(etat.joueurs.map(j => el("option", { value: j, text: j })));
    s.replaceChildren(...opts);
    s.value = valeur || (vide ? "" : etat.joueurs[0]);
  }

  // scores
  const max = Math.max(1, ...Object.values(cette.pts));
  const tetes = gagnants(cette.pts);
  $("scores").replaceChildren(...etat.joueurs.map(j => {
    const n = cette.faits.filter(g => g.fait_par === j).length;
    const enTete = tetes.length === 1 && tetes[0] === j;
    return el("div", { class: "score" + (enTete ? " tete" : ""), style: `--pc:${couleurJoueur(etat, j)}` },
      enTete ? el("span", { class: "couronne", text: "En tête" }) : null,
      el("span", { class: "nom", text: j }),
      el("span", { class: "pts num", text: String(cette.pts[j]) }),
      el("span", { class: "barre" }, el("i", { style: `width:${(cette.pts[j] / max) * 100}%` })),
      el("span", { class: "detail", text: `${n} gage${n > 1 ? "s" : ""} réussi${n > 1 ? "s" : ""}` }),
    );
  }));

  // pioche
  const flammes = { 1: "🔥", 2: "🔥🔥", 3: "🔥🔥🔥" };
  let total = 0;
  $("pioche").replaceChildren(...[1, 2, 3].map(n => {
    const reste = +(etat.restants[n] || 0);
    total += reste;
    return el("button", {
      class: `tirage ${NIVEAUX[n].cls}`, disabled: reste === 0,
      onclick: () => action("tirer", { p_niveau: n }, r => { nouveauId = r.id; toast(`Nouveau gage ${NIVEAUX[n].nom} !`); }),
    },
      el("span", { class: "t-flammes", "aria-hidden": "true", text: flammes[n] }),
      el("span", { class: "t-nom", text: NIVEAUX[n].nom }),
      el("span", { class: "t-pts", text: `${n} point${n > 1 ? "s" : ""}` }),
      el("span", { class: "t-reste num", text: reste ? `${reste} dans la pioche` : "Pioche vide" }),
    );
  }));
  $("pioche-total").textContent = `${total} gages restants`;

  // gages en jeu
  const enJeu = etat.gages
    .filter(g => g.statut === "actif" && (g.niveau > 0 || g.semaine_custom === etat.semaine))
    .sort((a, b) => Date.parse(b.tire_le) - Date.parse(a.tire_le));
  $("cours-nb").textContent = enJeu.length ? `${enJeu.length} en attente` : "";
  $("cours").replaceChildren(...(enJeu.length ? enJeu.map(carteGage)
    : [el("li", { class: "vide", text: "Aucun gage en jeu. Tire-en un au-dessus, si tu l'oses." })]));
  if (nouveauId) {
    const c = document.querySelector(`[data-id="${nouveauId}"]`);
    if (c) { c.classList.add("nouveau"); c.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); }
    nouveauId = null;
  }

  // fil de la semaine
  const faits = [...cette.faits].sort((a, b) => Date.parse(b.fait_le) - Date.parse(a.fait_le));
  $("fil-nb").textContent = faits.length ? `${faits.length} gage${faits.length > 1 ? "s" : ""}` : "";
  $("fil").replaceChildren(...(faits.length ? faits.map(ligneFait)
    : [el("li", {}, el("span", {}), el("span", { class: "muted", text: "Personne n'a encore réussi de gage cette semaine." }), el("span", {}))]));

  afficherBilan(parSemaine);
}

function carteGage(g) {
  const niv = NIVEAUX[g.niveau];
  const meta = el("div", { class: "meta" },
    el("span", { class: "badge", text: `${niv.nom} · ${g.points} pt${g.points > 1 ? "s" : ""}` }),
    el("span", { text: g.niveau === 0 ? `proposé par ${g.auteur}` : `tiré ${depuis(g.tire_le)}` }),
  );
  let actions;
  if (ouvert[g.id] === "valider") {
    const possibles = etat.joueurs.filter(j => !(g.niveau === 0 && j === g.auteur));
    actions = el("div", { class: "actions" },
      el("span", { class: "muted", text: "Qui l'a réussi ?" }),
      ...possibles.map(j => el("button", {
        class: "btn joueur-btn", style: `--pc:${couleurJoueur(etat, j)}`, text: j,
        onclick: () => { delete ouvert[g.id]; action("valider", { p_id: g.id, p_joueur: j }, () => toast(`+${g.points} pour ${j} !`)); },
      })),
      el("span", { class: "espace" }),
      el("button", { class: "btn discret petit", text: "Annuler", onclick: () => { delete ouvert[g.id]; afficher(); } }),
    );
  } else if (ouvert[g.id] === "passer") {
    actions = el("div", { class: "actions" },
      el("span", { text: "Le jeter pour toujours ? Personne ne gagne de point." }),
      el("span", { class: "espace" }),
      el("button", { class: "btn primaire petit", text: "Oui, poubelle", onclick: () => { delete ouvert[g.id]; action("passer", { p_id: g.id }, () => toast("Gage jeté.")); } }),
      el("button", { class: "btn discret petit", text: "Non", onclick: () => { delete ouvert[g.id]; afficher(); } }),
    );
  } else {
    actions = el("div", { class: "actions" },
      el("button", { class: "btn primaire", text: "C'est fait !", onclick: () => { ouvert[g.id] = "valider"; afficher(); } }),
      el("span", { class: "espace" }),
      el("button", { class: "btn discret petit", text: "Passer (trop nul)", onclick: () => { ouvert[g.id] = "passer"; afficher(); } }),
    );
  }
  return el("li", { class: `gage ${niv.cls}`, "data-id": g.id },
    el("p", { class: "texte", text: g.texte }), meta, actions);
}

function ligneFait(g) {
  const niv = NIVEAUX[g.niveau];
  const recent = Date.now() - Date.parse(g.fait_le) < 30 * 60e3;
  return el("li", { class: niv.cls, style: `--nc:var(--${niv.cls});--pc:${couleurJoueur(etat, g.fait_par)}` },
    el("span", { class: "pt num", text: `+${g.points}` }),
    el("div", {}, el("div", { class: "qui", text: g.fait_par }), el("div", { class: "txt", text: g.texte })),
    el("div", { class: "droite" },
      el("span", { text: depuis(g.fait_le) }),
      recent ? el("button", { class: "btn discret petit", text: "Annuler",
        onclick: () => action("annuler", { p_id: g.id }, () => toast("Validation annulée, le gage est de retour en jeu.")) }) : null,
    ),
  );
}

function afficherBilan(parSemaine) {
  const prec = ajouterJours(etat.semaine, -7);
  const b = parSemaine[prec];
  const zone = $("bilan");
  if (graphBilan) { graphBilan.destroy(); graphBilan = null; }
  if (!b) {
    zone.replaceChildren(el("p", { class: "muted", text: "Pas encore de bilan : la première semaine est en cours. Rendez-vous jeudi à 6 h !" }));
    return;
  }
  const classes = [...etat.joueurs].sort((x, y) => b.pts[y] - b.pts[x]);
  const max = Math.max(1, ...Object.values(b.pts));
  const tetes = gagnants(b.pts);
  const totalPts = Object.values(b.pts).reduce((a, c) => a + c, 0);
  const titre = tetes.length === 0 ? "Semaine blanche : personne n'a marqué."
    : tetes.length === 1 ? `${tetes[0]} remporte la semaine avec ${b.pts[tetes[0]]} points !`
    : `Égalité entre ${tetes.join(" et ")} avec ${b.pts[tetes[0]]} points.`;

  const podium = el("div", { class: "podium", "aria-label": "Podium" }, ...classes.map((j, i) =>
    el("div", { class: "marche", style: `--pc:${couleurJoueur(etat, j)}` },
      el("span", { class: "n", text: `${i + 1}. ${j}` }),
      el("div", { class: "bloc num", style: `height:${36 + (b.pts[j] / max) * 110}px`, text: String(b.pts[j]) }),
    )));

  const legende = el("div", { class: "legende" }, ...[1, 2, 3, 0].map(n =>
    el("span", { style: `--c:var(--${NIVEAUX[n].cls})` }, el("i"), NIVEAUX[n].nom)));
  const canvas = el("canvas", { role: "img", "aria-label": "Points de la semaine dernière par joueur, répartis par niveau" });

  zone.replaceChildren(
    el("div", {},
      el("h3", { text: titre }),
      el("p", { class: "muted", text: `Semaine du ${libelleSemaine(prec)} · ${b.faits.length} gages réussis · ${totalPts} points distribués` })),
    podium,
    el("h3", { text: "D'où viennent les points" }),
    legende,
    el("div", { class: "graph" }, canvas),
  );

  if (window.Chart) {
    graphBilan = new Chart(canvas, {
      type: "bar",
      data: {
        labels: etat.joueurs,
        datasets: [1, 2, 3, 0].map(n => ({
          label: NIVEAUX[n].nom,
          data: etat.joueurs.map(j => b.niveaux[j][n] * NIVEAUX[n].pts),
          backgroundColor: cssVar(`--${NIVEAUX[n].cls}`),
          borderRadius: 4, borderSkipped: false, maxBarThickness: 56,
        })),
      },
      options: optionsGraph({ stacked: true }),
    });
  }
}

// ---------- événements ----------
$("moi").addEventListener("change", e => { ecrire("gages-moi", e.target.value || null); $("custom-auteur").value = e.target.value || etat.joueurs[0]; });
$("boite").addEventListener("submit", e => {
  e.preventDefault();
  const texte = $("custom-texte").value.trim();
  const auteur = $("custom-auteur").value;
  action("proposer", { p_texte: texte, p_auteur: auteur }, r => {
    $("custom-texte").value = "";
    nouveauId = r.id;
    toast("Gage custom ajouté !");
  });
});
document.addEventListener("visibilitychange", () => { if (!document.hidden) actualiser(); });
setInterval(() => { if (!document.hidden && !occupe) actualiser(); }, 20000);
matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => etat && afficher());

actualiser(true);
