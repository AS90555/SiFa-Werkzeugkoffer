#!/usr/bin/env node
'use strict';
// Der Vorrat an Aufträgen für erfundene Arbeitsplätze (lernen/abdeckung.json).
//   node lernen/vorrat.js stand                 freie Aufträge zählen
//   node lernen/vorrat.js auftrag [Anzahl]      Auftragsdatei für den Vorratsplaner schreiben
//   node lernen/vorrat.js uebernehmen           Vorschlag prüfen und gültige Aufträge anfügen
// Schranken: nur Feld BGHM, Gruppen t01 bis t10, Faktoren 1 bis 11, kein Paar aus Branche und Bereich doppelt,
// keine Firmenbezeichnungen, höchstens 60 Aufträge auf einmal.
const fs = require('fs'); const path = require('path');
const W = path.join(__dirname, '..'); const DATEI = path.join(__dirname, 'abdeckung.json');
const ORDNER = path.join(__dirname, 'vorrat'); const VORSCHLAG = path.join(ORDNER, 'vorschlag.json'); const AUFTRAG = path.join(ORDNER, 'auftrag.md');
const lies = p => JSON.parse(fs.readFileSync(p, 'utf8'));
const GRUPPEN = Array.from({ length: 10 }, (_, i) => 't' + String(i + 1).padStart(2, '0'));
const schluessel = a => `${a.branche}|${a.bereich}`.toLowerCase().replace(/\s+/g, ' ').trim();
const FIRMA = /\b(gmbh|ag|kg|ohg|gbr|ug|e\.\s?k\.|& co|inc|ltd)\b/i;

function frei(abd = lies(DATEI)) { return abd.auftraege.filter(x => !x.genutzt && x.feld === 'bghm').length; }

// Die Datei behält ihr Format: ein Auftrag je Zeile.
function schreibeAbdeckung(abd) {
  fs.writeFileSync(DATEI, `{\n "hinweis": ${JSON.stringify(abd.hinweis)},\n "auftraege": [\n${abd.auftraege.map(a => '  ' + JSON.stringify(a)).join(',\n')}\n ]\n}\n`);
}

function auftrag(anzahl = 48) {
  const abd = lies(DATEI); const bghm = abd.auftraege.filter(x => x.feld === 'bghm');
  const jeGruppe = Object.fromEntries(GRUPPEN.map(g => [g, bghm.filter(x => x.gruppe === g).length]));
  const themen = lies(path.join(__dirname, 'offene-themen.json'));
  const F = lies(path.join(W, 'bibliothek', 'faktoren.json')).faktoren;
  fs.mkdirSync(ORDNER, { recursive: true }); if (fs.existsSync(VORSCHLAG)) fs.unlinkSync(VORSCHLAG);
  fs.writeFileSync(AUFTRAG, [`# Auftrag Vorrat`, '', `Lies zuerst deine Arbeitsanweisung vollständig: \`${path.join(W, 'agenten', 'vorratsplaner.md')}\``, '',
    `- Schlage **${anzahl}** neue Aufträge vor.`, `- Schreibe sie nach: \`${VORSCHLAG}\``,
    `- Prüfe sie mit: \`cd ${W} && node lernen/vorrat.js uebernehmen --probe\` und bessere nach, bis dort „in Ordnung“ steht.`, '',
    '## Gruppen und bisherige Zahl der Aufträge', '', ...GRUPPEN.map(g => `- ${g}: ${jeGruppe[g]}`), '',
    '## Die elf Gefährdungsfaktoren', '', ...F.map(f => `${f.nr}. ${f.name}`), '',
    `## Vorgemerkte Themen, die einen zweiten Fall brauchen (${themen.length})`, '', ...themen.map(t => `- ${t.thema}`), '',
    '## Schon vorhanden (Branche: Bereich), nicht wiederholen', '', ...bghm.map(a => `- ${a.branche}: ${a.bereich}`), '',
    'Ändere nichts außer deiner Vorschlagsdatei. Antworte am Ende nur mit einer Zeile: Zahl der Aufträge, davon zu vorgemerkten Themen.', ''].join('\n'));
  return AUFTRAG;
}

