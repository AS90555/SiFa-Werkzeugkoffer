#!/usr/bin/env node
'use strict';
// Die Lern-Routine: ein ganzer Durchgang ohne Rückfrage, gedacht für die geplante Aufgabe (Mo, Mi, Fr nachts).
//   1. Vorrat auffüllen, wenn weniger als 40 freie Arbeitsplätze da sind (Agent Vorratsplaner)
//   2. ein Selbstlern-Zyklus (lernen/zyklus.js: zwei Lernrunden, eine Prüfrunde, Lückenschluss mit Schranken)
//   3. Beleg-Lauf für Regeln, die noch nie geprüft wurden (Prüfer und Gegenprüfer, Übernahme nur doppelt belegt)
//   4. Freigabe-Paket und Listen für Andre erneuern
//   5. Bericht, Lernbuch, Leitstand, Sichern, eine Zeile für die Nachricht aufs Handy
// Freigaben setzt die Routine nie. Die Bremse hält das Lernen an, wenn die Qualität fällt; lösen darf sie nur Andre.
//   node lernen/routine.js start     neuen Durchgang anlegen (oder den offenen fortsetzen)
//   node lernen/routine.js weiter    weitermachen; nennt die zu startenden Agenten, bis FERTIG erscheint
//   node lernen/routine.js stand     nur anzeigen
//   node lernen/routine.js bremse-loesen   nur nach Andres ausdrücklichem Wort
const fs = require('fs'); const path = require('path'); const { execFileSync } = require('child_process');
const W = path.join(__dirname, '..'); const ORDNER = path.join(__dirname, 'routinen'); const BREMSE = path.join(__dirname, 'bremse.json');
const lies = p => JSON.parse(fs.readFileSync(p, 'utf8')); const gibt = p => fs.existsSync(p);
const schreib = (p, d) => fs.writeFileSync(p, typeof d === 'string' ? d : JSON.stringify(d, null, 1) + '\n');
const heute = () => process.env.HEUTE || new Date().toISOString().slice(0, 10); const de = d => d.split('-').reverse().join('.');
const run = (prog, ...a) => execFileSync(prog, a, { cwd: W, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], maxBuffer: 64 << 20 });
const node = (...a) => run('node', ...a);
const MODELLE = lies(path.join(__dirname, 'modelle.json')); const { ORT } = require('../beleg/text');
// Belegte, aber noch nicht freigegebene Regeln und Pflichten. Wächst der Stau über die Grenze, lernt die Routine nicht weiter.
const STAU_MAX = 100;
// Regeln ohne Beleg: Fallen die Beleg-Läufe aus, darf die Bibliothek nicht unbelegt weiterwachsen.
const ENTWURF_MAX = 80;
const ohneBeleg = () => lies(path.join(W, 'bibliothek', 'regeln.json')).filter(x => x.beleg !== 'geprueft').length;
function freigabeStau() { const bib = n => lies(path.join(W, 'bibliothek', n + '.json'));
  return [...bib('regeln'), ...bib('pflichten')].filter(x => x.beleg === 'geprueft' && x.freigabe !== 'geprueft').length; }
const VORRAT_MIN = 40, VORRAT_NEU = 48, BELEG_MAX = 40, JE_PAKET = 5;
const START = datei => `Lies die Datei ${datei} und führe den dort beschriebenen Auftrag vollständig aus. Der Auftrag ist auf Deutsch und stammt vom Projektleiter. Lies die darin genannte Arbeitsanweisung vollständig und halte dich genau an sie und an die Ausgabedateien. Benutze nur: Dateien lesen, Dateien schreiben und die im Auftrag genannten Befehle. Kein Internet, keine Erinnerungen, keine geplanten Aufgaben, kein send_later und keine Zeitpläne, keine weiteren Agenten. Lies und ändere nur, was der Auftrag erlaubt. Antworte am Ende nur mit den verlangten Zeilen.`;

