#!/usr/bin/env python3
"""Erzeugt aus Muster-Excel, Branchenvorlage und Bibliothek eine fertige GBU-Excel.

  python3 bruecke/erzeuger.py branche <anonyme.xlsx> bruecke/branchen/fensterbau.json
      zieht die Branchenvorlage (Stammdaten, Zuordnungen, Kataloge, bisherige Beurteilung) aus einer anonymen GBU-Excel
  python3 bruecke/erzeuger.py vorlage <anonyme.xlsx> <Muster-Vorlage.xlsx>
      leere Muster-Vorlage: alle betrieblichen Tabellen leer, Katalog mit Faktor, neue Spalten in 06
  python3 bruecke/erzeuger.py erzeugen <Muster-Vorlage.xlsx> bruecke/branchen/fensterbau.json <Ziel.xlsx> [Betriebsname]
      füllt die Vorlage mit der Branche und ergänzt Gefährdungen, Maßnahmen, Quellen und Bewertung aus der Bibliothek

Gearbeitet wird im Inneren der Datei (xlsx_tabelle.py); Formeln, Auswahllisten und Formate bleiben erhalten.
"""
import sys, os, re, json, shutil, zipfile, tempfile, subprocess, datetime, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx_tabelle import Mappe, spalte_nr, spalte_buchst

HIER = os.path.dirname(os.path.abspath(__file__)); WURZEL = os.path.dirname(HIER)
BETRIEB = ['tbl_1Arbeitsplatzstamm', 'tbl_3APTaetigkeit', 'tbl_GefMass', 'tbl_Arbeitsmittel', 'tbl_APArbeitsmittel', 'tbl_Werkzeug',
           'tbl_AMWerkzeug', 'tbl_Gefahrstoff', 'tbl_PSA', 'tbl_APGefahrstoff', 'tbl_Dokument', 'tbl_8AenderungsPrueflog',
           'tbl_2Taetigkeiten', 'tbl_5TaetigkeitGefaehrdu']
NEU_06 = [('Regel / Quelle', 60), ('Herkunft', 12), ('Im Audit bestätigt am', 14)]
TOP = {'S': 'S - Substitution', 'T': 'T - Technisch', 'O': 'O - Organisatorisch', 'P': 'P - Personenbezogen'}


def entpacken(xlsx):
    d = tempfile.mkdtemp(prefix='gbu_')
    zipfile.ZipFile(xlsx).extractall(d)
    return d


