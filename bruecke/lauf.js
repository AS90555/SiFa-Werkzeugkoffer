#!/usr/bin/env node
'use strict';
// Brücke Excel -> Bibliothek -> Excel. Rechnet ohne KI.
// Aufruf: node bruecke/lauf.js [bruecke/pakete/fensterwerk-excel.json]
// Ergebnis:
//   bruecke/pakete/<name>.fall.json   Fall für den Kern, aus dem Paket übersetzt
//   ausgabe/bruecke/abgleich.md       Bibliothek gegen die Beurteilung in der Excel
//   ausgabe/bruecke/vorschlaege.json  Zeilen für das Blatt "Bibliothek-Vorschläge"
const fs = require('fs'); const path = require('path');
const { ladeBibliothek } = require('../kern/laden');
const { auswerten } = require('../kern/auswerten');

const wurzel = path.join(__dirname, '..');
const paketDatei = process.argv[2] || path.join(__dirname, 'pakete', 'fensterwerk-excel.json');
const paket = JSON.parse(fs.readFileSync(paketDatei, 'utf8'));
const Z = JSON.parse(fs.readFileSync(path.join(__dirname, 'zuordnung.json'), 'utf8'));
const b = ladeBibliothek(path.join(wurzel, 'bibliothek'));
const AUSF = new Map(b.stammdaten.ausfuehrung.map(x => [x.id, x]));
const MAT = new Map(b.stammdaten.material.map(x => [x.id, x]));
const istMaschine = a => (AUSF.get(a) || { merkmale: [] }).merkmale.includes('a.maschine');

// 1. Paket -> Fall
function ausfuehrungAusArbeitsmittel(p) {
  const liste = [];
  for (const a of p.arbeitsmittel) {
    const z = Z.maschinenkategorie[a.kategorie];
    const id = z && typeof z === 'object' ? z.ausfuehrung : z;
    if (id) liste.push({ id, unsicher: z && z.unsicher ? `${a.name}: ${z.unsicher}` : null, quelle: a.id });
  }
  return liste;
}
function stoffMuster(name) {
  const n = String(name).toLowerCase();
  return Z.gefahrstoff_muster.find(m => new RegExp(m.muster).test(n)) || null;
}
const fall = { id: 'fensterwerk-excel', name: 'Fensterwerk, aus der GBU-Excel übersetzt (anonym)',
  hinweis: 'Automatisch aus dem anonymen Paket erzeugt (bruecke/lauf.js). Jede Station ist ein Arbeitsplatz der Excel.',
  angaben: {}, annahmen: ['Umgebung je Arbeitsplatz als Halle mit Arbeitsplätzen in der Nähe angenommen, weil die Excel keine Umgebung führt.'],
  stationen: [], stoffe: [], betrieb: {} };
