#!/usr/bin/env python3
"""Schreibt die Vorschläge der Bibliothek als Importdatei für die GBU-Excel.

Aufruf: python3 bruecke/vorschlaege_xlsx.py <GBU_Fundamentstruktur.xlsx> <ziel.xlsx>
Die Original-Excel wird nur gelesen (welche GM-Zeile es je Platz und G-Nummer schon gibt).
Die Importdatei gehört nicht ins Repository.
"""
import json, sys, warnings, os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

warnings.filterwarnings('ignore')
HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
F = Font(name='Arial', size=10); FB = Font(name='Arial', size=10, bold=True); FT = Font(name='Arial', size=14, bold=True)


def main(original, ziel):
    v = json.load(open(os.path.join(WURZEL, 'ausgabe', 'bruecke', 'vorschlaege.json'), encoding='utf-8'))
    z = json.load(open(os.path.join(HIER, 'zuordnung.json'), encoding='utf-8'))
    fakt = {f['nr']: f['name'] for f in json.load(open(os.path.join(WURZEL, 'bibliothek', 'faktoren.json'), encoding='utf-8'))['faktoren']}
    wb0 = openpyxl.load_workbook(original)
    gm = {}
    for r in wb0['06_Gefährdungen_Maßnahmen'].iter_rows(min_row=2, values_only=True):
        if r[0] and r[1] and r[3]:
            gm.setdefault((r[1], r[3]), r[0])

    wb = openpyxl.Workbook()
    ws = wb.active; ws.title = 'Lies mich'
    text = [
        ('Bibliothek-Vorschläge für die GBU-Excel', FT),
        (f"Stand {v['stand']}, Bibliothek mit {v['bibliothek']}. Erzeugt aus dem anonymen Paket der GBU-Excel (ohne Namen).", F),
        ('', F),
        ('Was drin ist', FB),
        ('Blatt 24_Bibliothek_Vorschläge: je Arbeitsplatz, Gefährdung und Regel ein Vorschlag mit Maßnahmen und Quelle.', F),
        ('Blatt 04b_Faktoren: jede G-Nummer mit dem Gefährdungsfaktor nach DGUV Grundsatz 311-003 (elf Faktoren).', F),
        ('', F),
        ('Wie lesen', FB),
        ('Status „trifft zu“: die Bibliothek sieht die Gefährdung sicher. „offen“: sie fragt erst eine Angabe nach (Spalte Fehlende Angabe).', F),
        ('Beleg „geprueft“: zwei Prüfer haben die Fundstelle wörtlich bestätigt. Freigabe „geprueft“: von Andre freigegeben. Alles andere ist Entwurf.', F),
        ('Spalte „Zeile in 06“: vorhandene GM-Zeile für diesen Platz und diese G-Nummer, oder „fehlt“ – dann ist eine neue Zeile in 06 nötig.', F),
        ('Spalte „Bisher in 06“: Beurteilung in der Excel zum Stand des Pakets (ja, nein, werksweit ja, nicht beurteilt).', F),
        ('Alles ist Vorschlag. Was gilt, entscheidet die Fachkraft in Blatt 06.', F),
        ('', F),
        ('Einfügen in die GBU-Excel', FB),
        ('1. Beide Blätter in die GBU-Excel kopieren (Blatt verschieben/kopieren). Die Tabellen heißen tbl_BibVorschlag und tbl_Faktoren.', F),
        ('2. In 04_Gefährdungskatalog eine Spalte „Faktor“ anfügen mit: =INDEX(tbl_Faktoren[Faktor],MATCH([@[Gefährdungs-ID]],tbl_Faktoren[G-Nummer],0))', F),
        ('3. In 06_Gefährdungen_Maßnahmen eine Spalte „Bibliothek“ anfügen mit:', F),
        ('   =IF(COUNTIFS(tbl_BibVorschlag[AP-ID],[@[Arbeitsplatz-ID]],tbl_BibVorschlag[G-Nummer],"*"&[@[Gefährdungs-ID]]&"*")=0,"–",IF(COUNTIFS(tbl_BibVorschlag[AP-ID],[@[Arbeitsplatz-ID]],tbl_BibVorschlag[G-Nummer],"*"&[@[Gefährdungs-ID]]&"*",tbl_BibVorschlag[Status],"trifft zu")>0,"zu prüfen","nach Angabe"))', F),
        ('4. Optional eine Spalte „Herkunft“ in 06 (Bibliothek oder Sifa), damit sichtbar bleibt, wer eine Zeile angelegt hat.', F),
        ('', F),
        ('Mit dem Claude-Add-in geht es in einem Satz: „Übernimm die Blätter 24_Bibliothek_Vorschläge und 04b_Faktoren aus der Importdatei und lege die Spalten Faktor in 04 und Bibliothek in 06 nach dem Blatt Lies mich an. Ändere sonst nichts und schreib das Änderungslog.“', F),
    ]
    for i, (t, f) in enumerate(text, 1):
        c = ws.cell(row=i, column=1, value=t); c.font = f; c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.column_dimensions['A'].width = 140

    s = wb.create_sheet('24_Bibliothek_Vorschläge')
    kopf = ['AP-ID', 'Arbeitsplatz', 'G-Nummer', 'Zeile in 06', 'Bisher in 06', 'Faktor', 'Gefährdung (Bibliothek)', 'Regel', 'Status',
            'Fehlende Angabe', 'Maßnahmen (S/T/O/P)', 'Quelle', 'Beleg', 'Freigabe']
    s.append(kopf)
    for x in sorted(v['zeilen'], key=lambda x: (x['ap'], x['g_excel'], x['regel'])):
        g1 = x['g_excel'].split(',')[0].strip()
        s.append([x['ap'], x['arbeitsplatz'], x['g_excel'], gm.get((x['ap'], g1), 'fehlt') if g1.startswith('G-') else 'fehlt',
                  x['excel'], f"{x['faktor']} {fakt[x['faktor']]}", x['gefaehrdung'], x['regel'], x['status'], x['fehlt'] or None,
                  x['massnahmen'], x['quellen'], x['beleg'], x['freigabe']])
    breite = [11, 30, 14, 12, 22, 30, 40, 8, 10, 40, 70, 50, 10, 10]
    for i, b in enumerate(breite, 1):
        s.column_dimensions[get_column_letter(i)].width = b
    for row in s.iter_rows():
        for c in row:
            c.font = FB if c.row == 1 else F
            c.alignment = Alignment(wrap_text=c.column in (11, 12), vertical='top')
    t = Table(displayName='tbl_BibVorschlag', ref=f'A1:{get_column_letter(len(kopf))}{s.max_row}')
    t.tableStyleInfo = TableStyleInfo(name='TableStyleMedium2', showRowStripes=True); s.add_table(t)
    s.freeze_panes = 'C2'

    f = wb.create_sheet('04b_Faktoren')
    f.append(['G-Nummer', 'Gefährdung (Excel)', 'Faktor', 'Faktor-Name', 'Hinweis'])
    for g, d in z['gefaehrdung_excel'].items():
        f.append([g, d['name'], d['faktor'], fakt[d['faktor']], d.get('unsicher') or d.get('hinweis')])
    for i, b in enumerate([11, 40, 8, 50, 80], 1):
        f.column_dimensions[get_column_letter(i)].width = b
    for row in f.iter_rows():
        for c in row:
            c.font = FB if c.row == 1 else F
            c.alignment = Alignment(wrap_text=True, vertical='top')
    t2 = Table(displayName='tbl_Faktoren', ref=f'A1:E{f.max_row}')
    t2.tableStyleInfo = TableStyleInfo(name='TableStyleMedium2', showRowStripes=True); f.add_table(t2)
    wb.save(ziel)
    print(f"{s.max_row - 1} Vorschläge, davon {sum(1 for r in s.iter_rows(min_row=2, values_only=True) if r[3] == 'fehlt')} ohne Zeile in 06 -> {ziel}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
