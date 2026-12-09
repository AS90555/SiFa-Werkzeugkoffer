#!/usr/bin/env python3
"""Zieht aus der GBU-Excel des Fensterwerks ein anonymes Paket (JSON).

Aufruf:  python3 bruecke/excel_paket.py <GBU_Fundamentstruktur.xlsx> bruecke/pakete/fensterwerk-excel.json

Übernommen wird nur, was die Bibliothek braucht: Arbeitsplatz-Kennung und -Bezeichnung,
Teilbereich, Lärmwert, Ablauf, Tätigkeiten, Arbeitsmittel, Gefahrstoffe und die bisherige
Beurteilung (relevant ja/nein je G-Nummer, mit Feststellung, Maßnahmentexten und W/S). Nicht übernommen werden Führungskräfte,
Verantwortliche, Termine und alles aus dem Blatt mit Mitarbeiternamen.
Die Excel selbst kommt nie ins Repository.
"""
import json, re, sys, warnings, datetime
import openpyxl

warnings.filterwarnings('ignore')
NAMEN = re.compile(r'\b[A-ZÄÖÜ]\.\s?[A-ZÄÖÜ][a-zäöüß]+')  # Kürzel wie "R. Müller"
FIRMEN = re.compile(r'ego[\s-]?kiefer\w*|dovista|wertbau|\blwf\b', re.I)  # Firmen der Gruppe und Kunden


def sauber(t):
    if t is None:
        return None
    t = str(t).strip()
    return FIRMEN.sub('[Firma]', NAMEN.sub('[Name]', t)) or None


def tabelle(wb, blatt):
    it = wb[blatt].iter_rows(values_only=True)
    kopf = [str(h).strip() if h is not None else '' for h in next(it)]
    for z in it:
        if any(v not in (None, '') for v in z):
            yield dict(zip(kopf, z))


def datum(v):
    if isinstance(v, (datetime.date, datetime.datetime)):
        return v.strftime('%Y-%m-%d')
    return None


