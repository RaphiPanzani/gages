// Fonctions partagées par index.html et stats.html
const CFG = window.GAGES_CONFIG || { url: "", key: "" };

const NIVEAUX = {
  1: { nom: "Difficile", court: "Difficile", pts: 1, cls: "n1" },
  2: { nom: "Super méga dur", court: "Super méga dur", pts: 2, cls: "n2" },
  3: { nom: "Enfer sur terre", court: "Enfer", pts: 3, cls: "n3" },
  0: { nom: "Custom", court: "Custom", pts: 1, cls: "n0" },
};

const ERREURS = {
  code_invalide: "Code du groupe incorrect.",
  pioche_vide: "Il n'y a plus aucun gage de ce niveau dans la pioche !",
  deja_pris: "Trop tard : ce gage vient d'être pris ou passé par quelqu'un d'autre.",
  custom_expire: "Ce gage custom date d'une semaine passée, il n'est plus valable.",
  propre_gage: "Tu ne peux pas valider un gage custom que tu as proposé toi-même.",
  trop_tard: "On ne peut plus annuler : ça fait plus de 30 minutes.",
  texte_invalide: "Le gage doit faire entre 5 et 300 caractères.",
  joueur_inconnu: "Ce joueur n'existe pas.",
};

// ---------- stockage local (pratique, jamais indispensable) ----------
function lire(cle) { try { return localStorage.getItem(cle); } catch (e) { return null; } }
function ecrire(cle, v) { try { v == null ? localStorage.removeItem(cle) : localStorage.setItem(cle, v); } catch (e) {} }
let codeMemoire = lire("gages-code");
function getCode() { return codeMemoire || ""; }
function setCode(c) { codeMemoire = c; ecrire("gages-code", c); }

// ---------- appels à la base ----------
async function rpc(fn, args = {}) {
  if (!CFG.url || !CFG.key) {
    const e = new Error("Le site n'est pas encore relié à la base de données (assets/config.js).");
    e.code = "config"; throw e;
  }
  const headers = { "Content-Type": "application/json", apikey: CFG.key };
  if (CFG.key.startsWith("eyJ")) headers.Authorization = "Bearer " + CFG.key;
  let r;
  try {
    r = await fetch(`${CFG.url}/rest/v1/rpc/${fn}`, {
      method: "POST", headers, body: JSON.stringify({ p_code: getCode(), ...args }),
    });
  } catch (e) {
    const err = new Error("Pas de connexion. Vérifie le wifi ou la 4G."); err.code = "reseau"; throw err;
  }
  const txt = await r.text();
  let data; try { data = JSON.parse(txt); } catch (e) { data = txt; }
  if (!r.ok) {
    const code = (data && data.message) || "erreur";
    const e = new Error(ERREURS[code] || "Erreur : " + code); e.code = code; throw e;
  }
  return data;
}

// ---------- semaines (jeudi 6 h, heure de Paris) ----------
const FMT_PARIS = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Europe/Paris", year: "numeric", month: "2-digit", day: "2-digit",
  hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23",
});
function heureParis(d) {
  const p = Object.fromEntries(FMT_PARIS.formatToParts(d).map(x => [x.type, x.value]));
  return Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour, +p.minute, +p.second);
}
function semaineDe(d) {
  const x = new Date(heureParis(d) - 6 * 3600e3);
  const recul = (x.getUTCDay() - 4 + 7) % 7;
  return new Date(Date.UTC(x.getUTCFullYear(), x.getUTCMonth(), x.getUTCDate() - recul)).toISOString().slice(0, 10);
}
function ajouterJours(cle, n) {
  const d = new Date(cle + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + n);
  return d.toISOString().slice(0, 10);
}
function prochainReset(semaine) {
  // jeudi suivant 6 h, heure de Paris -> instant réel
  const cible = Date.parse(ajouterJours(semaine, 7) + "T06:00:00Z");
  const decalage = heureParis(new Date()) - Date.now();
  return new Date(cible - decalage);
}
const FMT_JOUR = new Intl.DateTimeFormat("fr-FR", { timeZone: "UTC", weekday: "short", day: "numeric", month: "short" });
const FMT_COURT = new Intl.DateTimeFormat("fr-FR", { timeZone: "UTC", day: "numeric", month: "short" });
function libelleSemaine(cle) {
  return `${FMT_COURT.format(new Date(cle + "T00:00:00Z"))} → ${FMT_COURT.format(new Date(ajouterJours(cle, 6) + "T00:00:00Z"))}`;
}
function depuis(iso) {
  const s = Math.round((Date.now() - Date.parse(iso)) / 1000);
  if (s < 60) return "à l'instant";
  if (s < 3600) return `il y a ${Math.floor(s / 60)} min`;
  if (s < 86400) return `il y a ${Math.floor(s / 3600)} h`;
  return new Intl.DateTimeFormat("fr-FR", { timeZone: "Europe/Paris", weekday: "short", hour: "2-digit", minute: "2-digit" }).format(new Date(iso));
}
function compteARebours(cible) {
  let s = Math.max(0, Math.floor((cible - Date.now()) / 1000));
  const j = Math.floor(s / 86400); s %= 86400;
  const h = Math.floor(s / 3600); s %= 3600;
  const m = Math.floor(s / 60);
  return j > 0 ? `${j} j ${h} h` : h > 0 ? `${h} h ${m} min` : `${m} min`;
}

