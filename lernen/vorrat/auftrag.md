# Auftrag Vorrat

Lies zuerst deine Arbeitsanweisung vollständig: `/home/claude/sifa-werkzeugkoffer/agenten/vorratsplaner.md`

- Schlage **48** neue Aufträge vor.
- Schreibe sie nach: `/home/claude/sifa-werkzeugkoffer/lernen/vorrat/vorschlag.json`
- Prüfe sie mit: `cd /home/claude/sifa-werkzeugkoffer && node lernen/vorrat.js uebernehmen --probe` und bessere nach, bis dort „in Ordnung“ steht.

## Gruppen und bisherige Zahl der Aufträge

- t01: 16
- t02: 18
- t03: 16
- t04: 15
- t05: 22
- t06: 18
- t07: 19
- t08: 17
- t09: 17
- t10: 18

## Die elf Gefährdungsfaktoren

1. Mechanische Gefährdungen
2. Elektrische Gefährdungen
3. Gefahrstoffe
4. Biologische Arbeitsstoffe
5. Brand- und Explosionsgefährdungen
6. Thermische Gefährdungen
7. Gefährdung durch spezielle physikalische Einwirkungen
8. Gefährdungen durch Arbeitsumgebungsbedingungen
9. Physische Belastung/Arbeitsschwere
10. Psychische Belastung
11. Sonstige Gefährdungen

## Vorgemerkte Themen, die einen zweiten Fall brauchen (33)

- Blei an Auswuchtgewichten: Hautkontakt und Staub
- Elektrolyt aus beschädigten oder offenen Akkus
- Zündquellen im explosionsgefährdeten Bereich
- Nachschlagen mit dem Hammer in Zwangshaltung beim Richten von Stahl
- Abtrennen des Angussrests mit dem Stanzwerkzeug: Schneiden oder Quetschen der Hände
- Nachlaufender Motor nach dem Abschalten
- Warme Luft ohne Fenster
- Wasserstoff und Kurzschluss bei Altbatterien ohne Lüftung
- Wegspringende Ventilfeder beim Spannen von Hand
- Zurückschnellende Umreifungsbänder beim Lösen am Coil
- Unbeteiligte am Durchgang im Gefahrenbereich einer Säge
- Bremsbelagstaub aus dem Ausblasen
- Ionisierende Strahlung bei der Röntgenprüfung
- Erfassen der Hände an Drahtführung und Werkzeug eines Federwindeautomaten
- Schwingendes Rohr beim Einheben mit dem Bagger in den Graben
- Restdruck beim Öffnen einer Kesseltür nach Druckphase
- Wegrollen eines Fahrzeugs auf dem Rollenprüfstand bei versagender Gurtsicherung
- Dämpfe und Hautkontakt bei Schmelzkleber
- Herabfallendes Werkzeug aus dem Korb auf Passanten
- Kippende schwere Drahtrolle quetscht Füße oder Hände
- Schweres Brett rutscht vom Rollengang
- Gabelhubwagen ohne Angabe zum Antrieb
- Wasserstoffperoxid-Kanister ohne Auffangwanne
- Brand bei Durchschlag eines Prüflings im Prüffeld
- Verkehrsunfall bei der Probefahrt im Straßenverkehr
- Kippen eines schweren Stapels beim Schichten
- Absturz von wackeligem Bock
- Laserstrahlung im Schutzgehäuse
- Verbrühen am heißen Bad beim Einhängen
- Quetschen eines Helfers beim Absenken der Hebebühne
- Fehlende Rettungsausrüstung beim Behältereinstieg
- Aufwirbelndes feines Restpulver im Silo
- Absturz auf steiler Leiter im Behälter

## Schon vorhanden (Branche: Bereich), nicht wiederholen

