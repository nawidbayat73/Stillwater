# STILLWATER — The Last Tide

**ECHØ Studios · ECHØ CEO Nawid**

Kapitel I–VII für Windows x64. Im Hauptmenü führt **Kapitel IV–VII · Nach der RIGEL** zum späteren Abschnitt. Nach Abschluss von Kapitel III erscheint dort ein direkter Einstieg in Kapitel IV.

## Wetterzeichen · v0.5.0

Am Nordkai legt Elias mit einem kardanisch gelagerten Messkompass an. Am Hafen hängen die Ketten des Bootsdavits über den Reusen. Auf Blackcliff dreht sich ein Schalenanemometer. Die Brücke der RIGEL trägt einen gegossenen Maschinentelegrafen. In den späteren Kapiteln laufen Schwungrad und Bandspulen passend zum Zustand von Pumpe und Archiv. In der Uferstraße steht ein überdachter Fischwagen. An der Fluchtroute hängt die Sturmglocke. Die Resonanzkammer beherbergt eine mehrstufige Fresneloptik.

Felsscans, fotografierte Tannenzweige und zwei Wolkenpanoramen prägen die Küste. Die Wasseroberfläche spiegelt auch sichtbare Stege und Gebäude. Das Kapitel mit der Sturmflut hat örtlich begrenzten Regen. Die Einstellung für reduzierte Bewegung blendet die Regenstriche aus.

