"""Tabellen im Inneren einer entpackten Excel-Datei lesen und neu schreiben.

Grundsatz: Es wird nur geändert, was zur Tabelle gehört. Formeln der berechneten Spalten,
Zellformate, Auswahllisten und bedingte Formate werden von der ersten Datenzeile übernommen
und auf die neue Zeilenzahl ausgedehnt. Alles andere im Blatt bleibt Zeichen für Zeichen gleich.
"""
import re, os, html, datetime, hashlib

NS_REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'


def spalte_nr(buchst):
    n = 0
    for ch in buchst: n = n * 26 + ord(ch) - 64
    return n


def spalte_buchst(n):
    s = ''
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def bereich(ref):
    m = re.match(r'([A-Z]+)(\d+):([A-Z]+)(\d+)$', ref)
    return spalte_nr(m.group(1)), int(m.group(2)), spalte_nr(m.group(3)), int(m.group(4))


class Mappe:
    """Eine entpackte .xlsx im Ordner D."""

    def __init__(self, D):
        self.D = D
        self._ss = None

    def lies(self, p):
        return open(os.path.join(self.D, p), encoding='utf-8').read()

    def schreib(self, p, s):
        open(os.path.join(self.D, p), 'w', encoding='utf-8').write(s)

    # --- gemeinsame Texte
    def texte(self):
        if self._ss is None:
            s = self.lies('xl/sharedStrings.xml')
            self._ss = [html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>', si, re.S)))
                        for si in re.findall(r'<si>(.*?)</si>|<si/>', s, re.S)]
        return self._ss

    # --- Tabellen finden
    def tabellen(self):
        w = self.lies('xl/workbook.xml'); r = self.lies('xl/_rels/workbook.xml.rels')
        ziel = {}
        for rel in re.findall(r'<Relationship [^>]*/>', r):
            ziel[re.search(r'Id="([^"]+)"', rel).group(1)] = re.search(r'Target="([^"]+)"', rel).group(1)
        aus = {}
        for name, rid in re.findall(r'<sheet name="([^"]+)" sheetId="\d+" r:id="(rId\d+)"/>', w):
            blatt = 'xl/' + ziel[rid]
            relp = f'xl/worksheets/_rels/{os.path.basename(blatt)}.rels'
            if not os.path.exists(os.path.join(self.D, relp)): continue
            for t in re.findall(r'Target="\.\./tables/([^"]+)"', self.lies(relp)):
                tx = self.lies('xl/tables/' + t)
                anzeige = re.search(r'displayName="([^"]+)"', tx).group(1)
                aus[anzeige] = {'blatt': blatt, 'blattname': html.unescape(name), 'datei': 'xl/tables/' + t}
        return aus

    def tabelle(self, anzeige):
        return Tabelle(self, anzeige, self.tabellen()[anzeige])


