# Der Kreislauf: finden, belegen, freigeben

Stand: 12.11.2026. Wie das System von selbst besser wird und trotzdem nur gilt, was im Regelwerk steht und Andre freigegeben hat. Gehört zu Meilenstein 1 und 2 der Roadmap. Den aktuellen Stand zeigt immer `LEITSTAND.md`.

## Was Trainieren bedeutet

Trainiert wird nicht die KI, sondern die Bibliothek: Wörterbuch, Stammdaten und Regeln, die ein festes Programm durchrechnet. Eine Trainingsrunde zeigt dem System Arbeitsplätze, stellt fest, was es übersieht oder ohne Anlass behauptet, und trägt das Fehlende ein. Zwischen den Runden lernt das System nichts von selbst; jede Änderung ist sichtbar und rückgängig zu machen. Belegen und Freigeben sind kein Training: Training macht vollständiger, gültig wird eine Regel durch Regelwerk und Freigabe.

| Festlegung | Inhalt |
| --- | --- |
| Feld | Betriebe der BGHM, gegliedert nach den zehn Gefahrtarifstellen (`lernen/abdeckung.json`, `feld: bghm`) |
| Rhythmus | zwei Lernrunden mit acht Arbeitsplätzen, dann eine Prüfrunde mit sechzehn |
| Messwert | nur die Prüfrunde; bei sechzehn Plätzen schwankt die Quote noch um etwa zehn Punkte, deshalb zählen zwei Prüfrunden hintereinander |
| Ziel | zweimal hintereinander mindestens 80 %, dazu sinkende Zahl der Funde ohne Anlass |
| Gegenprobe | Andres eigene Protokolle |
| Stopp | fällt die Quote einer Prüfrunde im Feld gegenüber der letzten, erst die Ursache klären |

Die Runden R004 bis R006 lagen bewusst außerhalb des Feldes (Erkundung). Sie werden nicht mit den Runden im Feld verglichen.

## Drei Schleifen

| Schleife | Frage | Wer arbeitet | Ergebnis |
| --- | --- | --- | --- |
| **Finden** (Runden) | Erkennt das System, was an einem fremden Arbeitsplatz gefährlich ist? | Sprecher, Übersetzer, Kern, Schiedsrichter | Trefferquote und Liste der Lücken |
| **Belegen** (Beleg-Läufe) | Steht jede Maßnahme wirklich im Regelwerk? | Prüfer und Gegenprüfer, Zitat-Kontrolle durch das Programm | Regel doppelt belegt oder zurück an die Werkbank |
| **Freigeben** (Pakete) | Würde ich das einem Kunden so sagen? | Andre | Regel gilt |

**Die Grenze:** Das System lernt von selbst, was ihm fehlt. Es entscheidet nicht von selbst, was gilt. Eine Regel gilt erst, wenn zwei unabhängige Prüfer sie mit wörtlichem Zitat belegt haben und Andre sie freigegeben hat. Wird sie danach geändert, verfallen Beleg und Freigabe von selbst (Fingerabdruck).

## Der Leitstand

`node lernen/leitstand.js` liest den ganzen Stand und schreibt `LEITSTAND.md`: was als Nächstes fällig ist, was auf Andre wartet, Kennzahlen, Runden, Beleg-Läufe. Jede Arbeitssitzung beginnt dort. So muss niemand im Kopf behalten, wo wir stehen.

Reihenfolge, nach der der Leitstand entscheidet:

1. Bibliothek fehlerhaft: reparieren.
2. Angefangenes zu Ende bringen: offener Beleg-Lauf, offene Runde, offene Lücken.
3. Stopp-Regel Belege: Sind weniger als ein Viertel der Regeln doppelt belegt, kommt ein Beleg-Lauf vor der nächsten Lernrunde.
4. Stopp-Regel Quote: Fällt die Quote einer Prüfrunde gegenüber der letzten vergleichbaren, wird erst die Ursache gesucht.
5. Reife Regeln als Freigabe-Paket an Andre.
6. Sonst: neue Prüfrunde.

