# G30-ID v2 – Prüfprotokoll
Lokale Weiterentwicklung von G30-ID auf Basis 83dbcc48cae3928b73e3aa2758773ac795191938. G30-ID.md dokumentiert v1. Die folgenden Werte ersetzen deren Testergebnisse. Keine Änderung der Bridge, des Dashboards oder der echten Firmware.
## Änderungen in scooter_support.lisp
- cache-frame baut im Zwischenpuffer und kopiert vollständige Antworten. Ungültiger Header löst Live-Aufbau aus. Zwei Antworten behalten ihre eigenen Zieladressen. Bei abgefangenem Fehler im Live-Aufbau geht das Dashboard-Paket separat raus.
- app-run-todo übernimmt Flags atomar. Sperren und Entsperren haben getrennte Bits, widersprüchliche gleichzeitige Wünsche werden verworfen. Geschwindigkeit wird vor Ausführung nochmals geprüft.
- Deaktiviertes Zusatzprofil bleibt auch bei App-Anforderung aus. PIN-Puffer wird nach Save im aktiven Dashboard-Modus neu erstellt.
- Bei abgelaufenem Watchdog entfällt die Tempomatprüfung. Bremse, Kalibrierung und Start erfordern vor neuer Freigabe das Loslassen des Gashebels. Die CAN-Minimumsuche verwendet explizit die lokale Variable.
- Xiaomi-Frames unter der Mindestlänge werden abgelehnt. Die zweistufige Warteschlange bleibt begrenzt. Schnelle Schreibvorgänge können bis zur nächsten Cache-Aktualisierung noch alte Werte zurücklesen.
- In der Lisp-Konsole last-app-error auslesen. nil bedeutet kein erfasster Fehler seit Start. settings, defaults, cache, controls, frame oder reply nennen die zuletzt betroffene Stufe, keine Rohdaten. Nicht jeder trap wird erfasst. Referenz https://github.com/svenssonjoel/lispBM/blob/master/doc/lbmref.md
## Verifikation
- py -X utf8 tools/check_lisp.py scooter_support.lisp und py -X utf8 tools/check_qml.py ui.qml erfolgreich.
- py -X utf8 -m unittest discover -s tools -p 'test_*.py' erfolgreich, 21 Tests insgesamt, davon 8 neue in tools/test_review.py. Enthält auch Tests des Release-Werkzeugs. Python-Modell ohne echte Thread- oder Timingtests.
- node tools/test_identity.cjs und git diff --check erfolgreich.
- py -X utf8 tools/minify_lisp.py scooter_support.lisp build/scooter_support.lisp erfolgreich, Warnung 15157/15315 Tokens.
- VESC Tool 7.00 wie v1, Exit 0. Entpackte QML bytegleich und neue Lisp-Symbole geprüft.
## Offen
WSL-Datenträger fehlen. Kein nativer LispBM-Lauf, kein Hardwaretest. Einstellungen sichern. Nur am gesicherten Prüfstand testen. Zunächst image-save und :info prüfen. Bei Fehler keine Fahrt. Anschließend Neustart, ID und PIN lokal prüfen, App ohne Firmwareupdate verbinden, Brems- und Tempomatverhalten kontrollieren. Für die SHU-Diagnose fehlen der genaue Abbruchpunkt und ein Mitschnitt ohne PIN und Seriennummer.