const uebersetzung = []; const ohneSchritt = []; const schrittQuelle = new Map();
const stoffIds = new Map();
let nr = 0;
for (const p of paket.arbeitsplaetze) {
  if (p.status && p.status !== 'aktiv') continue;
  const notiz = []; const schritte = [];
  const maschinen = ausfuehrungAusArbeitsmittel(p);
  const maschine = maschinen.find(m => istMaschine(m.id));
  for (const t of p.taetigkeiten) {
    const z = Z.taetigkeit[t.id];
    if (!z) { notiz.push(`${t.id} ohne Zuordnung`); continue; }
    if (z.luecke) notiz.push(`${t.id}: Lücke – ${z.luecke}`);
    if (z.unsicher) notiz.push(`${t.id}: unsicher – ${z.unsicher}`);
    for (const s of z.schritte) {
      let ausf = s.ausfuehrung;
      if (ausf === 'maschine') {
        if (maschine) ausf = maschine.id;
        else { ausf = 'stationaer_handvorschub'; notiz.push(`${t.id}: Maschine nicht im Arbeitsmittelstamm, Handvorschub angenommen`); }
      } else if (istMaschine(ausf) && maschine && ausf !== maschine.id && ['vollautomat', 'halbautomat', 'stationaer_handvorschub'].includes(ausf)) {
        ausf = maschine.id;
      }
      schritte.push({ material: [...s.material], vorgang: s.vorgang, ausfuehrung: ausf, quelle: t.id });
    }
  }
  for (const m of maschinen) {
    if (m.unsicher) notiz.push(m.unsicher);
    const extra = Z.maschinen_mit_eigenem_schritt[m.id];
    if (extra && !schritte.some(s => s.ausfuehrung === m.id)) schritte.push({ material: [...extra.material], vorgang: extra.vorgang, ausfuehrung: m.id, quelle: m.quelle });
  }
  for (const a of p.arbeitsmittel) for (const w of a.werkzeuge || []) {
    const text = `${w.name} ${w.art || ''}`.toLowerCase();
    const mu = Z.werkzeug_muster.find(m => new RegExp(m.muster).test(text) && !(m.ausnahme && new RegExp(m.ausnahme).test(text)));
    if (!mu) continue;
    if (mu.unsicher) notiz.push(`${w.name}: ${mu.unsicher}`);
    if (!schritte.some(s => s.vorgang === mu.vorgang && s.ausfuehrung === mu.ausfuehrung))
      schritte.push({ material: [...mu.material], vorgang: mu.vorgang, ausfuehrung: mu.ausfuehrung, quelle: w.id });
  }
  // Regel der Übersetzung: an jeder Maschine kann eine Störung zu beseitigen sein
  if (schritte.some(s => istMaschine(s.ausfuehrung)) && !schritte.some(s => s.vorgang === 'sonderbetrieb'))
    schritte.push({ material: ['anlage'], vorgang: 'sonderbetrieb', ausfuehrung: 'von_hand', quelle: 'Störung an der Maschine (angenommen)' });
  for (const g of p.gefahrstoffe) {
    const mu = stoffMuster(g.name);
    if (!mu) { notiz.push(`${g.id} ${g.name}: keine Zuordnung zu einem Stoff der Bibliothek`); continue; }
    if (mu.entsteht) continue;
    if (!(MAT.get(mu.material) || { merkmale: [] }).merkmale.includes('m.gefahrstoff')) continue;
    if (!stoffIds.has(g.id)) {
      const st = { id: g.id.toLowerCase(), name: g.name, material: mu.material, h: [] };
      if (g.sdb_datum) { st.sdb = { version: 'laut Excel unbekannt', datum: g.sdb_datum }; st.h = g.h.filter(h => /^H[2-4]\d\d[A-Za-z]*$/.test(h)); }
      else if (g.h.length) st.hinweis = `H-Sätze laut Excel ${g.h.join(', ')}, Datum des Datenblatts fehlt`;
      fall.stoffe.push(st); stoffIds.set(g.id, st.id);
    }
    const vorh = schritte.find(s => s.material.includes(mu.material));
    if (vorh) vorh.stoffe = [...new Set([...(vorh.stoffe || []), stoffIds.get(g.id)])];
    else schritte.push({ material: [mu.material], vorgang: mu.vorgang, ausfuehrung: 'von_hand', stoffe: [stoffIds.get(g.id)], quelle: g.id });
  }
  if (!schritte.length) { ohneSchritt.push(p.id); continue; }
  nr += 1;
  const angaben = {}; if (typeof p.laerm_db === 'number') angaben.laerm_db = p.laerm_db;
  const umgebung = ['halle']; if (typeof p.laerm_db === 'number' && p.laerm_db >= 80) umgebung.push('laerm_umgebung');
  // Stoffe nur am Schritt nennen, wenn alle Stoffe dieses Materials am Platz bekannt sind
  fall.stationen.push({ nr, name: `${p.id} ${p.name}`, kennung: p.id, bereich: p.teilbereich || p.kostenstelle, umgebung, angaben,
    schritte: schritte.map(({ quelle, ...s }) => s) });
  schrittQuelle.set(nr, schritte.map(s => s.quelle));
  uebersetzung.push({ nr, ap: p.id, notiz, schritte: schritte.map(s => `${s.quelle}: ${s.vorgang} / ${s.ausfuehrung} / ${s.material.join('+') || '–'}`) });
}
// Stoffe ohne Datenblatt: das Material bleibt Gefahrstoff, die Einstufung offen (wird nachgefragt)
const fallDatei = paketDatei.replace(/\.json$/, '.fall.json');
fs.writeFileSync(fallDatei, JSON.stringify(fall, null, 1));