- [Windows-ZIP mit EXE und beiden BAT-Dateien](https://media.githubusercontent.com/media/nawidbayat73/Stillwater/downloads-wetterzeichen/Stillwater-Wetterzeichen-Windows.zip)
- [Vollständige Ordnerstruktur mit Spiel, Blender-Dateien, Projekt und Tests](https://media.githubusercontent.com/media/nawidbayat73/Stillwater/downloads-wetterzeichen/Stillwater-Wetterzeichen-Ordnerstruktur.zip)
- [Kleine Download-BAT](https://raw.githubusercontent.com/nawidbayat73/Stillwater/downloads-wetterzeichen/Stillwater-Download.bat)
- [Bilder aus dem Spiel](https://raw.githubusercontent.com/nawidbayat73/Stillwater/downloads-wetterzeichen/Stillwater-Wetterzeichen-Spielbilder.jpg)

Kanal 16 hat eine gedruckte Skala, ein Empfangslicht und ein Handmikrofon mit Spiralkabel. Die Zeiger an beiden Pumpenpulten folgen den Ventilen. Die Bandspulen laufen nur in der Archivphase. Schritte klingen auf dem Holzsteg, auf Stahl, auf der Straße und im Flutwasser unterschiedlich.

Die neuen Speicherpunkte merken sich Pumpenventile, die Zeitphase, Maras Gesprächsfortschritt, den Ausgang hinter Haus Ward und die Ziffern am Nullsignal. Das Pausenmenü hält die Archivaufnahme an. Alte Spielstände übernehmen den darin enthaltenen Kapitel-, Aufgaben- und Fundfortschritt.

## Überarbeitete Schauplätze

Im neuen Einstieg hört Elias Maras Nachricht an Bord. Das rote Hafenlicht markiert den Anleger, bevor es über den Nordkai zur Straßensperre geht. Blackcliff, die RIGEL, der Gezeitenstollen und Platform 6 haben neue Ausstattungen, lesbare Schilder und szenenspezifisches Licht. Die überarbeitete Uferstraße verbindet die eingerichteten Häuser, Läden und Werkstätten. In der Resonanzkammer verändert sich das Licht und die Anlage reagiert auf jede Entscheidung.

Der Nordkai bekam neue Bootsmodelle, Hafenobjekte, Fahrzeuge und Küstenvegetation. Fotografische Texturen und Normalenkarten geben Holz, Fels, Asphalt und Metall mehr Tiefe. Wände, Türen, Geländer und größere Requisiten haben passende Kollisionskörper. Kleine Dekorationen wie Tassen und loses Papier lassen sich weiterhin aus der Nähe betrachten.

## Start

Entpacke das Windows-ZIP. Starte `Stillwater-The-Last-Tide.exe` oder `Stillwater-Starten.bat`. In Kapitel IV–VII bewegst du dich mit WASD und der Maus. E interagiert mit der Umgebung, F schaltet die Taschenlampe, Umschalt sprintet und Esc öffnet die Pause.

## Projekt bauen

`pack.py` erweitert die ursprüngliche Windows-x64-EXE aus Alpha 0.3.0 um den Wiederaufbau der späteren Kapitel. Auch eine bereits gepackte EXE der Versionen 0.4.3 und 0.5.0 eignet sich als Basis. In der Ordnerstruktur liegt sie unter `Spiel/Stillwater-The-Last-Tide.exe`. `game/scenery/` enthält die neuen 3D-Sets als GLB und die zugehörigen Layouts für Kollisionen, Licht und Interaktionspunkte. Die vollständige ZIP enthält die bearbeitbaren Szenen unter `Blender/` und die Spielmodelle unter `Projekt/game/scenery/`. Die fotografischen Oberflächen stammen von Poly Haven. [Quellen und Lizenz](art/surfaces/Quellen.md)

```sh
python3 pack.py PFAD/ZUR/BASIS.exe build/Stillwater-The-Last-Tide.exe
```

Für Änderungen an der Geometrie lassen sich die Modelle mit Blender 4.3.2 neu erzeugen. Für die Texturen werden Python 3, Pillow, NumPy und die DejaVu-Schriften benötigt.

```sh
python3 art/textures.py /tmp/stillwater-art/textures --game-maps game/finish
blender -b --python-exit-code 1 --python art/build_scenery.py -- game/scenery build/Stillwater-Uferstrasse.blend
blender -b --python-exit-code 1 --python art/build_campaign.py -- game/scenery build/Stillwater-Szenen.blend
blender -b --python-exit-code 1 --python art/build_coastal.py -- game/scenery build/Stillwater-Kueste.blend
python3 pack.py PFAD/ZUR/BASIS.exe build/Stillwater-The-Last-Tide.exe
```

Für Wetterzeichen kommen FFmpeg, curl und gltfpack hinzu. Die bereits gepackten GLBs und Spieltexturen sind im Repository enthalten. Wer diese Modelle bearbeiten möchte, kann sie mit den folgenden Befehlen erzeugen.

```sh
python3 art/prepare_nature.py /tmp/stillwater-natur
python3 art/needles.py /tmp/stillwater-natur
python3 art/weather_skies.py /tmp/stillwater-natur game/weather
python3 art/weather_surfaces.py game/weather
python3 art/weather_print.py /tmp/stillwater-art/textures/weather_print.jpg
blender -b --python-exit-code 1 --python art/build_weather.py -- game/scenery build/Stillwater-Wetterzeichen.blend
blender -b --python-exit-code 1 --python art/build_nature.py -- /tmp/stillwater-natur game/scenery build/Stillwater-Kuestennatur.blend
python3 pack.py PFAD/ZUR/BASIS.exe build/Stillwater-The-Last-Tide.exe
```

## Prüfung

Die Laufwegprüfungen steuern die Figur vom Boot bis zu Nora und bei Flut durch die Uferstraße. Die Kollisionsprüfung steuert die Figur gegen Hindernisse und durch geöffnete Türen in allen sieben Kapiteln. Die Kampagnenprüfung testet die späteren Übergänge und die drei Enden. Alle Befehle verwenden eigene Spielstände.

```sh
XDG_DATA_HOME="$(mktemp -d)" godot --headless --fixed-fps 60 --main-pack build/Stillwater-The-Last-Tide.exe --script tools/test_arrival.gd
XDG_DATA_HOME="$(mktemp -d)" godot --headless --fixed-fps 60 --main-pack build/Stillwater-The-Last-Tide.exe --script tools/test_shore.gd
XDG_DATA_HOME="$(mktemp -d)" godot --headless --fixed-fps 60 --main-pack build/Stillwater-The-Last-Tide.exe --script tools/test_campaign.gd
XDG_DATA_HOME="$(mktemp -d)" godot --headless --fixed-fps 60 --main-pack build/Stillwater-The-Last-Tide.exe --script tools/test_solids.gd
XDG_DATA_HOME="$(mktemp -d)" godot --headless --fixed-fps 60 --main-pack build/Stillwater-The-Last-Tide.exe --script tools/test_checkpoints.gd
```