## Schleife Finden

| Schritt | Befehl oder Agent | Wer sieht was |
| --- | --- | --- |
| Runde anlegen | `node lernen/runde.js neu pruef` | Das Programm wählt acht Aufträge aus `lernen/abdeckung.json`: schwache und selten geprüfte Faktoren zuerst, Branchen gemischt. Es schreibt fertige Aufträge nach `lernen/runden/<Runde>/auftraege/`. |
| Sprecher (2 Läufe, kleinstes Modell) | Auftrag `sprecher-1.md`, `sprecher-2.md` | Kennt nur Branche, Bereich und die elf Faktoren. Kennt die Bibliothek nicht. Schreibt Protokoll und verdeckte Wahrheit in eigenen Worten. |
| Übersetzer (2 Läufe) | Auftrag `uebersetzer-1.md`, `uebersetzer-2.md` | Kennt nur Protokoll, Stammdaten, Wörterbuch. Kennt weder Wahrheit noch Regeln. |
| Rechnen | `node lernen/runde.js system <Runde>` | Programm, ohne KI. |
| Schiedsrichter (je acht Plätze ein Lauf) | Auftrag `schiedsrichter-1.md`, bei Prüfrunden auch `schiedsrichter-2.md` | Vergleicht nach Bedeutung: getroffen, Rückfrage, verfehlt, unbegründet; Zusatzfunde berechtigt oder nicht. |
| Auswerten | `node lernen/runde.js auswerten <Runde>` | Bericht, Verlauf, Faktor-Statistik. |
| Lücken schließen | Leitung | Wörterbuch, dann Stammdaten, dann Regeln als Entwurf mit offenem Beleg. Danach `node lernen/runde.js geschlossen <Runde>`. |

Nach jeder Stufe: `node lernen/runde.js pruefen <Runde>`. Das Programm prüft Wortzahl, Form, ob jeder Anlass wörtlich im Protokoll steht, ob jeder Fall gültig ist und ob das Urteil vollständig ist. Agenten prüfen ihre Arbeit damit selbst.

**Lernrunde und Prüfrunde:** In einer Lernrunde werden die Lücken geschlossen. Als Messwert zählt nur eine Prüfrunde mit neuen Protokollen, an denen vorher nichts nachgebessert wurde.

**Vergleichbarkeit:** Bis R003 kannte der Sprecher die Gefährdungsliste der Bibliothek, die Quoten waren deshalb zu hoch. Seit R004 ist er blind. R004 ist der neue Ausgangswert.

## Schleife Belegen

| Schritt | Befehl oder Agent |
| --- | --- |
| Lauf zusammenstellen | `node beleg/vorbereiten.js`: die meistgenutzten, noch nicht doppelt belegten Regeln und Pflichten, in Paketen mit Aufträgen. |
| Prüfer (A) | bekommt die bisher behauptete Fundstelle als Hinweis. |
| Gegenprüfer (B) | bekommt keine Fundstelle, kennt den Bericht von A nicht, sucht Gründe dagegen. |
| Selbstkontrolle | `node beleg/pruefe-bericht.js <Bericht>`: Jedes Zitat muss wörtlich im Text stehen. |
| Zusammenführen | `node beleg/zusammenfuehren.js <Lauf>`, ansehen, dann mit `--uebernehmen`. |

Eine Aussage gilt als belegt, wenn A und B unabhängig ein Zitat liefern, das wörtlich im abgelegten Regelwerkstext steht. Eine Regel wird nur dann `geprueft`, wenn alle ihre Maßnahmen so belegt sind. Findet ein Prüfer einen Widerspruch zum Text, ist die Regel strittig und geht zurück an die Werkbank. Früher nur einfach geprüfte Regeln, die die Gegenprüfung nicht bestehen, fallen auf `offen` zurück.