def packen(d, ziel):
    alle = []
    for r, _, fs in os.walk(d):
        for f in fs: alle.append(os.path.relpath(os.path.join(r, f), d))
    alle.sort(key=lambda p: (p != '[Content_Types].xml', not p.startswith('_rels'), p))
    with zipfile.ZipFile(ziel, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in alle: z.write(os.path.join(d, p), p)


def blatt_von(m, name):
    w = m.lies('xl/workbook.xml'); r = m.lies('xl/_rels/workbook.xml.rels')
    rid = re.search(r'<sheet name="%s" sheetId="\d+" r:id="(rId\d+)"/>' % re.escape(html.escape(name, quote=True)), w).group(1)
    return 'xl/' + re.search(r'<Relationship Id="%s" [^>]*Target="([^"]+)"' % rid, r).group(1)


def zelle_setzen(m, blattname, adr, wert):
    """Setzt einen Wert in eine vorhandene Zelle außerhalb von Tabellen; Format bleibt."""
    p = blatt_von(m, blattname); x = m.lies(p)
    mm = re.search(r'<c r="%s"([^>]*?)(?:/>|>.*?</c>)' % adr, x, re.S)
    stil = re.search(r' s="\d+"', mm.group(1)).group(0) if mm and re.search(r' s="\d+"', mm.group(1)) else ''
    if wert is None or wert == '': neu = f'<c r="{adr}"{stil}/>'
    elif isinstance(wert, (int, float)): neu = f'<c r="{adr}"{stil}><v>{wert}</v></c>'
    else: neu = f'<c r="{adr}"{stil} t="inlineStr"><is><t>{html.escape(str(wert), quote=False)}</t></is></c>'
    if not mm: raise ValueError(f'Zelle {adr} in {blattname} fehlt')
    x = x[:mm.start()] + neu + x[mm.end():]
    m.schreib(p, x)


def spalten_ausblenden(m, tab, namen):
    t = m.tabelle(tab); x = m.lies(t.blatt)
    for n in namen:
        c = t.c1 + t.spalten.index(n)
        x = re.sub(r'<col min="%d" max="%d"([^>]*?)/>' % (c, c), lambda mm: mm.group(0) if 'hidden=' in mm.group(0) else mm.group(0)[:-2] + ' hidden="1"/>', x)
    m.schreib(t.blatt, x)


# ---------------------------------------------------------------- Branche ziehen
def branche(xlsx, ziel):
    d = entpacken(xlsx); m = Mappe(d)
    tab = {n: [r for r in m.tabelle(n).lesen() if r] for n in BETRIEB + ['tbl_4Gefaehrdungskatalog']}
    import openpyxl, warnings; warnings.filterwarnings('ignore')
    ws = openpyxl.load_workbook(xlsx, read_only=True)['00_GBU_Jahresplan']
    bereiche = [r[1] for r in ws.iter_rows(min_row=6, max_row=36, values_only=True) if r[1]]
    out = {'name': 'Fensterbau', 'quelle': 'anonymisierte GBU-Excel eines Holz-Aluminium-Fensterwerks (Musterwerk)',
           'stand': datetime.date.today().isoformat(), 'bereiche': bereiche, 'tabellen': tab}
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    json.dump(out, open(ziel, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    shutil.rmtree(d)
    print(f'Branche {ziel}: ' + ', '.join(f'{k} {len(v)}' for k, v in tab.items()))


# ---------------------------------------------------------------- Vorlage
def vorlage(xlsx, ziel):
    d = entpacken(xlsx); m = Mappe(d); z = json.load(open(os.path.join(HIER, 'zuordnung.json'), encoding='utf-8'))
    fakt = {f['nr']: f['name'] for f in json.load(open(os.path.join(WURZEL, 'bibliothek', 'faktoren.json'), encoding='utf-8'))['faktoren']}
    # Katalog 04: alle G-Nummern mit Faktor (führt die Bibliothek)
    k = m.tabelle('tbl_4Gefaehrdungskatalog'); k.spalte_anfuegen('Faktor', 34)
    alt = {r['Gefährdungs-ID']: r for r in k.lesen()}
    zeilen = []
    for gx, info in z['gefaehrdung_excel'].items():
        r = dict(alt.get(gx) or {'Gefährdungs-ID': gx, 'Hauptgruppe': fakt[info['faktor']], 'Untergruppe': info['name'],
                                  'Konkrete Gefährdung/Belastung': info['name'], 'Hinweis/Abgrenzung': info.get('hinweis')})
        r['Faktor'] = f"{info['faktor']} {fakt[info['faktor']]}"
        zeilen.append(r)
    k.schreiben(zeilen)
    g = m.tabelle('tbl_GefMass')
    for n, b in NEU_06: g.spalte_anfuegen(n, b)
    spalten_ausblenden(m, 'tbl_GefMass', ['Herkunft', 'Im Audit bestätigt am'])
    for n in BETRIEB: m.tabelle(n).schreiben([])
    for r in range(6, 37): zelle_setzen(m, '00_GBU_Jahresplan', f'B{r}', None)
    zelle_setzen(m, '00_Start', 'A1', 'Gefährdungsbeurteilung')
    for blatt, adr in (('00_WPS_Karte', 'C3'), ('00_AP_Bearbeiten', 'C3')): zelle_setzen(m, blatt, adr, None)
    packen(d, ziel); shutil.rmtree(d)
    print('Vorlage ->', ziel)


# ---------------------------------------------------------------- Erzeugen
def erzeugen(vorlage_xlsx, branche_json, ziel, betrieb=None):
    br = json.load(open(branche_json, encoding='utf-8'))
    d = entpacken(vorlage_xlsx); m = Mappe(d)
    heute = datetime.date.today()
    tab = br['tabellen']
    # 1. Stammdaten, Zuordnungen und Kataloge der Branche
    for n in BETRIEB:
        if n in ('tbl_GefMass', 'tbl_5TaetigkeitGefaehrdu'): continue
        m.tabelle(n).schreiben(tab.get(n, []))
    for i, b in enumerate(br['bereiche'][:31]): zelle_setzen(m, '00_GBU_Jahresplan', f'B{6 + i}', b)
    zelle_setzen(m, '00_Start', 'A1', f"Gefährdungsbeurteilung {betrieb or 'Musterwerk ' + br['name']}")
    aps = [r['Arbeitsplatz-ID'] for r in tab['tbl_1Arbeitsplatzstamm'] if r.get('Arbeitsplatz-ID')]
    if aps:
        zelle_setzen(m, '00_WPS_Karte', 'C3', 'A2.7.010' if 'A2.7.010' in aps else aps[0])
        zelle_setzen(m, '00_AP_Bearbeiten', 'C3', 'A2.7.010' if 'A2.7.010' in aps else aps[0])
    # 2. Bibliothek rechnen: Zwischenstand packen, Paket ziehen, Lauf
    zwischen = tempfile.mktemp(suffix='.xlsx'); packen(d, zwischen)
    paket = tempfile.mktemp(suffix='.json')
    subprocess.run([sys.executable, '-I', os.path.join(HIER, 'excel_paket.py'), zwischen, paket], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['node', os.path.join(HIER, 'lauf.js'), paket], check=True, cwd=WURZEL, stdout=subprocess.DEVNULL)
    vor = json.load(open(os.path.join(WURZEL, 'ausgabe', 'bruecke', 'vorschlaege.json'), encoding='utf-8'))
    tg = json.load(open(os.path.join(WURZEL, 'ausgabe', 'bruecke', 'taetigkeit_gefaehrdung.json'), encoding='utf-8'))
    bew = json.load(open(os.path.join(WURZEL, 'bibliothek', 'bewertung.json'), encoding='utf-8'))
    # 3. Katalog Tätigkeit -> Gefährdung: Bibliothek zuerst, bisherige Verknüpfungen ergänzen
    t05 = []; schon = set()
    for r in tg:
        schon.add((r['t'], r['g']))
        t05.append({'Tätigkeits-ID': r['t'], 'Gefährdungs-ID': r['g'], 'Typische Relevanz': r['relevanz'],
                    'Begründung/Expositionsweg': r['begruendung'], 'Betrieblich zu prüfen': r['pruefen'] or None})
    for r in tab.get('tbl_5TaetigkeitGefaehrdu', []):
        if (r.get('Tätigkeits-ID'), r.get('Gefährdungs-ID')) not in schon: t05.append({k: v for k, v in r.items() if k != 'Verknüpfungs-ID'})
    t05.sort(key=lambda r: (r['Tätigkeits-ID'] or '', r['Gefährdungs-ID'] or ''))
    for i, r in enumerate(t05, 1): r['Verknüpfungs-ID'] = f'TG-{i:04d}'
    m.tabelle('tbl_5TaetigkeitGefaehrdu').schreiben(t05)
    # 4. Gefährdungen und Maßnahmen je Arbeitsplatz
    haeuf = {}
    for r in tab['tbl_3APTaetigkeit']:
        haeuf.setdefault(r.get('Arbeitsplatz-ID'), {})[r.get('Tätigkeits-ID')] = r.get('Häufigkeit') or 'ohne Angabe'
    W = bew['wahrscheinlichkeit_aus_haeufigkeit']; minus = bew['nach_massnahmen']['wahrscheinlichkeit_minus']
    je = {}
    for v in vor['zeilen']:
        if v['status'] != 'trifft zu': continue
        for gx in v['g_liste']:
            e = je.setdefault((v['ap'], gx), {'gef': [], 'mass': [], 'quellen': [], 'taet': set(), 's': 0})
            text = v['gefaehrdung'] + (f" ({v['entsteht']})" if v['entsteht'] else '')
            if text not in e['gef']: e['gef'].append(text)
            for mm in v['massnahmen_liste']:
                if (mm['art'], mm['text']) not in e['mass']: e['mass'].append((mm['art'], mm['text']))
            e['quellen'].append(f"{v['regel']} {v['regel_name']}: {v['quellen']}")
            e['taet'].update(v['taetigkeiten']); e['s'] = max(e['s'], bew['schwere'].get(v['gefaehrdung_id'], 0))
            e['faktor'] = v['faktor'] if 'faktor' not in e else min(e['faktor'], v['faktor'])

    def bewerte(ap, e):
        stufen = [W.get(haeuf.get(ap, {}).get(t, 'ohne Angabe'), W['ohne Angabe']) for t in e['taet']] or [W['ohne Angabe']]
        w = max(stufen); s = e['s'] or None
        fj = bew.get('wahrscheinlichkeit_je_faktor', {}); f = str(e.get('faktor'))
        if f in fj.get('zuschlag', {}) and w >= 2: w = min(4, w + fj['zuschlag'][f])
        if f in fj.get('hoechstens', {}): w = min(w, fj['hoechstens'][f])
        return w, s, (max(bew['nach_massnahmen']['minimum'], w - minus) if s else None)

    def fuellen(r, ap, e):
        w, s, wn = bewerte(ap, e)
        arten = [a for a, _ in e['mass']]
        r.update({'Relevant': 'ja', 'Feststellung vor Ort': '; '.join(e['gef']),
                  'Zusätzliche Maßnahme': '\n'.join(f'{a}: {t}' for a, t in e['mass']) or None,
                  'TOP': next((TOP[a] for a in 'STOP' if a in arten), None), 'Verantwortlich': 'Führungskraft',
                  'Maßnahmenstatus': 'offen', 'W IST (1–4)': w, 'S IST (1–4)': s, 'W nach (1–4)': wn, 'S nach (1–4)': s,
                  'Regel / Quelle': '\n'.join(e['quellen']), 'Herkunft': 'Bibliothek', 'Stand': heute})
        if e['taet'] and not r.get('Tätigkeiten'): r['Tätigkeiten'] = ', '.join(sorted(e['taet']))

    g06 = m.tabelle('tbl_GefMass'); spalten = set(g06.spalten)
    zeilen = []; gesehen = set(); n_sifa = n_bib = n_neu = 0
    for r in tab['tbl_GefMass']:
        r = {k: v for k, v in r.items() if k in spalten}
        key = (r.get('Arbeitsplatz-ID'), r.get('Gefährdungs-ID')); gesehen.add(key)
        e = je.get(key)
        if r.get('Relevant') in ('ja', 'nein'):
            r['Herkunft'] = 'Sifa'; r['Im Audit bestätigt am'] = r.get('Stand')
            if e: r['Regel / Quelle'] = '\n'.join(e['quellen'])
            n_sifa += 1
        elif e:
            fuellen(r, key[0], e); n_bib += 1
        zeilen.append(r)
    nr = max([int(re.sub(r'\D', '', r.get('GM-ID') or '0') or 0) for r in zeilen] + [0])
    for key in sorted(k for k in je if k not in gesehen):
        nr += 1; r = {'GM-ID': f'GM-{nr:05d}', 'Arbeitsplatz-ID': key[0], 'Gefährdungs-ID': key[1]}
        fuellen(r, key[0], je[key]); zeilen.append(r); n_neu += 1
    zeilen.sort(key=lambda r: (r.get('Arbeitsplatz-ID') != 'werksweit', r.get('Arbeitsplatz-ID') or '', r.get('Gefährdungs-ID') or ''))
    g06.schreiben(zeilen)
    # 5. Änderungslog
    log = m.tabelle('tbl_8AenderungsPrueflog'); alt = log.lesen()
    alt.append({'Änderungs-ID': f'CHG-{len(alt) + 2:04d}', 'Arbeitsplatz-ID': 'alle', 'Anlass': 'Erzeugt aus Bibliothek und Branchenvorlage',
                'Beschreibung': f"{vor['bibliothek']}; {n_bib} Gefährdungszeilen ergänzt, {n_neu} neu angelegt, {n_sifa} Beurteilungen der Fachkraft unverändert übernommen.",
                'Datum': heute, 'Betroffene Blätter': '04, 05, 06'})
    log.schreiben(alt)
    packen(d, ziel); shutil.rmtree(d)
    for p in (zwischen, paket, paket.replace('.json', '.fall.json')):
        if os.path.exists(p): os.remove(p)
    print(f'{ziel}: {len(zeilen)} Gefährdungszeilen, davon {n_sifa} von der Fachkraft, {n_bib} ergänzt, {n_neu} neu; 05 mit {len(t05)} Verknüpfungen')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'branche': lambda: branche(a[1], a[2]), 'vorlage': lambda: vorlage(a[1], a[2]),
     'erzeugen': lambda: erzeugen(a[1], a[2], a[3], a[4] if len(a) > 4 else None)}[a[0]]()
