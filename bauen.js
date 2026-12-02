#!/usr/bin/env node
'use strict';
// Baut das Werkzeug als eine Datei: dist/Aufnahme.html (zum Doppelklicken) und dist/artifact.html (zum Veröffentlichen).
const fs = require('fs'); const path = require('path'); const w = __dirname; const lies = p => fs.readFileSync(path.join(w, p), 'utf8');
const bib = {}; for (const n of ['merkmale', 'angaben', 'stammdaten', 'quellen', 'gefaehrdungen', 'faktoren', 'regeln', 'pflichten', 'woerterbuch', 'maengel', 'bewertung']) if (n !== 'bewertung' || fs.existsSync(path.join(w, 'bibliothek/bewertung.json'))) bib[n] = JSON.parse(lies(`bibliothek/${n}.json`));
require('./kern/laden').ladeBibliothek(path.join(w, 'bibliothek')); // bricht bei Fehlern ab
const modul = (n) => `(function(){const module={exports:{}};const require=function(x){if(x==='./laden')return KERN.laden;if(x==='./auswerten')return KERN.auswerten;return {};};${lies(`kern/${n}.js`).replace(/^#!.*\n/, '').replace("'use strict';", '')};return module.exports;})()`;
// Offene Freigabe-Pakete für das Freigabe-Pult (nur lesen; eingetragen wird erst auf Andres Wort im Gespräch).
const FREIGABE = fs.readdirSync(path.join(w, 'freigabe')).filter(x => /^F\d{3}\.json$/.test(x)).sort().map(x => ({ j: JSON.parse(lies('freigabe/' + x)), md: lies('freigabe/' + x.replace('.json', '.md')) })).filter(x => x.j.status === 'offen').map(x => ({ paket: x.j.paket, md: x.md }));
const stand = new Date().toISOString().slice(0, 10).split('-').reverse().join('.');
const js = `const KERN={};KERN.laden=${modul('laden')};KERN.auswerten=${modul('auswerten')};KERN.dokumente=${modul('dokumente')};KERN.diktat=${modul('diktat')};\nconst BIBLIOTHEK=${JSON.stringify(bib)};\nconst FREIGABE=${JSON.stringify(FREIGABE).replace(/</g, '\\u003c')};\nconst BEISPIELFALL=${JSON.stringify(JSON.parse(lies('faelle/fensterwerk.json')))};\nconst STAND=${JSON.stringify(stand)};\n${lies('werkzeug/app.js')}`.replace(/<\/script/g, '<\\/script');
const koerper = `<title>Sifa-Werkzeugkoffer Aufnahme</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600&display=swap">\n<style>\n${lies('werkzeug/app.css')}</style>\n<header class="kopf"><div class="innen" id="kopf"></div></header>\n<main class="innen" id="inhalt"></main>\n<script>\n${js}\n</script>\n`;
fs.mkdirSync(path.join(w, 'dist'), { recursive: true });
fs.writeFileSync(path.join(w, 'dist/artifact.html'), koerper); // nur zum Veröffentlichen, nicht im Repo
fs.writeFileSync(path.join(w, 'dist/Aufnahme.html'), `<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style></head><body>\n${koerper}</body></html>`);
console.log('gebaut', (koerper.length / 1024).toFixed(0) + ' KB');