Maßnahmen ohne Fundstelle werden gestrichen, umformuliert oder von Andre als Erfahrungswissen gekennzeichnet (`grundlage: erfahrung`). Sie erscheinen dann offen als Empfehlung der Fachkraft, nicht als Vorschrift.

Die Regelwerkstexte liegen außerhalb dieses öffentlichen Repositorys (Umgebungsvariable `REGELWERK_TEXT`, sonst der Nachbarordner `regelwerk-text`). Sie entstehen aus den PDF-Dateien im Regelwerk-Ordner auf Andres Rechner. Gesichert sind sie im privaten Repository `AS90555/Andr-Schenkelberger` (seit 01.12.2026); die Lern-Routine klont es nach `regelwerk-text`. Neue Textfassungen dort ablegen, das Repository bleibt privat.

## Schleife Freigeben

`node freigabe/paket.js` schreibt `freigabe/F<Nr>.md`: je Regel die Bedingung in Worten, die Gefährdung, jede Maßnahme mit beiden Zitaten. Andre antwortet im Gespräch. Erst dann trägt `node freigabe/setzen.js F<Nr> --von Andre` die Freigabe ein. Niemand sonst setzt eine Freigabe.

## Bekannte Schwächen und Gegenmittel

| Schwäche | Gegenmittel |
| --- | --- |
| Die Wahrheit stammt von einer KI und kann falsch sein. | Sie dient nur zum Finden von Lücken. Der Schiedsrichter darf sie als unbegründet verwerfen. Gültig wird eine Regel durch Regelwerk und Freigabe. |
| Sprecher und Bibliothek haben dieselben blinden Flecken. | Blinder Sprecher; Andres eigene Protokolle bleiben der Maßstab. |
| Zwei Prüfer derselben Bauart können denselben Fehler machen. | Der zweite sucht ohne Fundstelle und mit Gegenauftrag; das Programm prüft jedes Zitat wörtlich; am Ende entscheidet Andre. |
| Überanpassung an erzeugte Protokolle. | Prüfrunden ohne Nachbesserung, eingefrorene Testfälle, echte Protokolle als Gegenprobe. |
| Agenten tun mehr als verlangt. | Aufträge nennen erlaubte Werkzeuge und Dateien; die Programme prüfen das Ergebnis, nicht der Agent. |

## Kosten

Eine Lernrunde braucht fünf Agentenläufe (zwei kleine Sprecher, zwei Übersetzer, ein Schiedsrichter), eine Prüfrunde mit sechzehn Plätzen zehn, ein Beleg-Lauf mit zwei Paketen vier. Rechnen, Prüfen, Auswählen und Zusammenführen macht das Programm ohne KI.

## Selbstlern-Zyklus (seit 16.11.2026)

**Ziel:** Das System trainiert sich im Feld BGHM selbst, ohne Rückfrage und mit den kleinsten Modellen, die die Arbeit nachweislich schaffen. Am Ende jedes Zyklus steht ein Messwert.

**Ein Zyklus** sind zwei Lernrunden (je 8 Arbeitsplätze) und eine Prüfrunde (16 Arbeitsplätze), jede mit Lückenschluss. Nur die Prüfrunde ist der Messwert.

**So läuft er:** `node lernen/zyklus.js neu`, dann immer wieder `node lernen/zyklus.js weiter`. Der Befehl erledigt alles, was ohne Agenten geht (Runde anlegen, prüfen, rechnen, auswerten, Vorschlag übernehmen, Tests, Lernbuch, Leitstand, sichern) und nennt dann die Agenten, die zu starten sind, jeweils mit Modell und fertigem Auftrag. Sind sie fertig, wieder `weiter`. Das geht so lange, bis `FERTIG` oder `ANGEHALTEN` erscheint. Die Leitung braucht dafür kein Fachwissen und kann selbst ein kleines Modell sein.

**Wer was tut:**