- Holz, kleine Tischlerei: Formatkreissäge im Maschinenraum
- Holz, Möbelfertigung: Lackierplatz, Lackieren von Hand
- Metall, Schlosserei und Metallbau: Schweißplatz
- Metall, Zerspanung: CNC-Drehmaschine mit Kühlschmierstoff
- Metallbau, Instandhaltung: Montagebucht der Betriebswerkstatt
- Holz, Tischlerei: Bankraum, Montage von Möbeln
- Holz, Möbelfertigung: Kantenanleimmaschine
- Metall, Blechbearbeitung: Hydraulische Abkantpresse
- Metall, Schlosserei: Schleifplatz für Schweißteile
- Metall, Metallbau: Pulverbeschichtung in der Kabine
- Metall, Maschinenbau: Bandsäge und Säulenbohrmaschine für Stahl
- Holz, Möbelfertigung: Plattenaufteilsäge
- Holz, Tischlerei: Furnierpresse
- Fensterbau: Endmontage und Verglasung von Hand
- Metall, Edelstahlverarbeitung: Schweißen und Beizen
- Metall, Maschinenbau: Konventionelle Konsolfräsmaschine
- Metall, Instandhaltung: Hallenleuchten tauschen aus der Arbeitsbühne
- Holz, Oberfläche: Lackraum mit Gefahrstofflager, Umfüllen
- Holz, Sägewerk: Gatter und Sortierband
- Holz, Treppenbau: Oberfräse und Schleifen von Hand, Ölen
- Holz, Fensterbau: Einzelteilbeschichtung an der Spritzanlage
- Metall, Gießerei: Schmelzofen und Abguss von Aluminium
- Metall, Härterei: Salzbad und Abschrecken
- Metall, Galvanik: Bäderstraße mit Säuren und Laugen
- Metall, Stahlbau: Brennschneiden und Heften großer Träger mit dem Hallenkran
- Metall, Werkzeugbau: Flachschleifmaschine und Erodieren
- Metall, Blechbearbeitung: Laserschneidanlage mit Be- und Entladen
- Kfz, Werkstatt: Hebebühne, Bremsen- und Ölwechsel
- Kfz, Karosserie und Lack: Spachteln, Schleifen, Lackierkabine
- Kfz, Reifenservice: Reifenmontage und Auswuchten, Radwechsel im Akkord
- Kfz, Werkstatt für Elektrofahrzeuge: Arbeiten am Hochvoltsystem
- Kunststoff, Spritzguss: Spritzgießmaschine, Werkzeugwechsel, Granulat
- Sägewerk: Rundholzplatz und Entrindung
- Hobelwerk: Vierseitenhobel und Abstapeln
- Holzhausbau: Abbundanlage und Wandelemente auf dem Montagetisch
- Palettenbau: Nagelautomat und Druckluftnagler
- Brennholz: Spaltmaschine und Wippkreissäge
- Leimholz: Presse für Brettschichtholz, Leimauftrag
- Tischlerei: Abricht- und Dickenhobel
- Tischlerei: Tischfräse mit Vorschubapparat
- Tischlerei: Bandsäge, geschweifte Teile
- Tischlerei: Breitbandschleifmaschine
- Tischlerei: Montage beim Kunden, Einbau einer Küche
- Möbelrestaurierung: Abbeizen und Ölen
- Innenausbau: Deckenverkleidung vom Rollgerüst
- Bootstischlerei: Laminieren und Schleifen am Rumpf
- Fenster in Serie: Profilieranlage für Fensterkanteln
- Fenster in Serie: Flutanlage für Imprägnierung und Grundierung
- Türen in Serie: Zargenfertigung an der Ummantelungsanlage
- Möbel in Serie: Bohr- und Dübelautomat, Korpuspresse
- Möbel in Serie: Verpackung und Kartonagenpresse
- Plattenwerk: Spänetrocknung und Presse
- Parkett: Mehrblattsäge und Lackierstraße mit UV-Härtung
- Treppenbau in Serie: CNC-Bearbeitungszentrum für Wangen
- Holzverarbeitung: Spänesilo und Absauganlage, Filterwechsel und Störung
- Dreherei: Konventionelle Drehmaschine, lange Wellen
- Maschinenbau: CNC-Fräszentrum, Rüsten und Werkzeugwechsel
- Maschinenbau: Montagehalle, Baugruppen mit dem Hallenkran
- Formenbau: Werkzeuge polieren, Spritzgießwerkzeug wechseln
- Kunststoffspritzgießerei: Spritzgießmaschine, Granulat, Entnahme
- Sondermaschinenbau: Inbetriebnahme und Probelauf, Fehlersuche
- Hydraulik: Schlauchleitungen fertigen und prüfen
- Maschinenservice: Reparatur einer Werkzeugmaschine beim Kunden
- Elektromechanik: Löten und Bestücken von Baugruppen
- Schmuckwaren: Goldschmiedeplatz: Löten, Polieren, Säurebad
- Kleinteilefertigung: Stanzautomat mit Bandzuführung
- Wälzlager: Rundschleifen und Waschen
- Ofenbau: Blechzuschnitt und Schamotte schneiden
- Dichtungen: Stanzen und Vulkanisieren
- Fahrzeugbau: Montageband, Schraubstationen im Takt
- Fahrzeugbau: Rohbau, Roboterzelle, Störung beseitigen
- Fahrzeugbau: Decklackkabine und Nacharbeit
- Fahrzeugbau: Achsmontage mit Manipulator
- Fahrzeugbau: Motoren- oder Rollenprüfstand
- Eisengießerei: Formanlage und Sandaufbereitung
- Gießerei: Putzerei: Schleifen und Strahlen von Gussteilen
- Druckgießerei: Druckgießmaschine und Trennmittel
- Härterei: Kammerofen mit Schutzgas, Chargieren
- Galvanik: Trommelanlage, Ansetzen der Bäder
- Feuerverzinkerei: Beize und Zinkkessel
- Industrielackiererei: Spritzstand für Nasslack, Farbmischraum
- Strahlbetrieb: Freistrahlraum
- Blechbearbeitung: Stanz-Nibbel-Maschine
- Blechbearbeitung: Tafelschere und Schwenkbiegemaschine
- Bandstahl: Spaltanlage, Coil einfädeln
- Fahrradwerkstatt: Montage und Reparatur, Akkus von Elektrofahrrädern
- Stahlbau: Zuschnitt mit Bandsäge und Brennschneidanlage
- Stahlbau: Montage auf der Baustelle, Träger setzen
- Metallbau: Balkon- und Treppenmontage beim Kunden
- Behälterbau: WIG-Schweißen an Edelstahl, Arbeiten im Behälter
- Schmiede: Lufthammer und Schmiedeofen
- Bauschlosserei: Tore und Antriebe montieren und prüfen
- Korrosionsschutz: Beschichten von Stahlbauteilen im Freien
- Aluminiumbau: Profile sägen und fräsen, Fenster- und Fassadenelemente
- Heizungsbau: Kesseltausch im Keller, Löten und Pressen
- Kälte- und Klimatechnik: Kältemittel umfüllen, Arbeiten auf dem Dach
- Brandschutztechnik: Sprinklerrohre montieren von der Hubarbeitsbühne
- Schiffswerft: Schweißen im Doppelboden
- Schiffswerft: Konservierung, Spritzen im Tank
- Landmaschinenwerkstatt: Reparatur am Mähdrescher, Hydraulik
- Staplerservice: Instandhaltung beim Kunden, Batteriewechsel
- Tankstellenservice: Arbeiten an Zapfsäule und Domschacht
- Kranservice: Prüfung und Wartung eines Hallenkrans
- Kfz-Werkstatt: Motorinstandsetzung und Teilewaschanlage
- Kfz-Werkstatt: Achsvermessung und Arbeitsgrube
- Nutzfahrzeugwerkstatt: Bremsen und Reifen am Lkw, Arbeiten in der Grube
- Autohaus: Fahrzeugaufbereitung, Waschhalle, Polieren
- Kfz-Werkstatt: Klimaservice und Arbeiten an der Kraftstoffanlage
- Motorradwerkstatt: Prüfstand und Probefahrt
- Karosseriewerkstatt: Richtbank, Trennen und Schweißen
- Kfz-Werkstatt: Scheibentausch und Arbeiten am Airbag
- Kfz-Werkstatt: Teilelager und Annahme, Altöl und Batterien
- Sägewerk: Besäumen und Kappen am Rollengang
- Holzimprägnierung: Kesseldruckanlage, Beschicken und Entleeren
- Holzpelletwerk: Pelletpresse und Siloanlage
- Zimmerei: Abbinden von Hand mit Kettensäge und Kettenstemmer
- Holzhausbau: Dachelemente mit dem Kran verladen
- Tischlerei: Formatkreissäge, Zuschnitt großer Platten allein
- Tischlerei: Furnierpresse und Leimauftrag
- Tischlerei: Lackieren im Spritzstand mit Wasserlack
- Möbelmontage: Ausliefern und Montage in Treppenhäusern
- Drechslerei: Drechselbank und Schleifen
- Fenster in Serie: Glaslager und Verglasen mit Sauggerät
- Möbel in Serie: Kantenanleimmaschine mit Schmelzkleber
- Türen in Serie: Lackierstraße mit Trockner
- Plattenwerk: Schleifstraße und Plattenlager
- Küchenfertigung: Kommissionierung und Verladen mit Stapler
- Maschinenbau: Härten und Richten von Wellen mit der Presse
- Maschinenbau: Lackieren großer Gestelle im Freien
- Getriebebau: Montage und Prüfstand mit Öl
- Werkzeugbau: Senkerodieren mit Dielektrikum
- Pumpenbau: Druckprüfung von Gehäusen
- Schraubenfabrik: Kaltumformpresse und Gewinderollen
- Federnfertigung: Federwindeautomat und Anlassofen
- Gerätebau: Pulverlackierung kleiner Teile
- Kettenfertigung: Biegen und Schweißen von Kettengliedern
- Uhren und Feinmechanik: Ultraschallreinigung und Arbeiten am Mikroskop
- Fahrzeugbau: Sitzmontage und Ergonomie am Band
- Anhängerbau: Fahrgestell schweißen und verzinkte Teile
- Fahrzeugbau: Endkontrolle und Rollenprüfstand
- Zulieferer: Kabelbaumfertigung am Formbrett
- Karosseriebau: Kleben und Abdichten mit Pistole
- Gießerei: Kernmacherei mit Kaltharz
- Schmiede: Gesenkschmiede mit Induktionserwärmung
- Ziehwerk: Drahtziehmaschine und Beizen
- Walzwerk: Kaltwalzen und Coil-Handling
- Oberflächentechnik: Gleitschleifen und Trocknen
- Metallbau: Geländer schweißen und verzinken lassen, Verladen
- Stahlbau: Schrauben hochfester Verbindungen in der Höhe
- Behälterbau: Röntgenprüfung von Schweißnähten
- Fassadenbau: Montage vom Hubsteiger
- Schlosserei: Gitterroste zuschneiden und schweißen
- Aufzugsbau: Montage im Schacht
- Rohrleitungsbau: Schweißen im Graben
- Lüftungsbau: Kanäle montieren in der Zwischendecke
- Industriemontage: Maschinenumzug mit Hubwagen und Kran
- Gerüstbau für Industrieanlagen: Auf- und Abbau in der Halle
- Kfz-Werkstatt: Unfallinstandsetzung, Airbagteile und Glasbruch
- Busbetrieb: Werkstatt für Busse, Arbeiten auf dem Dach
- Kfz-Werkstatt: Abgasuntersuchung und Probelauf in der Halle
- Sägewerk: Gattersäge, Blattwechsel und Schärfen
- Sägewerk: Schnittholz stapeln und trocknen in der Kammer
- Holzhausbau: Wandelemente aufrichten auf der Baustelle
- Parkettfabrik: Stäbe sortieren am Band
- Palettenbau: Nagelanlage und Stapeln von Paletten
- Maschinenbau: Instandhaltung: Getriebe tauschen mit Kettenzug
- Maschinenbau: Rundschleifen großer Walzen
- Maschinenbau: Hydraulikaggregat prüfen und befüllen
- Maschinenbau: Versand: Kisten bauen und verladen
- Werkzeugbau: Tuschieren und Probelauf an der Tuschierpresse
- Elektrogerätebau: Prüffeld mit Hochspannungsprüfung
- Leiterplattenfertigung: Ätzen und Galvanik
- Gerätebau: Bohren und Gewindeschneiden an der Säulenbohrmaschine
- Medizintechnik: Reinraum und Lasermarkieren
- Gerätebau: Lager mit Regalbediengerät und Kommissionieren
- Fahrzeugbau: Lackiererei, Schleifen von Hand und Spachteln
- Zulieferer: Spritzgießen und Entgraten von Kunststoffteilen
- Karosseriebau: Punktschweißzange am Balancer
- Fahrzeugbau: Batteriemontage für Elektrofahrzeuge
- Zulieferer: Härterei mit Durchlaufofen
- Gießerei: Schmelzbetrieb am Induktionsofen
- Gießerei: Ausleeren und Gussputzen mit Druckluftmeißel
- Feuerverzinkerei: Gestelle behängen und Zinkasche abziehen
- Galvanik: Hartverchromen und Badwartung
- Schmiede: Freiformschmieden am Manipulator
- Stahlbau: Strahlen und Grundieren großer Träger
- Metallbau: Fenster aus Aluminium einbauen auf der Baustelle
- Stahlbau: Brennschneiden von Blechen auf der Anlage
- Metallbau: Wintergarten montieren mit Glas
- Schlosserei: Kantbank und Schweißtisch in der Werkstatt
- Heizungsbau: Wartung von Gaskesseln beim Kunden
- Rohrleitungsbau: Pressen und Spülen von Leitungen im Neubau
- Industriemontage: Silo innen inspizieren
- Kältetechnik: Kälteanlage im Supermarkt warten
- Aufzugsbau: Wartung im Maschinenraum
- Kfz-Werkstatt: Hochvoltsystem eines Elektrofahrzeugs freischalten
- Kfz-Werkstatt: Reifenservice und Wuchten in der Saison
- Landmaschinenwerkstatt: Traktor reparieren, Zapfwelle und Hydraulik
- Motorradwerkstatt: Vergaser reinigen und Probefahrt
- Kfz-Werkstatt: Unterbodenschutz auftragen in der Grube
- Tischlerei: Treppenbau und Schleifen von Hand
- Tischlerei: Fenster einbauen beim Kunden mit Schaum
- Bootsbau: Mast und Rigg montieren in der Höhe
- Tischlerei: Absauganlage und Spänebunker reinigen
- Möbel in Serie: Polsterei mit Druckluftklammerer
- Fenster in Serie: Beschlagmontage am Band
- Türen in Serie: Leimpresse und Plattenzuschnitt im Takt
- Plattenwerk: Instandhaltung an der Kontipresse

Ändere nichts außer deiner Vorschlagsdatei. Antworte am Ende nur mit einer Zeile: Zahl der Aufträge, davon zu vorgemerkten Themen.
