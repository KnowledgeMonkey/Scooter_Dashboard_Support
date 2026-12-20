# G30 ID – lokaler Testbuild
Basis KnowledgeMonkey/Scooter_Dashboard_Support 83dbcc48cae3928b73e3aa2758773ac795191938, v4.3.
Geändert wurden ui.qml und scooter_support.lisp. Der Test tools/test_identity.cjs ist neu.
ID ist eine eigene Einstellungsgruppe im EEPROM (114–124), bewusst vom Profil-Export ausgenommen. Reset und Modellwechsel können die Werte zurücksetzen. Modell zuerst wählen. Leere Seriennummer verwendet die VESC-Kennung. Versionen haben je drei einzelne Dezimalstellen. Standard 7.0.0 wie upstream. Keine Änderung der CPU-ID, der tatsächlichen Firmware oder der SHFW-Erkennung. Beide Antwortplätze speichern die Absenderadresse. Vorberechnete Pakete gelten nur für 0x3e. DRV wird bei Anfrage gebildet.
Registerzuordnung nach https://wiki.scooterhacking.org/lib/exe/fetch.php?media=ninebot_es_scooter_protocol_918.pdf#page=9 (ES-Dokument, G30 mit Bridge unbestätigt).
Prüfungen erfolgreich
- py -X utf8 tools/check_lisp.py scooter_support.lisp
- py -X utf8 tools/check_qml.py ui.qml
- node tools/test_identity.cjs
- py -X utf8 -m unittest discover -s tools -p "test_*mode.py" (6)
- py -X utf8 tools/test_start_speed.py (3)
- git diff --check
- py -X utf8 tools/minify_lisp.py scooter_support.lisp build/scooter_support.lisp (15149/15315, knappe Reserve)
- VESC Tool 7.00 nach --offscreen --downloadPackageArchive im vorbereiteten Buildordner mit --buildPkgFromDesc pkgdesc.qml --testPkgDesc "vesc:maxim 120" --testPkgDesc "vesc:pronto" (Exit 0). Paket entpackt, QML bytegleich und Lisp inklusive pend2-src vorhanden.

Kein Hardwaretest. Vor Installation Einstellungen sichern. Nur im Stand mit frei angehobenem Antriebsrad testen. Nach Installation Lisp-Konsole auf image-save failed prüfen und :info kontrollieren. Bei Fehler Originalpaket wiederherstellen. Erst nach erfolgreichem Start und erneutem Auslesen die App-Verbindung prüfen. Keine Firmwareupdates über SHU auf den VESC anwenden.
