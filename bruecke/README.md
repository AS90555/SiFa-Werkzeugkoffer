# Brücke zur GBU-Excel des Fensterwerks

Die GBU-Excel bleibt die Oberfläche im Werk. Die Bibliothek ist das Gehirn dahinter. Zwischen beiden wandert nur ein anonymes Paket. Die Brücke gehört nicht zum Produkt.

## Kreislauf

1. **Excel → Paket:** `python3 bruecke/excel_paket.py <GBU_Fundamentstruktur.xlsx> bruecke/pakete/fensterwerk-excel.json`
   Quelle ist die anonymisierte Fassung der Excel (Musterwerk, Namen als N. N.). Übernommen werden Arbeitsplatz-Kennung und -Bezeichnung, Teilbereich, Lärmwert, Ablauf, Tätigkeiten, Arbeitsmittel mit Werkzeugen, Gefahrstoffe und die bisherige Beurteilung (ja/nein je G-Nummer mit Feststellung). Nicht übernommen: Führungskräfte, Verantwortliche, Termine, das Blatt mit Mitarbeiternamen. Namenskürzel in Texten werden durch „[Name]“ ersetzt.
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