// 2. Auswerten
const e = auswerten(b, fall);
const R = new Map(b.regeln.map(r => [r.id, r])); const G = new Map(b.gefaehrdungen.map(g => [g.id, g]));
const Q = new Map(b.quellen.map(q => [q.id, q])); const A = new Map(b.angaben.map(a => [a.id, a]));
const BEW = JSON.parse(fs.readFileSync(path.join(wurzel, 'bibliothek', 'bewertung.json'), 'utf8'));
const zuExcel = Z.gefaehrdung_bibliothek_zu_excel;
// Regel der Übersetzung: Treffer an einem Schritt mit Lösemittel oder Reiniger zählt auch für G-023
const LOESER = new Set(b.stammdaten.material.filter(m => m.merkmale.some(x => x === 'm.loesemittel' || x === 'm.reiniger')).map(m => m.id));
function gNummern(stationNr, t) {
  const g = R.get(t.regel).gefaehrdung; const liste = zuExcel[g] ? [zuExcel[g]] : [];
  const st = fall.stationen.find(x => x.nr === stationNr);
  if (liste.length && ['G-005', 'G-006', 'G-019'].includes(liste[0]) && t.schritte.some(i => (st.schritte[i - 1].material || []).some(m => LOESER.has(m)))) liste.push('G-023');
  return liste;
}