class Tabelle:
    def __init__(self, mappe, anzeige, info):
        self.m = mappe; self.name = anzeige; self.blatt = info['blatt']; self.datei = info['datei']
        tx = mappe.lies(self.datei)
        self.ref = re.search(r' ref="([^"]+)"', tx).group(1)
        self.c1, self.r1, self.c2, self.r2 = bereich(self.ref)
        self.spalten = [html.unescape(n) for n in re.findall(r'<tableColumn [^>]*name="([^"]*)"', tx)]
        self.berechnet = {html.unescape(n) for n, inner in re.findall(r'<tableColumn [^>]*name="([^"]*)"[^>]*>(.*?)</tableColumn>', tx, re.S)
                          if '<calculatedColumnFormula' in inner}

    def _zeilen(self, x):
        return {int(m.group(1)): m for m in re.finditer(r'<row r="(\d+)"[^>]*?(?:/>|>.*?</row>)', x, re.S)}

    def _zellen(self, zeile_xml):
        return {spalte_nr(m.group(1)): m.group(0) for m in re.finditer(r'<c r="([A-Z]+)\d+"[^>]*?(?:/>|>.*?</c>)', zeile_xml, re.S)}

    def lesen(self):
        """Datenzeilen als Liste von Wörterbüchern (Texte aufgelöst, Formelzellen ausgelassen)."""
        x = self.m.lies(self.blatt); zeilen = self._zeilen(x); ss = self.m.texte(); aus = []
        for r in range(self.r1 + 1, self.r2 + 1):
            d = {}
            z = zeilen.get(r)
            zellen = self._zellen(z.group(0)) if z else {}
            for i, sp in enumerate(self.spalten):
                c = zellen.get(self.c1 + i)
                if not c or '<f' in c: continue
                v = re.search(r'<v>(.*?)</v>', c, re.S); t = re.search(r' t="(\w+)"', c)
                if t and t.group(1) == 's' and v: d[sp] = ss[int(v.group(1))]
                elif t and t.group(1) == 'inlineStr': d[sp] = html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>', c, re.S)))
                elif v: d[sp] = float(v.group(1)) if re.match(r'^-?[\d.]+(E-?\d+)?$', v.group(1)) else html.unescape(v.group(1))
            aus.append(d)
        return aus

    def schreiben(self, daten):
        """Ersetzt alle Datenzeilen. daten: Liste von Wörterbüchern Spaltenname -> Wert (str, Zahl, Datum, None)."""
        unbekannt = {k for d in daten for k in d} - set(self.spalten)
        if unbekannt: raise ValueError(f'{self.name}: unbekannte Spalten {sorted(unbekannt)}')
        x = self.m.lies(self.blatt)
        zeilen = self._zeilen(x)
        vorlage = zeilen.get(self.r1 + 1)
        if not vorlage: raise ValueError(f'{self.name}: keine erste Datenzeile als Vorlage')
        vz = self._zellen(vorlage.group(0))
        kopf = re.match(r'<row [^>]*?(/?)>', vorlage.group(0)).group(0)
        kopf = re.sub(r' ht="[^"]*"| customHeight="1"', '', kopf).rstrip('/>').rstrip('>') + '>'
        n = max(len(daten), 1)
        neu_r2 = self.r1 + n
        # Zellen der Vorlage je Spalte vorbereiten
        muster = {}
        for i, sp in enumerate(self.spalten):
            c = vz.get(self.c1 + i, '')
            stil = re.search(r' s="(\d+)"', c)
            f = re.search(r'(<f[^>]*>.*?</f>|<f[^>]*/>)', c, re.S)
            cm = re.search(r' cm="(\d+)"', c)
            muster[i] = {'s': stil.group(1) if stil else None, 'f': f.group(1) if f else None, 'cm': cm.group(1) if cm else None}

        def zelle(i, r, wert):
            adr = f'{spalte_buchst(self.c1 + i)}{r}'; mu = muster[i]
            s = f' s="{mu["s"]}"' if mu['s'] else ''
            if mu['f']:
                f = re.sub(r' ref="[A-Z]+\d+(?::[A-Z]+\d+)?"', f' ref="{adr}"', mu['f'])
                cm = f' cm="{mu["cm"]}"' if mu['cm'] else ''
                return f'<c r="{adr}"{s} t="str"{cm}>{f}<v></v></c>'
            if wert is None or wert == '': return f'<c r="{adr}"{s}/>'
            if isinstance(wert, (datetime.date, datetime.datetime)):
                serial = (datetime.datetime(wert.year, wert.month, wert.day) - datetime.datetime(1899, 12, 30)).days
                return f'<c r="{adr}"{s}><v>{serial}</v></c>'
            if isinstance(wert, bool): wert = 'ja' if wert else 'nein'
            if isinstance(wert, (int, float)):
                return f'<c r="{adr}"{s}><v>{int(wert) if float(wert).is_integer() else wert}</v></c>'
            t = html.escape(str(wert), quote=False)
            raum = ' xml:space="preserve"' if t != t.strip() or '\n' in t else ''
            return f'<c r="{adr}"{s} t="inlineStr"><is><t{raum}>{t}</t></is></c>'

        # Zeilen neu aufbauen: Zellen außerhalb der Tabellenspalten bleiben erhalten
        anfang = x.index('<sheetData>') + len('<sheetData>'); ende = x.index('</sheetData>')
        alle = self._zeilen(x)
        ausgabe = []
        betroffen = set(range(self.r1 + 1, max(self.r2, neu_r2) + 1))
        for r in sorted(set(alle) | set(range(self.r1 + 1, neu_r2 + 1))):
            if r not in betroffen:
                ausgabe.append(alle[r].group(0)); continue
            fremd = {}
            if r in alle:
                fremd = {c: z for c, z in self._zellen(alle[r].group(0)).items() if not (self.c1 <= c <= self.c2)}
            if r <= neu_r2:
                d = daten[r - self.r1 - 1] if daten else {}
                tab = {self.c1 + i: zelle(i, r, d.get(sp)) for i, sp in enumerate(self.spalten)}
                zellen = {**fremd, **tab}
                k = kopf.replace(f'r="{self.r1 + 1}"', f'r="{r}"', 1)
            else:
                if not fremd: continue
                zellen = fremd
                k = re.match(r'<row [^>]*?>', alle[r].group(0)).group(0)
                k = k[:-2] + '>' if k.endswith('/>') else k
            ausgabe.append(k + ''.join(zellen[c] for c in sorted(zellen)) + '</row>')
        x = x[:anfang] + ''.join(ausgabe) + x[ende:]
        # Bereiche nachführen (Auswahllisten, bedingte Formate, auch in Erweiterungen)
        alt_r2 = self.r2

        def bereich_neu(m):
            a, ra, b, rb = m.group(1), int(m.group(2)), m.group(3), int(m.group(4))
            if ra == self.r1 + 1 and rb == alt_r2 and self.c1 <= spalte_nr(a) and spalte_nr(b) <= self.c2:
                return f'{a}{ra}:{b}{neu_r2}'
            return m.group(0)
        def sqref(m):
            return m.group(1) + re.sub(r'([A-Z]+)(\d+):([A-Z]+)(\d+)', bereich_neu, m.group(2)) + m.group(3)
        x = re.sub(r'(sqref=")([^"]*)(")', sqref, x)
        x = re.sub(r'(<xm:sqref>)([^<]*)(</xm:sqref>)', sqref, x)
        # Bezüge der bedingten Formate zeigen auf die erste Zeile und bleiben gültig
        dim = re.search(r'<dimension ref="([A-Z]+)(\d+):([A-Z]+)(\d+)"/>', x)
        if dim and int(dim.group(4)) < neu_r2:
            x = x.replace(dim.group(0), f'<dimension ref="{dim.group(1)}{dim.group(2)}:{dim.group(3)}{neu_r2}"/>')
        self.m.schreib(self.blatt, x)
        # Tabellenbereich und Filter
        tx = self.m.lies(self.datei)
        neu_ref = f'{spalte_buchst(self.c1)}{self.r1}:{spalte_buchst(self.c2)}{neu_r2}'
        tx = tx.replace(f' ref="{self.ref}"', f' ref="{neu_ref}"')
        self.m.schreib(self.datei, tx)
        self.ref, self.r2 = neu_ref, neu_r2
        return neu_r2

    def spalte_anfuegen(self, name, breite=None, stil_wie=None):
        """Neue Spalte rechts an die Tabelle (für Vorlage: Faktor, Regel/Quelle, Herkunft)."""
        if name in self.spalten: return
        tx = self.m.lies(self.datei)
        ids = [int(i) for i in re.findall(r'<tableColumn id="(\d+)"', tx)]
        h = hashlib.md5((self.name + name).encode()).hexdigest().upper()
        uid = '{%s-%s-%s-%s-%s}' % (h[:8], h[8:12], h[12:16], h[16:20], h[20:32])
        tx = re.sub(r'<tableColumns count="(\d+)">', lambda m: f'<tableColumns count="{int(m.group(1)) + 1}">', tx)
        tx = tx.replace('</tableColumns>', f'<tableColumn id="{max(ids) + 1}" xr3:uid="{uid}" name="{html.escape(name)}"/></tableColumns>')
        neu_c2 = self.c2 + 1
        neu_ref = f'{spalte_buchst(self.c1)}{self.r1}:{spalte_buchst(neu_c2)}{self.r2}'
        tx = tx.replace(f' ref="{self.ref}"', f' ref="{neu_ref}"')
        self.m.schreib(self.datei, tx)
        x = self.m.lies(self.blatt)
        kopf_adr = f'{spalte_buchst(neu_c2)}{self.r1}'
        alte_kopf = f'{spalte_buchst(self.c2)}{self.r1}'
        m = re.search(r'<c r="%s"([^>]*?)(?:/>|>.*?</c>)' % alte_kopf, x, re.S)
        stil = re.search(r' s="(\d+)"', m.group(1)).group(1) if m and re.search(r' s="(\d+)"', m.group(1)) else None
        s = f' s="{stil}"' if stil else ''
        zelle = f'<c r="{kopf_adr}"{s} t="inlineStr"><is><t>{html.escape(name, quote=False)}</t></is></c>'
        def kopfzeile(mm):
            z = mm.group(0)
            return z.replace('</row>', zelle + '</row>') if z.endswith('</row>') else z[:-2] + '>' + zelle + '</row>'
        x = re.sub(r'<row r="%d"[^>]*?(?:/>|>.*?</row>)' % self.r1, kopfzeile, x, count=1, flags=re.S)
        if breite and '<cols>' in x:
            x = x.replace('</cols>', f'<col min="{neu_c2}" max="{neu_c2}" width="{breite}" customWidth="1"/></cols>')
        self.m.schreib(self.blatt, x)
        self.spalten.append(name); self.c2 = neu_c2; self.ref = neu_ref
