'use strict';
// Erkennt in einem diktierten Text die Begriffe, die das Wörterbuch kennt, und macht daraus Vorschläge für den Arbeitsplatz.
// Ohne KI, nur das Wörterbuch. Die Vorschläge übernimmt die Fachkraft selbst; nichts wird von allein eingetragen.
// Ein Satz mit Verneinung („kein“, „nicht“, „ohne“) wird markiert, weil das Wörterbuch eine Verneinung nicht versteht.

const VERNEINUNG = /\b(kein|keine|keinen|keinem|keiner|nicht|ohne|nie)\b/i;

function saetze(text) {
  return String(text || '').split(/(?<=[.!?;])\s+|\n+/).map(s => s.trim()).filter(Boolean);
}

// Die Wörter eines Eintrags, die im Satz vorkommen; das längste zuerst, damit „Formatkreissäge“ vor „Kreissäge“ steht.
function fund(satz, eintrag) {
  const klein = satz.toLowerCase();
  return [...eintrag.worte].sort((a, b) => b.length - a.length).find(w => klein.includes(w.toLowerCase())) || null;
}

function erkenne(b, text) {
  const ergebnis = [];
  for (const satz of saetze(text)) {
    const treffer = [];
    for (const e of b.woerterbuch) { const w = fund(satz, e); if (w) treffer.push({ wort: w, e }); }
    // Ein Wort, das ganz in einem längeren gefundenen Wort steckt, zählt nicht extra („säge“ in „Kreissäge“).
    const gilt = treffer.filter(t => !treffer.some(u => u !== t && u.wort.length > t.wort.length && u.wort.toLowerCase().includes(t.wort.toLowerCase())));
    if (!gilt.length) { ergebnis.push({ satz, erkannt: false }); continue; }
    const material = [...new Set(gilt.flatMap(t => t.e.material || []))];
    const umgebung = [...new Set(gilt.flatMap(t => t.e.umgebung || []))];
    const angaben = Object.assign({}, ...gilt.map(t => t.e.angabe || {}));
    const hinweise = [...new Set(gilt.map(t => t.e.hinweis).filter(Boolean))];
    const ausfOhneVorgang = gilt.filter(t => !t.e.vorgang && t.e.ausfuehrung).map(t => t.e.ausfuehrung);
    const schritte = []; const gesehen = new Set();
    for (const t of gilt.filter(x => x.e.vorgang)) {
      const ausfuehrung = t.e.ausfuehrung || (ausfOhneVorgang.length === 1 ? ausfOhneVorgang[0] : null);
      const k = `${t.e.vorgang}|${ausfuehrung}`; if (gesehen.has(k)) continue; gesehen.add(k);
      schritte.push({ vorgang: t.e.vorgang, ausfuehrung, material, wort: t.wort });
    }
    ergebnis.push({ satz, erkannt: true, woerter: [...new Set(gilt.map(t => t.wort))], schritte, material: schritte.length ? [] : material, umgebung, angaben, hinweise, verneinung: VERNEINUNG.test(satz) });
  }
  return ergebnis;
}

module.exports = { erkenne, saetze };