| Rolle | Aufgabe | Modell |
| --- | --- | --- |
| Sprecher | schreibt Protokolle und verdeckte Wahrheit, kennt die Bibliothek nicht | klein |
| Übersetzer | macht aus dem Protokoll einen Fall | laut Eichprobe |
| Programm | rechnet die Gefährdungen, ohne KI | – |
| Schiedsrichter | urteilt nach Bedeutung: getroffen oder verfehlt | laut Eichprobe |
| Stichprobe | liest in der Prüfrunde zehn Treffer-Urteile gegen | mittel |
| Lückenschließer | schlägt vor, was der Bibliothek fehlt | mittel |
| Programm | prüft den Vorschlag an festen Schranken und übernimmt | – |

Welches Modell welche Rolle hat, steht in `lernen/modelle.json`.

**Schranken des Lückenschlusses** (`lernen/uebernehmen.js`). Der Lückenschließer ändert die Bibliothek nie selbst. Das Programm übernimmt nur:

- Neues. Bestehende Einträge und Regeln bleiben unverändert, belegte und freigegebene sowieso.
- Mit Anlass, der wörtlich in einem Protokoll steht.
- Regeln und Gefährdungen nur als Muster: zwei verschiedene Arbeitsplätze müssen den Anlass zeigen. Einzelfälle wandern in `lernen/offene-themen.json` und zählen beim nächsten Mal mit.
- Regeln immer als Entwurf mit offenem Beleg, nie doppelt zu einer bestehenden Bedingung.
- Wörterbucheinträge sind Fachwörter mit höchstens zwei Wörtern, keine Satzstücke (seit 17.11.2026).
- Einzelfälle ordnet der Lückenschließer zuerst den vorgemerkten Themen zu, damit ein Muster entstehen kann (seit 17.11.2026).
- Höchstens 6 Merkmale, 2 Gefährdungen, 10 Stammdaten, 12 Wörterbucheinträge und 4 Regeln je Runde.
- Nur, wenn danach alle Tests bestehen. Sonst wird alles zurückgenommen.

Was abgelehnt wurde und warum, steht je Runde in `uebernahme.json` und im Bericht des Zyklus (`lernen/zyklen/Z…md`).

**Was der Zyklus nicht tut:** Er setzt keinen Beleg und keine Freigabe. Er ändert keine bestehenden Regeln und keine Mangelarten. Er legt keine geplante Aufgabe an.

**Eichprobe für Modelle.** Bevor ein kleineres Modell eine Rolle bekommt, wiederholt es eine schon gelaufene Runde. Übersetzer: Das kleinere Modell darf keine Gefährdungen verlieren, die als Treffer gewertet waren. Schiedsrichter: mindestens 90 % gleiche Urteile wie das bisherige Modell, und nicht milder. Die Probeläufe liegen unter `lernen/runden/E…`.

**Anhalten.** Liefert ein Agent nach drei Versuchen nicht vollständig, hält der Zyklus an und sagt, was fehlt. Fällt die Quote einer Prüfrunde unter die vorige, läuft der Zyklus zu Ende und vermerkt die Stopp-Regel im Bericht. Sind zu Beginn weniger als 25 % der Regeln doppelt belegt, steht im Bericht, dass vor dem nächsten Zyklus ein Beleg-Lauf fällig ist.

## Belegt heißt: Kern belegt, Rest gekennzeichnet (seit 18.11.2026)

Bis 17.11. galt eine Regel nur dann als belegt, wenn jede einzelne Maßnahme wörtlich im Regelwerk stand. Organisatorische Maßnahmen wie „unterweisen“ stehen dort selten wörtlich; so blieben fast alle neuen Regeln „teilweise“, und je Beleg-Lauf wurden nur ein bis vier Regeln fertig.

