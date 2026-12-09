#!/usr/bin/env python3
"""Maßnahmenkatalog mit amtlichen Fundstellen als Importdatei für die GBU-Excel.

Aufruf: python3 bruecke/quellen_import.py <GBU_Fundamentstruktur.xlsx> <ziel.xlsx>

Vorher: node bruecke/lauf.js (liefert ausgabe/bruecke/vorschlaege.json für die Vorschläge je Arbeitsplatz).

Die GBU-Excel wird nur gelesen. Die Importdatei enthält betriebliche Daten und gehört nicht ins Repository.
Die Zuordnung der Maßnahmentexte aus Blatt 06 zum Katalog steht in bruecke/massnahmen_zuordnung.json
(Schlüssel: Fingerabdruck des Textes ohne Namen, also kein betrieblicher Text im Repository). Texte, die dort
fehlen, bekommen einen Wortvergleich als Vorschlag. Beides bestätigt die Fachkraft.

Blätter der Importdatei:
  24_Maßnahmenkatalog   nur Regeln mit geprüftem Beleg und Freigabe; je Maßnahme das amtliche Dokument und die Fundstelle
  25_Maßnahmen_Zuordnung  jeder verschiedene Maßnahmentext aus 06 einmal, mit Vorschlag aus dem Katalog
  26_Zeilen_06          je GM-Zeile: Merker „auf CTS-Karte“ und konkrete Vorschläge, wo nur der Merker steht
"""
import hashlib, json, os, re, sys, warnings
import openpyxl
from openpyxl.styles import Font, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

warnings.filterwarnings('ignore')
HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
sys.path.insert(0, HIER)
from excel_paket import sauber  # noqa: E402  gleiche Namensbereinigung wie im Paket
F = Font(name='Arial', size=10); FB = Font(name='Arial', size=10, bold=True); FT = Font(name='Arial', size=14, bold=True)

OHNE_FUNDSTELLE = 'fachliche Empfehlung, ohne amtliche Fundstelle'
CTS_MERKER = re.compile(r'cts-karte', re.I)
STOPP = set('''aber alle allen alles also auch auf aus bei beim bis dann dass dem den der des die durch ein eine einem einen
einer eines entsprechend für gemäß hat ist kann keine mit nach nicht noch nur oder ohne sind sowie über und unter vom von vor
werden wird zum zur zwischen insbesondere regelmäßig sowie ggf bzw jeweils zusätzlich arbeitsplatz arbeitsplätze platz'''.split())


def lies(p):
    return json.load(open(p, encoding='utf-8'))


def staemme(text):
    t = str(text or '').lower()
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ß', 'ss')):
        t = t.replace(a, b)
    woerter = re.findall(r'[a-z]{4,}', t)
    return {w[:6] for w in woerter if w not in STOPP}


def teile(text):
    """Ein Maßnahmentext enthält oft mehrere Maßnahmen: an Satzzeichen und 'und' trennen."""
    stuecke = re.split(r'[.;,]\s+|\s+und\s+|\n', str(text))
    return [s for s in (x.strip() for x in stuecke) if len(staemme(s)) >= 1]


def katalog_bauen():
    regeln = lies(os.path.join(WURZEL, 'bibliothek', 'regeln.json'))
    quellen = {q['id']: q for q in lies(os.path.join(WURZEL, 'bibliothek', 'quellen.json'))}
    gef = {g['id']: g for g in lies(os.path.join(WURZEL, 'bibliothek', 'gefaehrdungen.json'))}
    fakt = {f['nr']: f['name'] for f in lies(os.path.join(WURZEL, 'bibliothek', 'faktoren.json'))['faktoren']}
    zu_excel = lies(os.path.join(HIER, 'zuordnung.json'))['gefaehrdung_bibliothek_zu_excel']
    kat = []
    for r in regeln:
        if r.get('beleg') != 'geprueft' or r.get('freigabe') != 'geprueft':
            continue
        g = gef.get(r['gefaehrdung'], {})
        for m in r['massnahmen']:
            if m.get('beleg'):
                q = quellen.get(m['beleg']['quelle'], {'titel': m['beleg']['quelle']})
                dok, stelle = q['titel'], m['beleg'].get('stelle') or ''
                quelle = f"{dok}, {stelle}" if stelle else dok
            else:
                dok, stelle, quelle = '', '', OHNE_FUNDSTELLE
            kat.append({'nr': m['id'], 'g': zu_excel.get(r['gefaehrdung'], ''), 'faktor': f"{g.get('faktor', '')} {fakt.get(g.get('faktor'), '')}".strip(),
                        'gefaehrdung': g.get('name', r['gefaehrdung']), 'situation': r['name'], 'art': m['art'], 'text': m['text'],
                        'dokument': dok, 'stelle': stelle, 'quelle': quelle, 'verbindlichkeit': r.get('verbindlichkeit', ''),
                        'st': staemme(m['text'] + ' ' + r['name'])})
    return kat


