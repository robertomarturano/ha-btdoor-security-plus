# Erste Schritte

## Installation
Installieren Sie BTDoor Security+ über HACS als benutzerdefiniertes Repository oder kopieren Sie `custom_components/btdoor_security_plus` in die Home-Assistant-Konfiguration. Starten Sie Home Assistant neu und wählen Sie unter **Einstellungen → Geräte & Dienste → Integration hinzufügen** BTDoor Security+.

## Konfiguration
Verwenden Sie das vom Eigentümer autorisierte MyHomeWeb-Konto der offiziellen Door-Entry-App. Wählen Sie das richtige Gateway und schließen Sie die SIP-Bereitstellung ab. Kopieren Sie keine Identitäten, Zertifikate oder Zugangsdaten aus anderen Installationen.

### Einrichtungsfelder

| Feld | Was einzugeben ist |
|---|---|
| **MyHomeWeb-E-Mail** | Die E-Mail-Adresse, mit der Sie sich in der offiziellen Door-Entry-App anmelden. |
| **MyHomeWeb-Passwort** | Das Passwort desselben Kontos. Home Assistant speichert es, um das SIP-Zertifikat zu erneuern. |
| **Registrierter Gerätename (DeviceName)** | Der Name, unter dem Home Assistant in der BTicino-Cloud registriert wird. Behalten Sie `HomeAssistant-BTicino-DoorEntry` bei oder wählen Sie einen wiedererkennbaren Namen. |
| **SIP-Server** | Der SIP-Server von BTicino. Behalten Sie `sipserver.bs.iotleg.com` bei, sofern BTicino ihn nicht ändert. |
| **SIP-Serverzertifikat prüfen** | Standardmäßig deaktiviert. Wenn aktiviert, kontrolliert Home Assistant mit der bei der Einrichtung erhaltenen Zertifikatskette, ob der Server wirklich zu BTicino gehört. Schlägt die Verbindung danach fehl, deaktivieren Sie die Option über *Neu konfigurieren* wieder. |
| **Gateway** | Erscheint nur, wenn das Konto mehrere Gateways hat. Wählen Sie das Gateway der gewünschten Anlage. |

Diese Werte können Sie später über *Neu konfigurieren* ändern; das Gateway bleibt gleich. Lehnt BTicino die gespeicherten Zugangsdaten ab, fragt Home Assistant erneut nach E-Mail und Passwort.

## Optionen
Öffnen Sie **Einstellungen → Geräte & Dienste → BTDoor Security+** und wählen Sie das Konfigurationssymbol. Das Ausblenden eines Moduls entfernt sein Gerät und seine Entitäten; Anrufe und Toröffnung funktionieren weiter.

| Option | Standard | Wirkung |
|---|---|---|
| **Cloud-Status anzeigen** | Ein | Cloud-Verbindung, Gateway-Synchronisierung und Authentifizierung. |
| **SIP-Monitor anzeigen** | Ein | SIP-Registrierung, Leitungsstatus und Kommunikation. |
| **Anrufmanager anzeigen** | Ein | Anrufstatus, Verlauf, Statistiken und letzter Anruf. |
| **Multimedia-Monitor anzeigen** | Ein | Status der Mediensitzung, Codecs und RTP/SRTP-Informationen. |
| **Schnellen Sprachbefehl für das Tor aktivieren** | Aus | Erstellt einen Schalter für Alexa und Google Assistant, der das Tor **ohne Code** öffnet. Jede Person, die ein autorisiertes Gerät bedienen kann, kann es öffnen; deshalb muss das Aktivieren bestätigt werden. |
| **Entwicklermodus aktivieren** | Aus | Fügt Werkzeuge zur Fehlersuche hinzu: Ereignismonitor, Laufzeitinspektor, Selbsttests und Supportberichte. |
| **Erweiterte Diagnose anzeigen** | Aus | Zeigt das Gerät „Erweiterte Diagnose“. Erfordert den Entwicklermodus. |
| **Support-Debugmodus** | *Deaktiviert* | *Support* und *Tiefgehendes Debugging* zeichnen mehr Details auf. Nur verwenden, während ein Problem reproduziert wird; danach die Diagnosedaten der Integration herunterladen. |

## Erste Prüfung
Gateway und logische Geräte dürfen nur einmal erscheinen. Prüfen Sie Cloud und SIP und betätigen Sie `button.apri_cancello` nur bei sicherem Betrieb. Setup, Reload und Neustart dürfen das Tor niemals automatisch öffnen. Support Bundles bleiben privat.