// 3. Vorschläge für die Excel
const vorschlaege = [];
const plaetze = new Map(paket.arbeitsplaetze.map(p => [p.id, p]));
const werksweitJa = new Set(paket.werksweit.filter(x => x.relevant === 'ja').map(x => x.g));
for (const s of e.stationen) {
  const st = fall.stationen.find(x => x.nr === s.nr); const p = plaetze.get(st.kennung);
  const urteil = new Map(p.beurteilung.map(x => [x.g, x.relevant]));
  for (const t of s.treffer) {
    const r = R.get(t.regel); const g = G.get(r.gefaehrdung); const gl = gNummern(s.nr, t); const gx = gl[0] || null;
    vorschlaege.push({ ap: st.kennung, arbeitsplatz: p.name, g_excel: gl.join(', ') || 'neu', faktor: g.faktor, gefaehrdung: g.name, regel: r.id,
      status: t.status, fehlt: t.fehlt.map(a => A.get(a).frage).join(' '),
      massnahmen: r.massnahmen.map(m => `${m.art}: ${m.text}`).join('\n'),
      quellen: r.quellen.map(q => `${(Q.get(q.id) || { titel: q.id }).titel}${q.stelle ? ', ' + q.stelle : ' (Fundstelle offen)'}`).join('; ') || 'ohne Quelle',
      beleg: r.beleg, freigabe: r.freigabe || 'offen',
      excel: gx ? gl.map(x => `${x}: ${urteil.get(x) || (werksweitJa.has(x) ? 'werksweit ja' : 'nicht beurteilt')}`).join(', ') : 'kein G im Katalog',
      g_liste: gl, gefaehrdung_id: g.id, regel_name: r.name, entsteht: r.entsteht || '', massnahmen_liste: r.massnahmen.map(m => ({ art: m.art, text: m.text })),
      taetigkeiten: [...new Set(t.schritte.map(i => schrittQuelle.get(s.nr)[i - 1]).filter(q => /^T-\d+$/.test(q)))],
      schwere: BEW.schwere[g.id] || null });
  }
}
const ausOrdner = path.join(wurzel, 'ausgabe', 'bruecke'); fs.mkdirSync(ausOrdner, { recursive: true });
{
  const tf = { id: 'taetigkeiten', name: 'Tätigkeitskatalog', stationen: [], stoffe: [], angaben: {}, betrieb: {} };
  const tn = [];
  for (const [tid, z] of Object.entries(Z.taetigkeit)) {
    const sch = z.schritte.map(x => ({ material: [...x.material], vorgang: x.vorgang, ausfuehrung: x.ausfuehrung === 'maschine' ? 'stationaer_handvorschub' : x.ausfuehrung }));
    if (!sch.length) continue;
    tn.push(tid); tf.stationen.push({ nr: tn.length, name: tid, umgebung: ['halle'], schritte: sch });
  }
  const et = auswerten(b, tf); const zeilenT = [];
  for (const st of et.stationen) {
    const proG = new Map();
    for (const t of st.treffer) { const r = R.get(t.regel);
      for (const gx of (zuExcel[r.gefaehrdung] ? [zuExcel[r.gefaehrdung]] : [])) {
        const e = proG.get(gx) || { regeln: [], gefaehrdungen: new Set(), offen: true, fehlt: new Set() };
        e.regeln.push(r.id); e.gefaehrdungen.add(G.get(r.gefaehrdung).name); if (t.status === 'trifft zu') e.offen = false; t.fehlt.forEach(a => e.fehlt.add(A.get(a).frage)); proG.set(gx, e); } }
    for (const [gx, e] of proG) zeilenT.push({ t: tn[st.nr - 1], g: gx, relevanz: e.offen ? 'mittel' : 'hoch',
      begruendung: [...e.gefaehrdungen].join('; ') + ` (Regeln ${e.regeln.join(', ')})`, pruefen: [...e.fehlt].join(' ') });
  }
  fs.writeFileSync(path.join(ausOrdner, 'taetigkeit_gefaehrdung.json'), JSON.stringify(zeilenT, null, 1));
}
fs.writeFileSync(path.join(ausOrdner, 'vorschlaege.json'), JSON.stringify({ stand: new Date().toISOString().slice(0, 10),
  bibliothek: `${b.regeln.length} Regeln`, zeilen: vorschlaege }, null, 1));

