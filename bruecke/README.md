# Brücke zur GBU-Excel des Fensterwerks

Die GBU-Excel bleibt die Oberfläche im Werk. Die Bibliothek ist das Gehirn dahinter. Zwischen beiden wandert nur ein anonymes Paket. Die Brücke gehört nicht zum Produkt.

## Kreislauf

1. **Excel → Paket:** `python3 bruecke/excel_paket.py <GBU_Fundamentstruktur.xlsx> bruecke/pakete/fensterwerk-excel.json`
   Quelle ist die aktuelle Arbeits-Excel (seit 09.12.2026, Andre: im Fensterwerk wird mit der nicht anonymisierten Fassung gearbeitet). Die Excel selbst kommt nie ins Repository; das Paket ersetzt Namenskürzel durch „[Name]“ und Firmennamen durch „[Firma]“. Übernommen werden Arbeitsplatz-Kennung und -Bezeichnung, Teilbereich, Lärmwert, Ablauf, Tätigkeiten, Arbeitsmittel mit Werkzeugen, Gefahrstoffe und die bisherige Beurteilung (ja/nein je G-Nummer mit Feststellung). Nicht übernommen: Führungskräfte, Verantwortliche, Termine, das Blatt mit Mitarbeiternamen. Namenskürzel in Texten werden durch „[Name]“ ersetzt.
2. **Paket → Fall → Auswertung:** `node bruecke/lauf.js`
   Übersetzt jeden Arbeitsplatz über `zuordnung.json` in einen Fall, rechnet ohne KI und schreibt den Abgleich (`ausgabe/bruecke/abgleich.md`) und die Vorschläge (`ausgabe/bruecke/vorschlaege.json`).
3. **Vorschläge → Excel:** `python3 bruecke/vorschlaege_xlsx.py <GBU_Fundamentstruktur.xlsx> <Importdatei.xlsx>`
   Erzeugt eine eigene Importdatei mit den Blättern `24_Bibliothek_Vorschläge` und `04b_Faktoren` und einer Anleitung. Die GBU-Excel selbst wird nie von hier aus gespeichert, weil dabei Auswahllisten und bedingte Formatierungen verloren gingen.
4. **Lernen:** Was Andre in der Excel als relevant beurteilt und die Bibliothek nicht findet, steht im Abgleich unter „Übersehen“. Daraus werden Regeln als Entwurf mit offenem Beleg. Beleg und Freigabe laufen wie bei jeder Regel.

## Zuordnung (`zuordnung.json`, Entwurf)

- G-Nummern der Excel ↔ Gefährdungen der Bibliothek, dazu je G-Nummer der Faktor nach DGUV Grundsatz 311-003.
- T-Nummern ↔ Schritte (Vorgang, Ausführung, Material).
- Maschinenkategorie ↔ Ausführung; Werkzeuge und Gefahrstoffe über Suchmuster.
- Zwei Regeln der Übersetzung: an jeder Maschine wird Störungsbeseitigung angenommen; Treffer an Schritten mit Lösemittel oder Reiniger zählen auch für G-023.

Zeilen mit „unsicher“ oder „Lücke“ sind Annahmen und gehen an Andre.

## Muster-Excel und Erzeuger (seit 05.12.2026)

Die Bibliothek führt das Fachwissen, das System erzeugt die GBU-Excel je Branche oder Betrieb.

1. **Branchenvorlage ziehen:** `python3 bruecke/erzeuger.py branche <anonyme.xlsx> bruecke/branchen/fensterbau.json`
   Stammdaten, Zuordnungen, Tätigkeitskatalog und bisherige Beurteilungen der anonymen Excel als Daten.
2. **Leere Muster-Vorlage:** `python3 bruecke/erzeuger.py vorlage <anonyme.xlsx> <Muster-Vorlage.xlsx>`
   Alle betrieblichen Tabellen leer; Gefährdungskatalog G-001 bis G-034 mit Spalte Faktor; in 06 neu „Regel / Quelle“, ausgeblendet „Herkunft“ und „Im Audit bestätigt am“.
3. **Erzeugen:** `python3 bruecke/erzeuger.py erzeugen <Muster-Vorlage.xlsx> bruecke/branchen/fensterbau.json <Ziel.xlsx> [Betriebsname]`
   Füllt die Vorlage, rechnet die Bibliothek für jeden Arbeitsplatz, schreibt Tätigkeit zu Gefährdung (05) und Gefährdungen mit Maßnahmen, Quelle und Bewertung (06). Beurteilungen der Fachkraft bleiben unverändert (Herkunft „Sifa“).
4. **Prüfen:** `python3 bruecke/pruefen.py <Muster-Vorlage.xlsx> <Ziel.xlsx>` – jede Datenzeile trägt die Formeln der Vorlage, Auswahllisten und bedingte Formate sind vollständig und reichen bis ans Tabellenende.

Bewertung: Schwere je Gefährdung und Wahrscheinlichkeit aus der Häufigkeit stehen in `bibliothek/bewertung.json` (Entwurf, geeicht an 22 Bewertungen der Fachkraft: Risikoklasse in 19 Fällen gleich). Bestätigt wird im Audit anhand der Arbeitsplatzkarte.

## Maßnahmen mit amtlicher Quelle (seit 09.12.2026)

`python3 bruecke/quellen_import.py <GBU_Fundamentstruktur.xlsx> <Importdatei.xlsx>` (vorher `node bruecke/lauf.js`)

- **24_Maßnahmenkatalog:** nur Regeln mit geprüftem Beleg und Andres Freigabe; je Maßnahme Dokument und Fundstelle. Maßnahmen mit `fundstelle: keine` heißen „fachliche Empfehlung, ohne amtliche Fundstelle“.
- **25_Maßnahmen_Zuordnung:** jeder verschiedene Maßnahmentext aus Blatt 06 einmal, mit bis zu drei Katalogmaßnahmen; die Quelle rechnet sich per Formel aus dem Katalog. Die Zuordnung steht in `massnahmen_zuordnung.json`, Schlüssel ist ein Fingerabdruck des bereinigten Textes, damit kein betrieblicher Text im Repository steht. Neue Texte bekommen einen Wortvergleich als Vorschlag.
- **26_Zeilen_06:** je GM-Zeile der Merker „auf CTS-Karte“ und, wo nur der Merker steht, konkrete Maßnahmen der Bibliothek für diesen Arbeitsplatz.
- In der Excel nennt die Spalte „Regel / Quelle“ immer das amtliche Dokument, nie eine Regelnummer des Systems (Andre, 09.12.2026).