def bewerte(stueck, m):
    s = staemme(stueck)
    mt = staemme(m['text'])
    if not s or not mt:
        return 0.0
    gemeinsam = s & mt
    if not gemeinsam:
        return 0.0
    # Anteil der Katalogwörter, die im Text vorkommen; kurze Katalogtexte (ein Wort wie "Schutzbrille") zählen voll
    return len(gemeinsam) / len(mt)


def vorschlag(text, g_menge, kat):
    """Bis zu drei Katalogmaßnahmen für einen Text. Sicherheit: sicher, unsicher, kein Treffer."""
    if CTS_MERKER.search(text) and len(staemme(CTS_MERKER.sub('', text)) - staemme('Gefahr aufnehmen Arbeitsplatzunterweisung durchführen Inhalt Unterweisung am')) == 0:
        return [], 'nur Merker CTS-Karte'
    treffer = {}
    for stueck in teile(text):
        beste = None
        for m in kat:
            w = bewerte(stueck, m)
            if m['g'] not in g_menge:
                w *= 0.8  # Katalog einer anderen G-Nummer nur, wenn deutlich besser
            if w >= 0.5 and (beste is None or w > beste[0]):
                beste = (w, m)
        if beste and (beste[1]['nr'] not in treffer or treffer[beste[1]['nr']][0] < beste[0]):
            treffer[beste[1]['nr']] = beste
    liste = sorted(treffer.values(), key=lambda x: -x[0])[:3]
    if not liste:
        return [], 'kein Treffer'
    sicher = all(w >= 0.75 and m['g'] in g_menge for w, m in liste)
    return [m for _, m in liste], 'sicher' if sicher else 'unsicher'


def fingerabdruck(text):
    return hashlib.sha1(sauber(text).encode('utf-8')).hexdigest()[:12]


def tabelle(ws, name, breiten, umbruch=()):
    for i, b in enumerate(breiten, 1):
        ws.column_dimensions[get_column_letter(i)].width = b
    for row in ws.iter_rows():
        for c in row:
            c.font = FB if c.row == 1 else F
            c.alignment = Alignment(wrap_text=c.column in umbruch, vertical='top')
    t = Table(displayName=name, ref=f'A1:{get_column_letter(ws.max_column)}{ws.max_row}')
    t.tableStyleInfo = TableStyleInfo(name='TableStyleMedium2', showRowStripes=True)
    ws.add_table(t)
    ws.freeze_panes = 'B2'


