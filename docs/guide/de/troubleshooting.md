# Fehlerbehebung

## Meldungen bei der Einrichtung

| Meldung | Was zu tun ist |
|---|---|
| Verbindung zu MyHomeWeb nicht möglich. | Prüfen Sie, ob Home Assistant das Internet erreicht, und versuchen Sie es erneut. |
| MyHomeWeb-E-Mail-Adresse oder Passwort ist falsch. Prüfen Sie die in der BTicino Door Entry App verwendeten Zugangsdaten. | Melden Sie sich mit derselben E-Mail-Adresse und demselben Passwort in der offiziellen Door-Entry-App an und geben Sie beides erneut ein. |
| Die BTicino-Cloud hat eine unerwartete Antwort geliefert. | Warten Sie einige Minuten und versuchen Sie es erneut. Bleibt der Fehler, lesen Sie das Protokoll. |
| Kein kompatibles Door-Entry-Gateway gefunden. | Prüfen Sie in der Door-Entry-App, ob dieses Konto das Gateway sieht. |
| Verbindung zum BTicino-SIP-Server nicht möglich. | Prüfen Sie die Internetverbindung. Wenn Sie die Zertifikatsprüfung des SIP-Servers aktiviert haben, deaktivieren Sie sie im Formular und versuchen Sie es erneut. |
| Die bereitgestellten SIP-Zugangsdaten oder das Zertifikat wurden abgelehnt. | Wiederholen Sie die Einrichtung ab dem ersten Schritt. |
| Das BTicino-SIP-Gerät konnte nicht bereitgestellt oder validiert werden. | Wiederholen Sie die Einrichtung. Bleibt der Fehler, lesen Sie das Protokoll. Prüfen Sie, ob das Konto das konfigurierte Gateway sieht. Ist die Zertifikatsprüfung des SIP-Servers aktiv, deaktivieren Sie sie über *Neu konfigurieren*. |
| Unerwarteter Fehler. Prüfen Sie das Home-Assistant-Protokoll. | Öffnen Sie **Einstellungen → System → Protokolle** und suchen Sie nach `btdoor_security_plus`. |
| Dieses Gateway ist bereits konfiguriert. | Nichts zu tun: Verwenden Sie den vorhandenen Eintrag oder wählen Sie ein anderes Gateway. |
| Das ausgewählte Konto enthält das konfigurierte Gateway nicht. | Melden Sie sich mit dem Konto an, dem das konfigurierte Gateway gehört. |

## Hinweise in Home Assistant

| Meldung | Was zu tun ist |
|---|---|
| BTicino-Zertifikat fehlt | Öffnen Sie *Neu konfigurieren* und schließen Sie die Einrichtung ab: Das Zertifikat wird erneut angefordert. |
| Neustart für BTDoor-Assist-Sätze erforderlich | Starten Sie Home Assistant einmal neu: Die neuen Sätze werden beim Start geladen. |

## Das Tor öffnet sich nicht

1. Prüfen Sie, ob die SIP-Verbindung registriert ist.
2. Sehen Sie nach dem Tor, bevor Sie den Befehl wiederholen. Brach die Verbindung nach dem Senden ab, kann es sich bereits geöffnet haben: Die Integration sendet den Befehl nicht von selbst erneut.
3. Wählen Sie bei mehreren Gateways, welches geöffnet werden soll.

## Ein Problem melden

Öffnen Sie **Einstellungen → Geräte & Dienste → BTDoor Security+** und wählen Sie **Diagnose herunterladen**. Sensible Daten werden entfernt, lesen Sie die Datei aber vor dem Weitergeben. Veröffentlichen Sie niemals Passwörter, Zertifikate oder Schlüssel.

## Die Integration entfernen

1. Öffnen Sie **Einstellungen → Geräte & Dienste → BTDoor Security+** und wählen Sie im Menü des Eintrags (er heißt **Bticino DS+ Suite**) **Löschen**. Home Assistant löscht dann endgültig den gespeicherten Zustand, die Ereignisse, den **Anrufverlauf**, exportierte Dateien, Protokolle und Support-Berichte dieser Integration. Mit dem letzten Eintrag werden auch die Sprachsätze gelöscht, außer den von Ihnen geänderten. Kopieren Sie den Anrufverlauf vorher an einen anderen Ort, wenn Sie ihn behalten möchten.
2. Entfernen Sie BTDoor Security+ aus HACS oder löschen Sie `custom_components/btdoor_security_plus`. **Dabei werden auch die in diesem Ordner gespeicherten Zertifikate gelöscht.**
3. Bis Version 1.1.0-rc.17 bleiben diese Dateien im Konfigurationsordner. Löschen Sie sie von Hand, wenn Sie sie nicht mehr benötigen:
   - `custom_sentences/<Sprache>/btdoor_security_plus.yaml` und `.sha256`: die Sprachsätze.
   - `.storage/btdoor_security_plus.*`: gespeicherter Zustand, Ereignisse und **Anrufverlauf**.
   - `btdoor_security_plus/`: exportierte Dateien, falls vorhanden.
4. Starten Sie Home Assistant neu.

Beim Entfernen wird BTicino nicht kontaktiert: Home Assistant löscht den in dessen Cloud registrierten Gerätenamen nicht.
