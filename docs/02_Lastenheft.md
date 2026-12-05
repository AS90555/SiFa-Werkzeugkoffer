# Lastenheft

Stand: 12.11.2026. Was der SiFa-Werkzeugkoffer aus Sicht der Sifa können muss. Priorität: **Muss** (ohne das kein erster Kunde), **Soll** (wichtig, aber nicht blockierend), **Kann** (später). Stand: erfüllt, teilweise, offen.

## A Aufnahme des Betriebs

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| A1 | Betrieb erfassen: Branche, Beschäftigte, Jugendliche unter 18, Fremdfirmen und weitere Merkmale, die Pflichten auslösen | Muss | teilweise |
| A2 | Aufbau abbilden: Betrieb, Bereich, Arbeitsplatz, Schritte, entlang der Wertschöpfung | Muss | erfüllt |
| A3 | Je Arbeitsplatz: Personenzahl, Tätigkeit, Maschinen, Material, Stoffe, Umgebung, Sonderbetrieb | Muss | teilweise |
| A4 | Eingabe durch frei gesprochenes Rundgangsprotokoll, das in die Struktur übersetzt wird | Muss | teilweise, bisher von Hand durch Claude |
| A5 | Dieselbe Aufnahme auch ohne KI: über Wörterbuch und Oberfläche | Muss | teilweise |
| A6 | Eigene Beobachtungen der Sifa festhalten und gegen das Systemergebnis legen | Muss | erfüllt |
| A7 | Maschinen und Stoffe mit Belegen aufnehmen: Typenschild, Betriebsanleitung, Sicherheitsdatenblatt, Foto | Soll | teilweise, Datenblatt als Text |
| A8 | Was nicht in die Bibliothek passt, als Lücke sammeln statt passend biegen | Muss | erfüllt |
| A9 | Arbeit am Handy beim Rundgang und am Laptop bei der Auswertung, mit demselben Datenstand | Soll | offen |

## B Bibliothek und Rechtssicherheit

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| B1 | Gefährdungen aus der Kombination Material, Vorgang, Ausführung, Umgebung ableiten | Muss | erfüllt |
| B2 | Organisationspflichten aus Betriebsmerkmalen und aus dem Aufgenommenen ableiten | Muss | erfüllt, 17 Pflichten im Entwurf |
| B3 | Jede Maßnahme und Pflicht mit Quelle, Fundstelle, Ausgabestand und Verbindlichkeit | Muss | teilweise, 16 von 58 Regeln belegt |
| B4 | Freigabestatus je Regel; nur freigegebene Regeln gelten beim Kunden als geprüft | Muss | teilweise, Status vorhanden, Ablauf fehlt |
| B5 | Eigenschaften von Stoffen aus dem Sicherheitsdatenblatt ableiten | Muss | teilweise, vier Eigenschaftsgruppen |
| B6 | Fehlende Angaben erkennen und gezielt nachfragen | Muss | erfüllt |
| B7 | Abdeckung der Holzbranche: Tischlerei, Fensterbau, Möbel | Muss | teilweise |
| B8 | Abdeckung der Metallbranche: Zerspanen, Schweißen, Blech, Oberfläche | Soll | offen |
| B10 | Gliederung nach den elf anerkannten Gefährdungsfaktoren; je Arbeitsplatz ist jeder Faktor als betrachtet belegt | Muss | teilweise, Faktoren als Daten, Nachweis je Arbeitsplatz offen |
| B11 | Das Werkzeug erfüllt die Mindestanforderungen des DGUV Grundsatzes 311-003 an Handlungshilfen zur Gefährdungsbeurteilung | Muss | teilweise, Prüfliste im Pflichtenheft 2.3 |
| B12 | Besondere Personengruppen: Jugendliche, Schwangere und Stillende, Beschäftigte ohne ausreichende Deutschkenntnisse, Menschen mit Behinderung, Leiharbeitnehmer, Praktikanten, Berufsanfänger | Muss | teilweise |
| B9 | Querschnittsthemen: Bildschirm, Büro, Verkehrswege, Erste Hilfe, Brandschutz, elektrische Anlagen, psychische Belastung, biologische Arbeitsstoffe | Muss | offen; für die Faktoren 2, 4 und 10 gibt es noch keine Regel |

## C Ergebnisse für den Betrieb

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| C1 | Gefährdungsbeurteilung je Arbeitsplatz, dokumentiert mit Beurteilung, Maßnahmen, Wirksamkeit | Muss | teilweise, Inhalt ja, Dokument nein |
| C2 | Risikobewertung nach Nohl, umstellbar auf andere Verfahren | Muss | teilweise: Schwere je Gefährdung und Wahrscheinlichkeit aus Häufigkeit als Entwurf (`bibliothek/bewertung.json`), geeicht an Andres Bewertungen, im Erzeuger der GBU-Excel genutzt; Freigabe offen |
| C3 | Maßnahmenplan: Verantwortlicher, Termin, erledigt, Wirksamkeit geprüft | Muss | offen im neuen Kern, im Prototyp vorhanden |
| C4 | Pflichten-Check der Organisation mit Ist und Soll | Muss | teilweise, ohne Dokument |
| C5 | Gefahrstoffverzeichnis | Muss | teilweise |
| C6 | Arbeitsplatzkarte für die Führungskraft: Hauptgefahren, so soll es sein, das prüfst du | Muss | offen im neuen Kern |
| C7 | Betriebsanweisungen für Maschinen und Gefahrstoffe aus den aufgenommenen Daten | Muss | offen |
| C8 | Unterweisungen: Inhalte je Arbeitsplatz, Nachweis mit Unterschrift, Fristen | Muss | offen |
| C9 | Entscheidungsvorlage für den Unternehmer: das Wichtigste auf einer Seite | Soll | offen |
| C10 | Alle Dokumente druckfertig und als Datei | Muss | offen |