def main(quelle, ziel):
    wb = openpyxl.load_workbook(quelle)
    taet = {r['Tätigkeits-ID']: r for r in tabelle(wb, '02_Tätigkeiten')}
    am = {r['Arbeitsmittel-ID']: r for r in tabelle(wb, '10_Arbeitsmittelstamm')}
    gs = {r['Gefahrstoff-ID']: r for r in tabelle(wb, '14_Gefahrstoffstamm')}
    plaetze = {}
    for r in tabelle(wb, '01_Arbeitsplatzstamm'):
        if not r.get('Arbeitsplatz-ID'):
            continue
        laerm = r.get('Lärmwert dB(A)')
        plaetze[r['Arbeitsplatz-ID']] = {
            'id': r['Arbeitsplatz-ID'], 'name': sauber(r['Arbeitsplatzbezeichnung']),
            'kostenstelle': r.get('Kostenstelle'), 'teilbereich': sauber(r.get('Teilbereich')),
            'art': r.get('Arbeitsplatzart'), 'status': r.get('Status'),
            'laerm_db': laerm if isinstance(laerm, (int, float)) else None,
            'ablauf': sauber(r.get('Ablaufbeschreibung')),
            'taetigkeiten': [], 'arbeitsmittel': [], 'gefahrstoffe': [], 'beurteilung': []}
    for r in tabelle(wb, '03_AP_Tätigkeit'):
        p = plaetze.get(r['Arbeitsplatz-ID'])
        if p:
            t = taet.get(r['Tätigkeits-ID'], {})
            p['taetigkeiten'].append({'id': r['Tätigkeits-ID'], 'name': t.get('Standardtätigkeit'),
                                      'haupt': r.get('Haupttätigkeit'), 'haeufigkeit': r.get('Häufigkeit'),
                                      'beschreibung': sauber(r.get('Betriebliche Beschreibung'))})
    wz = {r['Werkzeug-ID']: r for r in tabelle(wb, '12_Werkzeugstamm')}
    am_wz = {}
    for r in tabelle(wb, '13_Arbeitsmittel_Werkzeug'):
        w = wz.get(r['Werkzeug-ID'])
        if w:
            am_wz.setdefault(r['Arbeitsmittel-ID'], []).append({'id': w['Werkzeug-ID'], 'name': sauber(w['Bezeichnung']),
                                                                 'art': sauber(w.get('Werkzeugart/Typ'))})
    for r in tabelle(wb, '11_AP_Arbeitsmittel'):
        p = plaetze.get(r['Arbeitsplatz-ID'])
        a = am.get(r['Arbeitsmittel-ID'])
        if p and a:
            p['arbeitsmittel'].append({'id': a['Arbeitsmittel-ID'], 'name': sauber(a['Bezeichnung']),
                                       'kategorie': a.get('Maschinenkategorie'),
                                       'werkzeuge': am_wz.get(a['Arbeitsmittel-ID'], [])})
    for r in tabelle(wb, '16_AP_Gefahrstoff'):
        p = plaetze.get(r['Arbeitsplatz-ID'])
        s = gs.get(r['Gefahrstoff-ID'])
        if p and s:
            h = [x.strip() for x in str(s.get('H-Sätze') or '').replace(';', ',').split(',') if x.strip()]
            p['gefahrstoffe'].append({'id': s['Gefahrstoff-ID'], 'name': s['Produktname'],
                                      'verwendung': sauber(r.get('Tatsächliche Verwendung')),
                                      'h': h, 'sdb_datum': datum(s.get('Sicherheitsdatenblatt vom')),
                                      'signalwort': s.get('Signalwort')})
    werksweit = []
    for r in tabelle(wb, '06_Gefährdungen_Maßnahmen'):
        if r.get('Relevant') not in ('ja', 'nein'):
            continue
        b = {'gm': r['GM-ID'], 'g': r['Gefährdungs-ID'], 'relevant': r['Relevant'],
             'feststellung': sauber(r.get('Feststellung vor Ort'))}
        # Lernstoff für Maßnahmen und Bewertung (seit 09.12.2026): Texte ohne Namen, keine Verantwortlichen, keine Termine
        for feld, spalte in (('vorhanden', 'Vorhandene Maßnahmen'), ('zusaetzlich', 'Zusätzliche Maßnahme'), ('top', 'TOP'),
                             ('status', 'Maßnahmenstatus')):
            if r.get(spalte) not in (None, ''):
                b[feld] = sauber(r.get(spalte))
        for feld, spalte in (('w', 'W IST (1–4)'), ('s', 'S IST (1–4)'), ('w_nach', 'W nach (1–4)'), ('s_nach', 'S nach (1–4)')):
            if isinstance(r.get(spalte), (int, float)):
                b[feld] = r.get(spalte)
        if r['Arbeitsplatz-ID'] == 'werksweit':
            werksweit.append(b)
        elif r['Arbeitsplatz-ID'] in plaetze:
            plaetze[r['Arbeitsplatz-ID']]['beurteilung'].append(b)
    paket = {'quelle': 'GBU-Excel Fensterwerk (anonymisiert)', 'erzeugt': datetime.date.today().isoformat(),
             'hinweis': 'Ohne Namen, Führungskräfte, Verantwortliche und Termine.',
             'werksweit': werksweit, 'arbeitsplaetze': list(plaetze.values())}
    with open(ziel, 'w', encoding='utf-8') as f:
        json.dump(paket, f, ensure_ascii=False, indent=1)
    n = paket['arbeitsplaetze']
    print(f"{len(n)} Arbeitsplätze, {sum(1 for p in n if p['taetigkeiten'])} mit Tätigkeit, "
          f"{sum(1 for p in n if p['beurteilung'])} mit Beurteilung -> {ziel}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