def main(original, ziel):
    kat = katalog_bauen()
    nach_nr = {m['nr']: m for m in kat}
    vor = lies(os.path.join(WURZEL, 'ausgabe', 'bruecke', 'vorschlaege.json'))['zeilen']
    # Kandidaten je Arbeitsplatz und G-Nummer aus der Auswertung der Bibliothek
    je_regel = {}
    for m in kat:
        je_regel.setdefault(m['nr'].rsplit('-M', 1)[0], []).append(m['nr'])
    kand = {}
    for x in vor:
        if x['status'] != 'trifft zu':
            continue
        for g in x['g_liste']:
            liste = kand.setdefault((x['ap'], g), [])
            liste += [nr for nr in je_regel.get(x['regel'], []) if nr not in liste]

    wb0 = openpyxl.load_workbook(original, data_only=True)
    ws0 = wb0['06_Gefährdungen_Maßnahmen']
    it = ws0.iter_rows(values_only=True)
    kopf = [str(h).strip() if h else '' for h in next(it)]
    ix = {k: i for i, k in enumerate(kopf)}
    zeilen = [r for r in it if r[ix['GM-ID']]]

    texte = {}  # Text -> {'spalten': set, 'n': int, 'g': set}
    for r in zeilen:
        for spalte, kurz in (('Vorhandene Maßnahmen', 'vorhanden'), ('Zusätzliche Maßnahme', 'zusätzlich')):
            t = r[ix[spalte]]
            if t in (None, ''):
                continue
            t = str(t).strip()
            e = texte.setdefault(t, {'spalten': set(), 'n': 0, 'g': set()})
            e['spalten'].add(kurz); e['n'] += 1; e['g'].add(r[ix['Gefährdungs-ID']])

    wb = openpyxl.Workbook()
    lm = wb.active; lm.title = 'Lies mich'

    k = wb.create_sheet('24_Maßnahmenkatalog')
    k.append(['KatalogNr', 'G-Nummer', 'Gefährdungsfaktor', 'Gefährdung', 'Situation', 'Art', 'Maßnahme', 'Dokument', 'Fundstelle', 'Quelle', 'Verbindlichkeit'])
    for m in sorted(kat, key=lambda m: (m['g'] or 'G-999', m['nr'])):
        k.append([m['nr'], m['g'] or 'ohne G', m['faktor'], m['gefaehrdung'], m['situation'], m['art'], m['text'], m['dokument'] or None,
                  m['stelle'] or None, m['quelle'], m['verbindlichkeit']])
    tabelle(k, 'tbl_MassKatalog', [10, 10, 28, 36, 34, 6, 60, 40, 30, 60, 16], umbruch=(4, 5, 7, 8, 9, 10))

    z = wb.create_sheet('25_Maßnahmen_Zuordnung')
    z.append(['Text', 'Spalte in 06', 'Zeilen', 'G-Nummern', 'Sicherheit', 'Nr1', 'Nr2', 'Nr3', 'Vorgeschlagene Maßnahmen', 'Quelle', 'Prüfung'])
    stat = {}
    zdatei = lies(os.path.join(HIER, 'massnahmen_zuordnung.json'))
    zuord = zdatei['zuordnung']
    best = zdatei.get('bestaetigt')
    pruef_fest = f"bestätigt {best['datum'][8:10]}.{best['datum'][5:7]}." if best else 'offen'
    for t, e in sorted(texte.items(), key=lambda x: -x[1]['n']):
        fest = zuord.get(fingerabdruck(t))
        if fest:
            ms, sich = [nach_nr[x] for x in fest['nr'] if x in nach_nr], fest['sicherheit']
            pruef = pruef_fest
        else:
            ms, sich = vorschlag(t, e['g'], kat)
            sich = f'{sich} (Wortvergleich)'
            pruef = 'offen'
        stat[sich] = stat.get(sich, 0) + 1
        nr = [m['nr'] for m in ms] + [None] * (3 - len(ms))
        z.append([t, ', '.join(sorted(e['spalten'])), e['n'], ', '.join(sorted(g for g in e['g'] if g)), sich, *nr,
                  '\n'.join(f"{m['art']}: {m['text']}" for m in ms) or None, None, pruef])
    n = z.max_row
    for r in range(2, n + 1):
        teile_f = ','.join(f'IFERROR(INDEX(\'24_Maßnahmenkatalog\'!$J:$J,MATCH({c}{r},\'24_Maßnahmenkatalog\'!$A:$A,0)),"")' for c in 'FGH')
        z.cell(row=r, column=10, value=f'=_xlfn.TEXTJOIN("; ",TRUE,{teile_f})')
    dv = DataValidation(type='list', formula1='"offen,bestätigt,bestätigt 09.12.,geändert,ohne Fundstelle,Erfahrung,streichen"', allow_blank=True)
    z.add_data_validation(dv); dv.add(f'K2:K{n}')
    tabelle(z, 'tbl_MassZuordnung', [60, 16, 8, 16, 14, 9, 9, 9, 55, 60, 14], umbruch=(1, 9, 10))

    s = wb.create_sheet('26_Zeilen_06')
    s.append(['GM-ID', 'Arbeitsplatz-ID', 'Arbeitsplatz', 'Gefährdungs-ID', 'auf CTS-Karte', 'Zusätzliche Maßnahme (bisher)',
              'Vorschlag konkrete Maßnahme', 'Quelle des Vorschlags'])
    nur_merker = 0; mit_vorschlag = 0; merker = 0
    for r in zeilen:
        zus = str(r[ix['Zusätzliche Maßnahme']] or '').strip()
        vh = str(r[ix['Vorhandene Maßnahmen']] or '').strip()
        cts = 'ja' if CTS_MERKER.search(zus) or CTS_MERKER.search(vh) else None
        if cts:
            merker += 1
        vor_m = []
        if cts and vorschlag(zus, {r[ix['Gefährdungs-ID']]}, kat)[1] == 'nur Merker CTS-Karte':
            nur_merker += 1
            nrs = kand.get((r[ix['Arbeitsplatz-ID']], r[ix['Gefährdungs-ID']]), [])
            vor_m = sorted((nach_nr[x] for x in nrs), key=lambda m: 'STOP'.find(m['art']) if m['art'] in 'STOP' else 9)[:3]
            if vor_m:
                mit_vorschlag += 1
        if not cts and not vor_m:
            continue
        s.append([r[ix['GM-ID']], r[ix['Arbeitsplatz-ID']], r[ix['Arbeitsplatz']], r[ix['Gefährdungs-ID']], cts, zus or None,
                  '\n'.join(f"{m['art']}: {m['text']}" for m in vor_m) or None,
                  '\n'.join(m['quelle'] for m in vor_m) or None])
    tabelle(s, 'tbl_Zeilen06', [11, 12, 30, 10, 10, 50, 55, 55], umbruch=(3, 6, 7, 8))

    mit_quelle = sum(1 for m in kat if m['quelle'] != OHNE_FUNDSTELLE)
    text = [
        ('Maßnahmen mit amtlicher Quelle: Importdatei für die GBU-Excel', FT),
        (f'Erzeugt aus der Gefährdungs-Bibliothek. Nur Regeln, deren Beleg zwei Prüfer wörtlich bestätigt und die Andre freigegeben hat: '
         f'{len(kat)} Maßnahmen, {mit_quelle} mit amtlicher Fundstelle, {len(kat) - mit_quelle} als fachliche Empfehlung ohne Fundstelle.', F),
        ('Die Spalte Quelle nennt immer das amtliche Dokument mit Fundstelle (Gesetz, Verordnung, Technische Regel, DGUV). '
         'Die KatalogNr ist nur der Schlüssel zum Nachschlagen.', F),
        ('', F),
        ('Was drin ist', FB),
        (f'24_Maßnahmenkatalog: {len(kat)} Maßnahmen je G-Nummer mit Art (S, T, O, P), Dokument und Fundstelle.', F),
        (f'25_Maßnahmen_Zuordnung: jeder verschiedene Maßnahmentext aus Blatt 06 einmal ({len(texte)} Texte), mit Vorschlag aus dem Katalog: '
         + ', '.join(f'{v} {k}' for k, v in sorted(stat.items(), key=lambda x: -x[1])) + '.', F),
        ((f"Die Zuordnung hat {best['von']} am {best['datum'][8:10]}.{best['datum'][5:7]}.{best['datum'][:4]} nach Stichprobe bestätigt (Spalte Prüfung). "
          'Neue Texte mit Wortvergleich bleiben „offen“.') if best else 'Die Zuordnung ist noch nicht bestätigt.', F),
        ('„kein Treffer“ heißt: Im geprüften Katalog steht noch keine passende Maßnahme. Das ist Lernstoff für die Bibliothek, kein Fehler im Text.', F),
        (f'26_Zeilen_06: {merker} Zeilen mit dem Merker „auf CTS-Karte“. Bei {nur_merker} Zeilen steht nur der Merker; '
         f'für {mit_vorschlag} davon schlägt die Bibliothek konkrete Maßnahmen für diesen Arbeitsplatz vor.', F),
        ('', F),
        ('So prüfst du die Zuordnung (Blatt 25)', FB),
        ('Nr1 bis Nr3 sind die vorgeschlagenen Katalogmaßnahmen. Passt eine nicht, KatalogNr aus Blatt 24 eintragen oder löschen. Die Quelle rechnet sich neu.', F),
        ('Spalte Prüfung: bestätigt, geändert, ohne Fundstelle (keine passende Katalogmaßnahme), Erfahrung (bewährte Betriebspraxis), streichen.', F),
        ('„unsicher“ und „kein Treffer“ zuerst ansehen. Was ohne Fundstelle bleibt, nimmt Claude als Lernstoff für die Bibliothek mit.', F),
        ('', F),
        ('Einfügen in die GBU-Excel', FB),
        ('1. Die Blätter 24, 25 und 26 in die GBU-Excel kopieren (Blatt verschieben/kopieren). Tabellen: tbl_MassKatalog, tbl_MassZuordnung, tbl_Zeilen06.', F),
        ('2. In 06_Gefährdungen_Maßnahmen eine berechnete Spalte „Regel / Quelle“ anlegen. Englische Formel (Add-in):', F),
        ('   =TEXTJOIN("; ",TRUE,IFERROR(XLOOKUP(TRIM([@[Vorhandene Maßnahmen]]),tbl_MassZuordnung[Text],tbl_MassZuordnung[Quelle]),""),'
         'IFERROR(XLOOKUP(TRIM([@[Zusätzliche Maßnahme]]),tbl_MassZuordnung[Text],tbl_MassZuordnung[Quelle]),""))', F),
        ('   Deutsche Formel (von Hand):', F),
        ('   =TEXTVERKETTEN("; ";WAHR;WENNFEHLER(XVERWEIS(GLÄTTEN([@[Vorhandene Maßnahmen]]);tbl_MassZuordnung[Text];tbl_MassZuordnung[Quelle]);"");'
         'WENNFEHLER(XVERWEIS(GLÄTTEN([@[Zusätzliche Maßnahme]]);tbl_MassZuordnung[Text];tbl_MassZuordnung[Quelle]);""))', F),
        ('3. In 06 eine Eingabespalte „auf CTS-Karte“ anlegen (Auswahl ja/leer) und die Werte aus tbl_Zeilen06 über die GM-ID als Werte einfügen, nicht als Formel.', F),
        ('4. Die Vorschläge aus tbl_Zeilen06 (Spalte Vorschlag konkrete Maßnahme) übernimmst du von Hand in „Zusätzliche Maßnahme“, wo sie passen.', F),
        ('5. Neue Texte in 06, die noch nicht in Blatt 25 stehen, bleiben ohne Quelle, bis die Importdatei neu erzeugt wird.', F),
        ('', F),
        ('Mit dem Claude-Add-in in einem Satz: „Übernimm die Blätter 24, 25 und 26 aus der Importdatei, lege in 06 die Spalte Regel / Quelle mit der Formel aus Lies mich '
         'und die Eingabespalte auf CTS-Karte mit den Werten aus tbl_Zeilen06 an. Ändere sonst nichts und schreib das Änderungslog.“', F),
    ]
    for i, (t, f) in enumerate(text, 1):
        c = lm.cell(row=i, column=1, value=t); c.font = f; c.alignment = Alignment(wrap_text=True, vertical='top')
    lm.column_dimensions['A'].width = 150
    wb.save(ziel)
    print(f"Katalog {len(kat)} Maßnahmen ({mit_quelle} mit Fundstelle). Texte {len(texte)}: {stat}. "
          f"Merker CTS {merker}, nur Merker {nur_merker}, davon mit Vorschlag {mit_vorschlag} -> {ziel}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