function pruefe(vorschlag, abd) {
  const da = new Set(abd.auftraege.map(schluessel)); const themen = new Set(lies(path.join(__dirname, 'offene-themen.json')).map(t => t.thema));
  const gut = [], fehler = [];
  const liste = Array.isArray(vorschlag && vorschlag.auftraege) ? vorschlag.auftraege : null; if (!liste) return { gut, fehler: ['Die Datei braucht eine Liste „auftraege“.'] };
  if (liste.length > 60) fehler.push(`Zu viele Aufträge (${liste.length}), höchstens 60.`);
  liste.slice(0, 60).forEach((a, i) => { const f = []; const n = `Auftrag ${i + 1}`;
    if (!GRUPPEN.includes(a.gruppe)) f.push('gruppe muss t01 bis t10 sein');
    for (const k of ['branche', 'bereich']) if (typeof a[k] !== 'string' || a[k].trim().length < 4 || a[k].length > 80) f.push(`${k} fehlt oder ist zu lang`);
    if (!Array.isArray(a.faktoren) || !a.faktoren.length || a.faktoren.length > 4 || a.faktoren.some(x => !Number.isInteger(x) || x < 1 || x > 11)) f.push('faktoren: ein bis vier Nummern von 1 bis 11');
    if (FIRMA.test(`${a.branche} ${a.bereich}`)) f.push('enthält eine Firmenbezeichnung');
    if (a.thema != null && !themen.has(a.thema)) f.push('thema steht nicht in offene-themen.json');
    if (!f.length && da.has(schluessel(a))) f.push('Branche und Bereich gibt es schon');
    if (f.length) fehler.push(`${n} (${a.branche || '?'}: ${a.bereich || '?'}): ${f.join('; ')}`); else { da.add(schluessel(a)); gut.push(a); } });
  return { gut, fehler };
}

function uebernehmen({ probe = false } = {}) {
  if (!fs.existsSync(VORSCHLAG)) throw new Error('Kein Vorschlag unter ' + VORSCHLAG);
  const abd = lies(DATEI); let v; try { v = lies(VORSCHLAG); } catch (x) { throw new Error('Der Vorschlag ist kein gültiges JSON: ' + x.message); }
  const { gut, fehler } = pruefe(v, abd);
  if (probe) { if (fehler.length) { console.log('Noch zu bessern:'); fehler.forEach(x => console.log('- ' + x)); } else console.log(`in Ordnung: ${gut.length} Aufträge.`); return { gut, fehler }; }
  let nr = Math.max(...abd.auftraege.map(a => Number(a.id.slice(1)))) + 1;
  for (const a of gut) abd.auftraege.push({ id: 'a' + String(nr++).padStart(3, '0'), gruppe: a.gruppe, branche: a.branche.trim(), bereich: a.bereich.trim(), faktoren: a.faktoren, ...(a.thema ? { thema: a.thema } : {}), genutzt: null, feld: 'bghm' });
  schreibeAbdeckung(abd); fs.renameSync(VORSCHLAG, path.join(ORDNER, `vorschlag-${new Date().toISOString().slice(0, 10)}-${Date.now().toString(36)}.json`));
  console.log(`Vorrat aufgefüllt: ${gut.length} neue Aufträge, ${fehler.length} abgelehnt. Frei jetzt: ${frei(abd)}.`); fehler.forEach(x => console.log('- abgelehnt: ' + x));
  return { gut, fehler };
}

module.exports = { frei, auftrag, pruefe, uebernehmen };
if (require.main === module) {
  const [befehl, x] = process.argv.slice(2);
  try { if (befehl === 'stand') console.log(`Frei im Feld BGHM: ${frei()}`);
    else if (befehl === 'auftrag') console.log(auftrag(Number(x) || 48));
    else if (befehl === 'uebernehmen') uebernehmen({ probe: process.argv.includes('--probe') });
    else console.log('Befehle: stand, auftrag [Anzahl], uebernehmen [--probe]'); } catch (e) { console.error(e.message); process.exit(1); }
}