Seit 18.11. gilt: Eine Regel ist belegt, wenn beide Prüfer unabhängig mindestens eine Maßnahme wörtlich belegen und keiner einen Widerspruch findet. Jede Maßnahme ohne doppelten Beleg bleibt stehen, bekommt `fundstelle: keine` und erscheint im Bericht als „fachliche Empfehlung, ohne Fundstelle“. Sie steht auf Andres Liste `freigabe/Massnahmen-ohne-Fundstelle.md`; er entscheidet je Maßnahme: Erfahrung, streichen oder Quelle nennen. Die Verbindlichkeit richtet sich nur nach den Quellen der belegten Maßnahmen. Für Pflichten bleibt es streng: jede Aussage doppelt belegt.

Die Läufe B001 bis B005 wurden ohne neue Prüfer nach dieser Regel neu ausgewertet: 52 statt 35 Regeln belegt.

## Lern-Routine (seit 01.12.2026)

Andre am 01.12.2026: Das System soll sich selbst aufbauen, lernen und Lücken schließen. Entschieden: drei Durchgänge pro Woche nachts (Mo, Mi, Fr), voller Umfang, Nachricht aufs Handy. Freigaben bleiben bei Andre. Seit 02.12.2026 jede Nacht, gekoppelt an die Freigabe: Warten mehr als 100 belegte Einträge auf Andres Freigabe, lernt die Routine nicht weiter, bis er nachgekommen ist (Belege und Listen laufen weiter).

Ein Durchgang (`node lernen/routine.js weiter`, so oft aufrufen, bis FERTIG erscheint):

1. **Vorrat.** Sind weniger als 40 freie Arbeitsplätze da, schlägt der Vorratsplaner (Sonnet, `agenten/vorratsplaner.md`) 48 neue vor. Etwa die Hälfte zielt auf vorgemerkte Themen aus `lernen/offene-themen.json`, damit sie ihren zweiten Fall bekommen und zur Regel werden können. `lernen/vorrat.js` nimmt nur an, was die Schranken einhält: Gruppe t01 bis t10, Faktoren 1 bis 11, kein Paar aus Branche und Bereich doppelt, keine Firmennamen, höchstens 60.
2. **Lernen.** Ein Selbstlern-Zyklus wie oben (zwei Lernrunden, eine Prüfrunde, Lückenschluss mit Schranken).
3. **Belegen.** Beleg-Lauf für die noch nie geprüften Regeln, höchstens 40, je Paket 5, Prüfer und Gegenprüfer auf Sonnet. Übernommen wird nur über `beleg/zusammenfuehren.js --uebernehmen`. Fehlen die Regelwerkstexte in der Umgebung, fällt der Schritt aus und der Bericht sagt es.
4. **Freigabe vorbereiten.** Freigabe-Paket, Liste der Regeln ohne Beleg, Liste der Maßnahmen ohne Fundstelle, Werkzeug neu bauen.
5. **Bericht.** `lernen/routinen/L00n.md`, Eintrag im Lernbuch, Leitstand, Sichern; eine Zeile `NACHRICHT:` für das Handy.

**Bremse.** Die Routine hält das Lernen an (`lernen/bremse.json`), wenn zwei Prüfrunden hintereinander unter 80 % liegen oder die Stichprobe weniger als 7 von 10 Treffer-Urteilen bestätigt. Dann laufen nur noch Belege und Listen. Lösen darf die Bremse nur Andre: `node lernen/routine.js bremse-loesen` erst nach seinem ausdrücklichen Wort.

**Beleg-Stau (seit 03.12.2026).** Stehen mehr als 80 Regeln ohne Beleg in der Bibliothek, lernt die Routine nicht weiter, bis Beleg-Läufe aufgeholt haben. Fällt das Belegen aus, steht das als Warnung in der Nachricht aufs Handy.

**Was die Routine nie tut:** Freigaben setzen, `grundlage: erfahrung` setzen, Schranken lockern, Protokolle ändern, weitere geplante Aufgaben anlegen.

**Kosten.** Ein Durchgang rund 3 bis 4 Millionen Tokens, 30 bis 60 Minuten.
