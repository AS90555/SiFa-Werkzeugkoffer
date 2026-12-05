#!/usr/bin/env python3
"""Prüft eine erzeugte GBU-Excel gegen ihre Vorlage.

  python3 bruecke/pruefen.py <Vorlage.xlsx> <Erzeugt.xlsx>

Geprüft wird: jede XML-Datei lesbar, keine Beziehung ins Leere; Blätter ohne Tabelle unverändert in ihren Formeln;
in jeder Tabelle trägt jede Datenzeile die Formeln der Vorlage; Auswahllisten und bedingte Formate gleich viele
und auf die ganze Tabelle ausgedehnt.
"""
import sys, os, re, glob, zipfile, tempfile
from lxml import etree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx_tabelle import Mappe, spalte_buchst


def auspacken(x):
    d = tempfile.mkdtemp(); zipfile.ZipFile(x).extractall(d); return d


A, B = auspacken(sys.argv[1]), auspacken(sys.argv[2])
fehler = []
for p in glob.glob(f'{B}/**/*', recursive=True):
    if p.endswith(('.xml', '.rels', '.vml')):
        try: etree.parse(p)
        except Exception as e: fehler.append(f'XML kaputt: {os.path.relpath(p, B)}: {e}')
for rel in glob.glob(f'{B}/**/*.rels', recursive=True):
    basis = os.path.dirname(os.path.dirname(rel))
    for ziel, modus in re.findall(r'Target="([^"]+)"(?: TargetMode="(\w+)")?', open(rel, encoding='utf-8').read()):
        if modus == 'External': continue
        q = os.path.normpath(os.path.join(B, ziel.lstrip('/')) if ziel.startswith('/') else os.path.join(basis, ziel))
        if not os.path.exists(q): fehler.append(f'Beziehung ins Leere: {ziel}')
ma, mb = Mappe(A), Mappe(B)
ta, tb = ma.tabellen(), mb.tabellen()
if set(ta) != set(tb): fehler.append(f'Tabellen verschieden: {set(ta) ^ set(tb)}')
blaetter_mit_tab = {v['blatt'] for v in tb.values()}
for p in glob.glob(f'{A}/xl/worksheets/sheet*.xml'):
    rel = os.path.relpath(p, A)
    xa, xb = open(p, encoding='utf-8').read(), open(os.path.join(B, rel), encoding='utf-8').read()
    zahl = lambda x, m: len(re.findall(m, x))
    for was, muster in (('Auswahllisten', r'<dataValidation |<x14:dataValidation '), ('bedingte Formate', r'<cfRule |<x14:cfRule '),
                        ('zusammengefasste Zellen', r'<mergeCell ')):
        if zahl(xa, muster) != zahl(xb, muster): fehler.append(f'{rel}: {was} {zahl(xa, muster)} -> {zahl(xb, muster)}')
    if rel not in blaetter_mit_tab:
        F = r'<f(?: [^>]*)?/>|<f(?: [^>]*[^/])?>.*?</f>'
        fa = re.findall(F, xa, re.S); fb = re.findall(F, xb, re.S)
        if fa != fb: fehler.append(f'{rel}: Formeln außerhalb von Tabellen verändert')
for name in tb:
    t = mb.tabelle(name); x = mb.lies(t.blatt)
    vorlage = Mappe(A).tabelle(name)
    xv = ma.lies(vorlage.blatt)
    zv = re.search(r'<row r="%d"[^>]*>(.*?)</row>' % (vorlage.r1 + 1), xv, re.S)
    soll = {}
    spalten = {spalte_buchst(c) for c in range(t.c1, t.c2 + 1)}
    for c, f in re.findall(r'<c r="([A-Z]+)\d+"[^>]*?>(?:<f(?: [^>]*[^/])?>(.*?)</f>)', zv.group(1) if zv else '', re.S):
        if c in spalten: soll[c] = f
    zeilen = {int(r): z for r, z in re.findall(r'<row r="(\d+)"[^>]*>(.*?)</row>', x, re.S)}
    for r in range(t.r1 + 1, t.r2 + 1):
        ist = dict(re.findall(r'<c r="([A-Z]+)%d"[^>]*?>(?:<f(?: [^>]*[^/])?>(.*?)</f>)' % r, zeilen.get(r, '')))
        for c, f in soll.items():
            if ist.get(c) != f: fehler.append(f'{name} Zeile {r} Spalte {c}: Formel fehlt oder weicht ab'); break
    for sq in re.findall(r'sqref="([^"]*)"', x) + re.findall(r'<xm:sqref>([^<]*)</xm:sqref>', x):
        for a, ra, b, rb in re.findall(r'([A-Z]+)(\d+):([A-Z]+)(\d+)', sq):
            if int(ra) == t.r1 + 1 and int(rb) < t.r2 and t.c1 <= sum((ord(ch) - 64) * 26 ** i for i, ch in enumerate(reversed(a))) <= t.c2:
                fehler.append(f'{name}: Bereich {a}{ra}:{b}{rb} endet nicht am Tabellenende {t.r2}')
print(f'{len(tb)} Tabellen geprüft.')
print('\n'.join(fehler[:30]) if fehler else 'Keine Abweichung gefunden.')
sys.exit(1 if fehler else 0)