// 4. Abgleich mit Andres Beurteilung (Ebene G-Nummer)
const z = ['# Abgleich: Bibliothek gegen die GBU-Excel', '', `Stand ${new Date().toISOString().slice(0, 10)}. Verglichen wird auf Ebene der G-Nummern der Excel. „Trifft zu“ zählt als Treffer, „offen“ heißt: die Bibliothek fragt erst nach einer Angabe.`, ''];
let sum = { ja: 0, getroffen: 0, offen: 0, uebersehen: 0, widerspruch: 0, zusaetzlich: 0 };
const zeilen = [];
for (const s of e.stationen) {
  const st = fall.stationen.find(x => x.nr === s.nr); const p = plaetze.get(st.kennung);
  if (p.beurteilung.filter(x => x.relevant === 'ja').length < 5) continue; // nur gründlich beurteilte Plätze
  const ja = new Set(p.beurteilung.filter(x => x.relevant === 'ja').map(x => x.g));
  const nein = new Set(p.beurteilung.filter(x => x.relevant === 'nein').map(x => x.g));
  const sys = new Map(); const sysOffen = new Map(); const ohneG = new Set();
  for (const t of s.treffer) { const g = R.get(t.regel).gefaehrdung; const gl = gNummern(s.nr, t);
    if (!gl.length) { ohneG.add(G.get(g).name); continue; }
    const ziel = t.status === 'trifft zu' ? sys : sysOffen;
    for (const gx of gl) (ziel.get(gx) || ziel.set(gx, new Set()).get(gx)).add(G.get(g).name); }
  const getroffen = [...ja].filter(g => sys.has(g)); const offen = [...ja].filter(g => !sys.has(g) && sysOffen.has(g));
  const uebersehen = [...ja].filter(g => !sys.has(g) && !sysOffen.has(g));
  const widerspruch = [...nein].filter(g => sys.has(g)); const zusaetzlich = [...sys.keys()].filter(g => !ja.has(g) && !nein.has(g));
  sum.ja += ja.size; sum.getroffen += getroffen.length; sum.offen += offen.length; sum.uebersehen += uebersehen.length; sum.widerspruch += widerspruch.length; sum.zusaetzlich += zusaetzlich.length;
  const name = gx => `${gx} ${Z.gefaehrdung_excel[gx].name}`;
  zeilen.push(`## ${st.kennung} ${p.name}`, '', `Schritte aus der Übersetzung: ${uebersetzung.find(u => u.nr === s.nr).schritte.join('; ')}`, '',
    `- Getroffen (${getroffen.length} von ${ja.size}): ${getroffen.map(name).join('; ') || '–'}`,
    `- Nur nach Angabe (${offen.length}): ${offen.map(name).join('; ') || '–'}`,
    `- Übersehen (${uebersehen.length}): ${uebersehen.map(gx => `${name(gx)} – „${(p.beurteilung.find(x => x.g === gx).feststellung || '').slice(0, 140)}“`).join('; ') || '–'}`,
    `- Widerspruch, Excel sagt „nicht relevant“ (${widerspruch.length}): ${widerspruch.map(gx => `${name(gx)} (Bibliothek: ${[...sys.get(gx)].join(', ')})`).join('; ') || '–'}`,
    `- Zusätzlich von der Bibliothek, in der Excel nicht beurteilt (${zusaetzlich.length}): ${zusaetzlich.map(gx => `${name(gx)} (${[...sys.get(gx)].join(', ')})`).join('; ') || '–'}`,
    `- Ohne G-Nummer im Excel-Katalog: ${[...ohneG].join('; ') || '–'}`, '');
}
const quote = sum.ja ? Math.round(100 * sum.getroffen / sum.ja) : null;
const quoteMitOffen = sum.ja ? Math.round(100 * (sum.getroffen + sum.offen) / sum.ja) : null;
z.push(`**Trefferquote:** ${quote} % sicher getroffen, ${quoteMitOffen} % mit den Fällen, in denen die Bibliothek erst nachfragt. Übersehen ${sum.uebersehen}, Widersprüche ${sum.widerspruch}, zusätzlich gefunden ${sum.zusaetzlich}.`, '', ...zeilen);
z.push('## Übersetzung aller Arbeitsplätze', '', `${fall.stationen.length} Arbeitsplätze übersetzt, ${ohneSchritt.length} ohne verwertbare Tätigkeit: ${ohneSchritt.join(', ')}.`, '');
const notizen = uebersetzung.filter(u => u.notiz.length);
const zaehl = new Map(); for (const u of notizen) for (const n of u.notiz) zaehl.set(n, (zaehl.get(n) || 0) + 1);
z.push('Häufigste Hinweise der Übersetzung:', '', ...[...zaehl.entries()].sort((a, c) => c[1] - a[1]).slice(0, 25).map(([n, k]) => `- ${n} (${k}×)`));
fs.writeFileSync(path.join(ausOrdner, 'abgleich.md'), z.join('\n') + '\n');
console.log(`${fall.stationen.length} Plätze übersetzt, ${vorschlaege.length} Vorschlagszeilen. Trefferquote ${quote} % (mit Nachfrage ${quoteMitOffen} %), übersehen ${sum.uebersehen}, Widerspruch ${sum.widerspruch}, zusätzlich ${sum.zusaetzlich}.`);