// ---------- calculs ----------
// Renvoie { semaines: [cle…] (de la plus ancienne à la courante), parSemaine: {cle: {pts, niveaux, faits}} }
function calculerSemaines(etat) {
  const joueurs = etat.joueurs;
  const vide = () => ({
    pts: Object.fromEntries(joueurs.map(j => [j, 0])),
    niveaux: Object.fromEntries(joueurs.map(j => [j, { 0: 0, 1: 0, 2: 0, 3: 0 }])),
    faits: [],
  });
  const par = {};
  for (const g of etat.gages) {
    if (g.statut !== "fait" || !g.fait_le) continue;
    const cle = semaineDe(new Date(g.fait_le));
    par[cle] = par[cle] || vide();
    if (!(g.fait_par in par[cle].pts)) continue;
    par[cle].pts[g.fait_par] += g.points;
    par[cle].niveaux[g.fait_par][g.niveau] += 1;
    par[cle].faits.push(g);
  }
  const cles = Object.keys(par).sort();
  const premiere = cles.length ? (cles[0] < etat.semaine ? cles[0] : etat.semaine) : etat.semaine;
  const semaines = [];
  for (let c = premiere; c <= etat.semaine; c = ajouterJours(c, 7)) {
    par[c] = par[c] || vide();
    semaines.push(c);
  }
  return { semaines, parSemaine: par };
}
function gagnants(pts) {
  const max = Math.max(...Object.values(pts));
  if (max <= 0) return [];
  return Object.keys(pts).filter(j => pts[j] === max);
}

// ---------- affichage ----------
function el(tag, attrs = {}, ...enfants) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") e.className = v;
    else if (k === "text") e.textContent = v;
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else e.setAttribute(k, v === true ? "" : v);
  }
  for (const c of enfants.flat()) if (c != null) e.append(c);
  return e;
}
function couleurJoueur(etat, nom) {
  const i = Math.max(0, etat.joueurs.indexOf(nom));
  return `var(--p${(i % 4) + 1})`;
}
function cssVar(nom) {
  return getComputedStyle(document.documentElement).getPropertyValue(nom).trim();
}
function couleurJoueurBrute(etat, nom) {
  const i = Math.max(0, etat.joueurs.indexOf(nom));
  return cssVar(`--p${(i % 4) + 1}`);
}

function optionsGraph({ stacked = false, indexAxis = "x" } = {}) {
  const ink = cssVar("--muted"), line = cssVar("--line");
  if (window.Chart) Chart.defaults.font.family = cssVar("--body") || "system-ui";
  return {
    responsive: true, maintainAspectRatio: false, indexAxis,
    interaction: { mode: "index", intersect: false },
    plugins: { legend: { display: false }, tooltip: { mode: "index", intersect: false } },
    scales: {
      x: { stacked, beginAtZero: true, grid: { display: indexAxis === "y", color: line }, ticks: { color: ink, precision: 0 }, border: { color: line } },
      y: { stacked, beginAtZero: true, grid: { color: line, display: indexAxis === "x" }, ticks: { color: ink, precision: 0 }, border: { display: false } },
    },
  };
}

let toastTimer;
function toast(msg, type = "info") {
  let t = document.getElementById("toast");
  if (!t) { t = el("div", { id: "toast", role: "status", "aria-live": "polite" }); document.body.append(t); }
  t.textContent = msg;
  t.className = "toast show " + type;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => t.classList.remove("show"), 3800);
}

// Porte d'entrée : demande le code du groupe s'il manque ou est faux.
function demanderCode(message) {
  return new Promise(resolve => {
    const vieux = document.getElementById("porte");
    if (vieux) vieux.remove();
    const champ = el("input", { type: "password", id: "code-champ", autocomplete: "current-password", required: true, placeholder: "Code du groupe" });
    const erreur = el("p", { class: "porte-erreur", text: message || "" });
    const form = el("form", { class: "porte-carte" },
      el("h2", { text: "Accès réservé" }),
      el("p", { text: "Entre le code du groupe pour jouer. Il reste enregistré sur ce téléphone." }),
      el("label", { for: "code-champ", class: "sr", text: "Code du groupe" }),
      champ, erreur,
      el("button", { class: "btn primaire", type: "submit", text: "Entrer" }),
    );
    form.addEventListener("submit", e => {
      e.preventDefault();
      setCode(champ.value.trim());
      porte.remove();
      resolve();
    });
    const porte = el("div", { id: "porte", role: "dialog", "aria-modal": "true", "aria-labelledby": "porte-titre" }, form);
    form.querySelector("h2").id = "porte-titre";
    document.body.append(porte);
    champ.focus();
  });
}

// Charge l'état, en gérant le code du groupe.
async function chargerEtat() {
  if (!getCode()) await demanderCode();
  for (;;) {
    try {
      return await rpc("etat");
    } catch (e) {
      if (e.code === "code_invalide") { setCode(null); await demanderCode("Code incorrect, réessaie."); continue; }
      throw e;
    }
  }
}