## D Laufende Betreuung

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| D1 | Begehung mit Protokoll, Fotos, Dringlichkeit, Unterschrift | Muss | im Prototyp vorhanden, nicht am neuen Kern |
| D2 | Prüfkataster: Arbeitsmittel, Prüfart, Frist, letzter Nachweis | Muss | im Prototyp angelegt |
| D3 | Vorsorgekartei: wer, welcher Anlass, Pflicht oder Angebot, wann | Muss | offen |
| D4 | Fristenübersicht über Unterweisungen, Prüfungen, Vorsorge, Überprüfung der Gefährdungsbeurteilung | Muss | offen |
| D5 | Änderungen im Betrieb aufnehmen: neue Maschine, neuer Stoff, Unfall | Soll | offen |

## E Sifa-Verwaltung

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| E1 | Einsatzzeit nach DGUV Vorschrift 2 berechnen | Muss | im Prototyp vorhanden |
| E2 | Stundennachweis je Kunde | Muss | offen |
| E3 | Jahresbericht je Kunde | Muss | offen |
| E4 | Protokoll des Arbeitsschutzausschusses | Soll | offen |
| E5 | Mehrere Kunden nebeneinander führen | Muss | teilweise |

## F Aktualität

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| F1 | Regelwerk als Dateien mit Ausgabestand ablegen | Muss | erfüllt für Gesetze, DGUV-Auswahl, TRGS, TRBS, ASR, TRLV |
| F2 | Änderungen am Regelwerk erkennen | Soll | offen |
| F3 | Betroffene Regeln, Kunden und Arbeitsplätze bei einer Änderung benennen | Soll | offen |
| F4 | Versionen der Bibliothek; jeder Kundenstand ist mit seiner Version eingefroren | Muss | teilweise, über das Repository |
| F5 | Alter von Sicherheitsdatenblättern überwachen | Soll | erfüllt |

## G Einsatz von KI

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| G1 | Protokoll in die Struktur übersetzen, mit Textstelle je Zuordnung und markierter Unsicherheit | Muss | teilweise |
| G2 | Sicherheitsdatenblätter und Betriebsanleitungen auslesen | Soll | teilweise |
| G3 | Belege prüfen: Steht die Aussage der Regel an der genannten Fundstelle? | Muss | teilweise, von Hand angestoßen |
| G4 | Unabhängige Gegenprüfung durch einen zweiten Agenten, der die erste Prüfung nicht kennt | Muss | offen |
| G5 | Lücken finden: Was verlangt eine Technische Regel, wozu die Bibliothek keine Regel hat? | Soll | offen |
| G6 | KI ändert nie Freigaben und nie Ergebnisse; jeder Vorschlag ist als Vorschlag erkennbar | Muss | erfüllt als Grundsatz |
| G7 | Alles, was KI tut, ist auch ohne KI möglich | Muss | teilweise |

## H Daten und Betrieb

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| H1 | Kundendaten getrennt vom Produkt ablegen | Muss | offen |
| H2 | Personenbezogene Daten schützen: Unterweisungsnachweise und Vorsorgekartei enthalten Namen | Muss | offen |
| H3 | Die KI erfährt nichts über den Kunden: Protokolle ohne Firmenname, Ort und Personennamen; der Bezug zum Kunden liegt allein bei der Sifa | Muss | als Arbeitsregel festgelegt, technische Prüfung offen |
| H4 | Sicherung außerhalb des Laptops | Muss | erfüllt für das Produkt, offen für Kundendaten |
| H5 | Läuft ohne Internet beim Rundgang | Soll | erfüllt für die Oberfläche |
| H6 | Umzug auf einen Server oder in eine App ohne Neubau von Bibliothek und Kern | Soll | erfüllt als Bauweise |

## I Qualität

| Nr. | Anforderung | Priorität | Stand |
| --- | --- | --- | --- |
| I1 | Gleiche Eingabe ergibt das gleiche Ergebnis | Muss | erfüllt |
| I2 | Jeder bearbeitete Fall ist ein automatischer Test | Muss | erfüllt für den Pilot |
| I3 | Fehlerhafte Daten werden beim Laden abgelehnt | Muss | erfüllt |
| I4 | Trefferquote je Protokoll wird gemessen und im Lernbuch geführt | Muss | erfüllt als Ablauf, noch ohne Messwerte |
| I6 | Jedes Ergebnis trägt den Hinweis, dass es die Beurteilung vor Ort nicht ersetzt und rechtlich unverbindlich ist | Muss | offen |
| I5 | Sprache der Ergebnisse: klar, ohne Fachjargon, für Führungskräfte und Beschäftigte verständlich | Muss | teilweise |
