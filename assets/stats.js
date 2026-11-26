// Page "Historique"
const $ = id => document.getElementById(id);
let etat = null;
const graphs = [];

async function demarrer() {
  try {
    etat = await chargerEtat();
    afficher();
  } catch (err) {
    $("kpis").replaceChildren(el("p", { class: "chargement", text: err.message }));
  }
}

function afficher() {
  graphs.splice(0).forEach(g => g.destroy());
  const { semaines, parSemaine } = calculerSemaines(etat);
  const J = etat.joueurs;
  const finies = semaines.filter(s => s < etat.semaine);

  // KPIs
  const faits = etat.gages.filter(g => g.statut === "fait");
  const passes = etat.gages.filter(g => g.statut === "passe");
  const pioche = Object.values(etat.restants).reduce((a, n) => a + +n, 0);
  $("kpis").replaceChildren(
    kpi(finies.length, finies.length > 1 ? "semaines terminées" : "semaine terminée"),
    kpi(faits.length, "gages réussis"),
    kpi(passes.length, "gages jetés"),
    kpi(pioche, "encore dans la pioche"),
  );

  // Classement général
  const total = Object.fromEntries(J.map(j => [j, 0]));
  const victoires = Object.fromEntries(J.map(j => [j, 0]));
  for (const s of semaines) for (const j of J) total[j] += parSemaine[s].pts[j];
  for (const s of finies) for (const j of gagnants(parSemaine[s].pts)) victoires[j]++;
  const ordre = [...J].sort((a, b) => total[b] - total[a] || victoires[b] - victoires[a]);
  const max = Math.max(1, ...Object.values(total));
  $("classement").replaceChildren(...ordre.map((j, i) =>
    el("div", { class: "score" + (i === 0 && total[j] > 0 ? " tete" : ""), style: `--pc:${couleurJoueur(etat, j)}` },
      i === 0 && total[j] > 0 ? el("span", { class: "couronne", text: "N° 1" }) : null,
      el("span", { class: "nom", text: j }),
      el("span", { class: "pts num", text: String(total[j]) }),
      el("span", { class: "barre" }, el("i", { style: `width:${(total[j] / max) * 100}%` })),
      el("span", { class: "detail", text: `${victoires[j]} semaine${victoires[j] > 1 ? "s" : ""} gagnée${victoires[j] > 1 ? "s" : ""}` }),
    )));

  // Légendes
  const legJ = () => el("div", { class: "legende" }, ...J.map(j => el("span", { style: `--c:${couleurJoueur(etat, j)}` }, el("i"), j)));
  $("leg-joueurs").replaceWith(Object.assign(legJ(), { id: "leg-joueurs" }));
  $("leg-joueurs-2").replaceWith(Object.assign(legJ(), { id: "leg-joueurs-2" }));
  $("leg-niveaux").replaceChildren(...[1, 2, 3, 0].map(n =>
    el("span", { style: `--c:var(--${NIVEAUX[n].cls})` }, el("i"), NIVEAUX[n].nom)));

  if (!window.Chart) return afficherTableaux(semaines, parSemaine);
  const libelles = semaines.map(s => FMT_COURT.format(new Date(s + "T00:00:00Z")) + (s === etat.semaine ? " (en cours)" : ""));

  graphs.push(new Chart($("g-semaines"), {
    type: "bar",
    data: {
      labels: libelles,
      datasets: J.map(j => ({
        label: j, data: semaines.map(s => parSemaine[s].pts[j]),
        backgroundColor: couleurJoueurBrute(etat, j), borderRadius: 4, maxBarThickness: 28,
      })),
    },
    options: optionsGraph(),
  }));

  const cumul = Object.fromEntries(J.map(j => [j, 0]));
  graphs.push(new Chart($("g-cumul"), {
    type: "line",
    data: {
      labels: libelles,
      datasets: J.map(j => ({
        label: j,
        data: semaines.map(s => (cumul[j] += parSemaine[s].pts[j])),
        borderColor: couleurJoueurBrute(etat, j), backgroundColor: couleurJoueurBrute(etat, j),
        borderWidth: 3, pointRadius: 3, tension: 0.25,
      })),
    },
    options: optionsGraph(),
  }));

  const parNiveau = Object.fromEntries(J.map(j => [j, { 0: 0, 1: 0, 2: 0, 3: 0 }]));
  for (const s of semaines) for (const j of J) for (const n of [0, 1, 2, 3]) parNiveau[j][n] += parSemaine[s].niveaux[j][n];
  graphs.push(new Chart($("g-niveaux"), {
    type: "bar",
    data: {
      labels: J,
      datasets: [1, 2, 3, 0].map(n => ({
        label: NIVEAUX[n].nom, data: J.map(j => parNiveau[j][n]),
        backgroundColor: cssVar(`--${NIVEAUX[n].cls}`), borderRadius: 4, borderSkipped: false, maxBarThickness: 30,
      })),
    },
    options: optionsGraph({ stacked: true, indexAxis: "y" }),
  }));

  graphs.push(new Chart($("g-victoires"), {
    type: "bar",
    data: {
      labels: J,
      datasets: [{ label: "Semaines gagnées", data: J.map(j => victoires[j]),
        backgroundColor: J.map(j => couleurJoueurBrute(etat, j)), borderRadius: 6, maxBarThickness: 56 }],
    },
    options: optionsGraph(),
  }));

  afficherTableaux(semaines, parSemaine);
}

function afficherTableaux(semaines, parSemaine) {
  const J = etat.joueurs;
  const tete = el("tr", {}, el("th", { text: "Semaine" }), ...J.map(j => el("th", { text: j })), el("th", { text: "Gagnant" }), el("th", { text: "Gages" }));
  const lignes = [...semaines].reverse().map(s => {
    const w = parSemaine[s];
    const g = s === etat.semaine ? [] : gagnants(w.pts);
    return el("tr", {},
      el("td", { text: libelleSemaine(s) + (s === etat.semaine ? " · en cours" : "") }),
      ...J.map(j => el("td", { class: "num" + (g.includes(j) ? " gagne" : ""), style: g.includes(j) ? `color:${couleurJoueur(etat, j)}` : null, text: String(w.pts[j]) })),
      el("td", { text: s === etat.semaine ? "…" : g.length ? g.join(", ") : "Personne" }),
      el("td", { class: "num", text: String(w.faits.length) }),
    );
  });
  $("tableau").replaceChildren(el("thead", {}, tete), el("tbody", {}, ...lignes));

  const enfer = etat.gages.filter(g => g.statut === "fait" && g.niveau === 3)
    .sort((a, b) => Date.parse(b.fait_le) - Date.parse(a.fait_le));
  $("enfer").replaceChildren(...(enfer.length ? enfer.map(g =>
    el("li", { class: "gage n3" },
      el("p", { class: "texte", text: g.texte }),
      el("div", { class: "meta" },
        el("span", { class: "badge", text: "Enfer sur terre · 3 pts" }),
        el("strong", { style: `color:${couleurJoueur(etat, g.fait_par)}`, text: g.fait_par }),
        el("span", { text: depuis(g.fait_le) })),
    )) : [el("li", { class: "vide", text: "Personne n'a encore survécu à un gage Enfer sur terre." })]));
}

function kpi(n, label) {
  return el("div", { class: "kpi" }, el("b", { class: "num", text: String(n) }), el("span", { text: label }));
}

matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => etat && afficher());
demarrer();