function sichern(text) {
  const git = (...a) => run('git', '-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com', ...a);
  try { git('add', '-A'); if (!git('status', '--porcelain').trim()) return; git('commit', '-q', '-m', text + (process.env.COMMIT_ZUSATZ ? '\n\n' + process.env.COMMIT_ZUSATZ : ''));
    try { git('pull', '-q', '--rebase'); git('push', '-q', 'origin', 'HEAD'); } catch (x) { console.log('HINWEIS: Sichern auf dem Server ging nicht: ' + String(x.stderr || x.message).split('\n')[0]); } }
  catch (x) { console.log('HINWEIS: Sichern ging nicht: ' + String(x.stderr || x.message).split('\n')[0]); }
}
const aktuell = () => { if (!gibt(ORDNER)) return null; const l = fs.readdirSync(ORDNER).filter(x => /^L\d{3}\.json$/.test(x)).sort(); return l.length ? lies(path.join(ORDNER, l[l.length - 1])) : null; };
const speichern = r => schreib(path.join(ORDNER, r.id + '.json'), r);
const regelwerkDa = () => gibt(ORT) && fs.readdirSync(ORT).some(d => fs.statSync(path.join(ORT, d)).isDirectory());

function start() {
  const a = aktuell(); if (a && !a.fertig) { console.log(`Durchgang ${a.id} läuft noch. Weiter mit: node lernen/routine.js weiter`); return a; }
  fs.mkdirSync(ORDNER, { recursive: true }); const id = 'L' + String(fs.readdirSync(ORDNER).filter(x => /^L\d{3}\.json$/.test(x)).length + 1).padStart(3, '0');
  const r = { id, begonnen: heute(), schritt: 'vorrat', notizen: [], vorrat: null, zyklus: null, beleglauf: null, fertig: false };
  const offenB = ohneBeleg(); if (!gibt(BREMSE) && offenB > ENTWURF_MAX) { r.notizen.push(`Beleg-Stau: ${offenB} Regeln ohne Beleg (Grenze ${ENTWURF_MAX}). Gelernt wird erst wieder, wenn Beleg-Läufe aufgeholt haben.`); r.schritt = 'belege'; }
  else { const stau = freigabeStau(); if (!gibt(BREMSE) && stau > STAU_MAX) { r.notizen.push(`Freigabe-Stau: ${stau} belegte Einträge warten auf Andres Freigabe (Grenze ${STAU_MAX}). Gelernt wird wieder, wenn er nachgekommen ist. Belege und Listen laufen weiter.`); r.schritt = 'belege'; } }
  if (gibt(BREMSE)) { r.notizen.push(`Bremse angezogen seit ${de(lies(BREMSE).seit)}: ${lies(BREMSE).grund} Gelernt wird erst wieder, wenn Andre sie löst. Belege und Freigabe-Listen laufen weiter.`); r.schritt = 'belege'; }
  speichern(r); console.log(`Durchgang ${id} angelegt. Weiter mit: node lernen/routine.js weiter`); return r;
}

const warten = (text, dateien, modell) => { console.log(`WARTEN: ${text}. Starte diese Agenten gleichzeitig, jeden mit dem genannten Modell und genau diesem Auftrag. Danach wieder: node lernen/routine.js weiter`);
  for (const d of dateien) console.log(`AGENT modell=${modell} auftrag="${START(d)}"`); };

// Bremse: zwei Prüfrunden hintereinander unter 80 % oder eine Stichprobe mit weniger als 7 von 10 bestätigten Treffern.
function bremsePruefen(r, z) {
  const verlauf = lies(path.join(__dirname, 'verlauf.json')); const pruef = verlauf.filter(v => v.art === 'pruef');
  const letzte = pruef[pruef.length - 1], vorige = pruef[pruef.length - 2]; const grund = [];
  if (letzte && letzte.quote < 80) { r.notizen.push(`Prüfrunde ${letzte.runde}: ${letzte.quote} %, unter dem Ziel von 80 %.`); if (vorige && vorige.quote < 80) grund.push(`Zwei Prüfrunden hintereinander unter 80 % (${vorige.runde}: ${vorige.quote} %, ${letzte.runde}: ${letzte.quote} %).`); }
  const nr = z.runden[z.runden.length - 1]; const sp = path.join(__dirname, 'runden', nr, 'stichprobe.json');
  if (gibt(sp)) { const e = lies(sp).eintraege || []; const ok = e.filter(x => x.urteil === 'bestaetigt').length; if (e.length >= 5 && ok / e.length < 0.7) grund.push(`Stichprobe ${nr}: nur ${ok} von ${e.length} Treffer-Urteilen bestätigt, der Schiedsrichter wertet zu großzügig.`); }
  if (grund.length) { schreib(BREMSE, { seit: heute(), grund: grund.join(' '), durchgang: r.id }); r.notizen.push('**Bremse angezogen:** ' + grund.join(' ') + ' Bis Andre sie löst, lernt die Routine nicht weiter.'); }
}

function weiter() {
  let r = aktuell(); if (!r || r.fertig) r = start();
  for (let schutz = 0; schutz < 50; schutz++) {
    if (r.schritt === 'vorrat') {
      const { frei, auftrag, uebernehmen } = require('./vorrat'); const v = path.join(__dirname, 'vorrat', 'vorschlag.json');
      if (gibt(v)) { const e = uebernehmen(); r.vorrat = { neu: e.gut.length, abgelehnt: e.fehler.length }; r.schritt = 'zyklus'; speichern(r); sichern(`${r.id}: Vorrat aufgefüllt (${e.gut.length} Aufträge)`); continue; }
      if (frei() >= VORRAT_MIN) { r.schritt = 'zyklus'; speichern(r); continue; }
      r.versuche = (r.versuche || 0) + 1; if (r.versuche > 3) { r.notizen.push('Der Vorratsplaner hat dreimal keinen Vorschlag geliefert. Zyklus läuft mit dem Rest.'); r.schritt = 'zyklus'; speichern(r); continue; }
      const d = auftrag(VORRAT_NEU); speichern(r); sichern(`${r.id}: Vorrat wird aufgefüllt`); warten('Vorrat auffüllen', [d], MODELLE.vorratsplaner || 'sonnet'); return;
    }
    if (r.schritt === 'zyklus') {
      const zy = path.join(__dirname, 'zyklen'); const liste = gibt(zy) ? fs.readdirSync(zy).filter(x => /^Z\d{3}\.json$/.test(x)).sort() : [];
      let z = liste.length ? lies(path.join(zy, liste[liste.length - 1])) : null;
      if (!r.zyklus) { if (!z || z.fertig || z.angehalten) { node('lernen/zyklus.js', 'neu'); z = lies(path.join(zy, fs.readdirSync(zy).filter(x => /^Z\d{3}\.json$/.test(x)).sort().pop())); } r.zyklus = z.id; speichern(r); }
      const aus = node('lernen/zyklus.js', 'weiter'); z = lies(path.join(zy, r.zyklus + '.json'));
      if (/^FERTIG/m.test(aus) || z.fertig) { bremsePruefen(r, z); r.schritt = 'belege'; speichern(r); continue; }
      if (/^ANGEHALTEN/m.test(aus) || z.angehalten) { r.notizen.push(`Zyklus ${z.id} angehalten: ${z.angehalten}`); r.schritt = 'belege'; speichern(r); continue; }
      console.log(aus.replace(/node lernen\/zyklus\.js weiter/g, 'node lernen/routine.js weiter').trim()); return;
    }
    if (r.schritt === 'belege') {
      if (!r.beleglauf) {
        if (!regelwerkDa()) try { run('git', 'clone', '-q', '--depth', '1', 'https://github.com/AS90555/andr-schenkelberger', ORT); } catch (x) { r.notizen.push('Regelwerkstexte holen ging nicht: ' + String(x.stderr || x.message).split('\n')[0]); }
        if (!regelwerkDa()) { r.notizen.push(`Beleg-Lauf ausgelassen: Die Regelwerkstexte fehlen in dieser Umgebung (${ORT}).`); r.schritt = 'freigabe'; speichern(r); continue; }
        const aus = node('beleg/vorbereiten.js', '--regeln', String(BELEG_MAX), '--pflichten', '6', '--jepaket', String(JE_PAKET));
        const m = /^(B\d{3}):/m.exec(aus); if (!m) { r.notizen.push('Beleg-Lauf: ' + aus.trim().split('\n')[0]); r.schritt = 'freigabe'; speichern(r); continue; }
        r.beleglauf = m[1]; speichern(r); sichern(`${r.id}: Beleg-Lauf ${m[1]} vorbereitet`);
      }
      const o = path.join(W, 'beleg', 'laeufe', r.beleglauf); const auftr = fs.readdirSync(path.join(o, 'auftraege')).sort();
      const fehlt = auftr.filter(a => !gibt(path.join(o, 'berichte', a.replace(/\.md$/, '.json'))));
      if (fehlt.length) { r.belegVersuche = (r.belegVersuche || 0) + 1;
        if (r.belegVersuche > 3) { r.notizen.push(`Beleg-Lauf ${r.beleglauf}: ${fehlt.length} Berichte fehlen nach drei Versuchen; übernommen wird, was doppelt vorliegt.`); }
        else { speichern(r); warten(`Beleg-Lauf ${r.beleglauf}`, fehlt.map(a => path.join(o, 'auftraege', a)), MODELLE.belegpruefer || 'sonnet'); return; } }
      const erg = node('beleg/zusammenfuehren.js', r.beleglauf, '--uebernehmen'); r.belegErgebnis = erg.trim().split('\n').filter(x => x.trim()).slice(-3).join(' ');
      try { run('npm', 'test', '--silent'); } catch (x) { r.notizen.push('Nach der Beleg-Übernahme schlagen Tests fehl. Bitte prüfen: ' + String(x.stdout || '').split('\n').filter(l => /not ok/.test(l)).slice(0, 3).join(' ')); }
      r.schritt = 'freigabe'; speichern(r); sichern(`${r.id}: Beleg-Lauf ${r.beleglauf} übernommen`); continue;
    }
    if (r.schritt === 'freigabe') {
      for (const s of ['freigabe/ohne-fundstelle.js', 'freigabe/regeln-ohne-beleg.js']) try { node(s); } catch (x) { r.notizen.push(`${s} lief nicht: ${String(x.stderr || x.message).split('\n')[0]}`); }
      try { const aus = node('freigabe/paket.js', '--anzahl', '30').trim(); const m = /^(F\d{3})/m.exec(aus) || /(F\d{3})/.exec(aus); r.freigabe = m ? m[1] : null; } catch (x) { r.notizen.push('Freigabe-Paket: ' + String(x.stderr || x.message).split('\n')[0]); }
      try { node('bauen.js'); } catch (x) { r.notizen.push('Bauen ging nicht: ' + String(x.stderr || x.message).split('\n')[0]); }
      r.schritt = 'bericht'; speichern(r); continue;
    }
    if (r.schritt === 'bericht') { bericht(r); r.fertig = true; r.beendet = heute(); speichern(r); node('lernen/leitstand.js'); sichern(`${r.id}: Durchgang abgeschlossen`);
      console.log(`FERTIG: Durchgang ${r.id}. Bericht: lernen/routinen/${r.id}.md`); console.log('NACHRICHT: ' + r.nachricht); return; }
    throw new Error('Unbekannter Schritt ' + r.schritt);
  }
}

function bericht(r) {
  const { belegstand } = require('../beleg/stand'); const bib = n => lies(path.join(W, 'bibliothek', n + '.json'));
  const bs = belegstand(bib('regeln'), bib('pflichten')); const regeln = bib('regeln');
  const fr = regeln.filter(x => x.freigabe === 'geprueft').length;
  const wartet = fs.readdirSync(path.join(W, 'freigabe')).filter(x => /^F\d{3}\.json$/.test(x)).map(x => lies(path.join(W, 'freigabe', x))).filter(p => p.status === 'offen');
  const wartetN = wartet.reduce((n, p) => n + p.eintraege.length, 0);
  const z = r.zyklus && gibt(path.join(__dirname, 'zyklen', r.zyklus + '.json')) ? lies(path.join(__dirname, 'zyklen', r.zyklus + '.json')) : null;
  const verlauf = lies(path.join(__dirname, 'verlauf.json')); const zr = z ? z.runden.map(n => verlauf.find(v => v.runde === n)).filter(Boolean) : [];
  const neu = { stammdaten: 0, woerter: 0, regeln: 0, gefaehrdungen: 0, merkmale: 0 };
  if (z) for (const n of z.runden) { const u = path.join(__dirname, 'runden', n, 'uebernahme.json'); if (gibt(u)) for (const [k, l] of Object.entries(lies(u).uebernommen || {})) if (k in neu) neu[k] += l.length; }
  const pruef = zr.find(v => v.art === 'pruef');
  const zeilen = [`# Durchgang ${r.id}`, '', `Begonnen ${de(r.begonnen)}, beendet ${de(heute())}.`, '',
    '## Gelernt', '', z ? `Zyklus ${z.id}: ${zr.map(v => `${v.runde} ${v.art === 'pruef' ? 'Prüfrunde' : 'Lernrunde'} ${v.quote} %`).join(', ')}.` : 'Kein Zyklus in diesem Durchgang.',
    z ? `Neu in der Bibliothek (alles Entwurf): ${neu.regeln} Regeln, ${neu.gefaehrdungen} Gefährdungen, ${neu.stammdaten} Stammdaten, ${neu.woerter} Wörter, ${neu.merkmale} Merkmale. Bericht: \`lernen/zyklen/${z.id}.md\`.` : '',
    r.vorrat ? `Vorrat: ${r.vorrat.neu} neue Arbeitsplätze, ${r.vorrat.abgelehnt} abgelehnt.` : '', '',
    '## Belegt', '', r.beleglauf ? `Beleg-Lauf ${r.beleglauf}: ${r.belegErgebnis || ''}` : 'Kein Beleg-Lauf.', `Stand: ${bs.regeln.doppelt} von ${bs.regeln.alle} Regeln und ${bs.pflichten.doppelt} von ${bs.pflichten.alle} Pflichten doppelt belegt; ${fr} Regeln freigegeben.`, '',
    '## Wartet auf Andre', '', wartet.length ? `Freigabe: ${wartetN} Einträge in ${wartet.map(p => p.paket || '').filter(Boolean).join(', ') || wartet.length + ' Paketen'}.` : 'Keine Freigabe offen.',
    'Listen: `freigabe/Regeln-ohne-Beleg.md`, `freigabe/Massnahmen-ohne-Fundstelle.md`.', gibt(BREMSE) ? `**Bremse angezogen:** ${lies(BREMSE).grund}` : '', '',
    ...(r.notizen.length ? ['## Hinweise', '', ...r.notizen.map(n => '- ' + n), ''] : [])];
  schreib(path.join(ORDNER, r.id + '.md'), zeilen.filter((x, i, a) => !(x === '' && a[i - 1] === '')).join('\n'));
  const belegAus = r.notizen.some(n => /Beleg-Lauf ausgelassen|Regelwerkstexte holen ging nicht/.test(n)); const stauText = r.notizen.find(n => /Stau:/.test(n));
  r.nachricht = [`Werkzeugkoffer ${r.id}:`, belegAus ? 'ACHTUNG: Belege ausgefallen, Regelwerkstexte fehlten.' : '', stauText ? stauText.split('.')[0] + '.' : '', pruef ? `Prüfrunde ${pruef.quote} %.` : (z ? '' : 'Kein Lernzyklus.'), z ? `${neu.regeln} neue Regeln, ${neu.stammdaten} Stammdaten.` : '',
    `${bs.regeln.doppelt}/${bs.regeln.alle} Regeln belegt.`, wartetN ? `${wartetN} Einträge warten auf deine Freigabe.` : '', gibt(BREMSE) ? 'BREMSE angezogen, bitte ansehen.' : ''].filter(Boolean).join(' ');
  const lb = path.join(W, 'LERNBUCH.md'); fs.appendFileSync(lb, `- **${de(heute())}:** Routine ${r.id}: ${r.nachricht.replace(/^Werkzeugkoffer \S+ /, '')}${r.notizen.length ? ' Hinweise: ' + r.notizen.join(' ') : ''}\n`);
}

if (require.main === module) {
  const befehl = process.argv[2];
  try { if (befehl === 'start') start(); else if (befehl === 'weiter') weiter();
    else if (befehl === 'stand') { const r = aktuell(); console.log(r ? `${r.id}: Schritt ${r.schritt}${r.fertig ? ', fertig' : ''}` : 'Noch kein Durchgang.'); if (gibt(BREMSE)) console.log('Bremse: ' + lies(BREMSE).grund); }
    else if (befehl === 'bremse-loesen') { if (gibt(BREMSE)) { fs.renameSync(BREMSE, path.join(ORDNER, `bremse-geloest-${heute()}.json`)); console.log('Bremse gelöst.'); } else console.log('Keine Bremse angezogen.'); }
    else console.log('Befehle: start, weiter, stand, bremse-loesen'); } catch (x) { console.error(x.message); process.exit(1); }
}
module.exports = { weiter, start };
