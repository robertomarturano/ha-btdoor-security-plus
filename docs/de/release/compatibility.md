# Kompatibilität

<!-- checkpoint-2026-10-30:start -->
## 2026-10-30

Am 30. Oktober 2026 bestand der installierte Kandidat nach dem Neustart durch den Nutzer die Prüfungen ohne physische Aktionen auf Home Assistant 2026.10.4. Über SSH wurden alle 119 Dateien sowie unveränderte Prüfsummen der Zertifikate und Schlüssel bestätigt. Vollständige Lebenszyklus-, HACS-/Rollback-, Sicherheits-, Geräte- und Oberflächenprüfungen stehen noch aus; die Ergebnisse zertifizieren keinen abweichenden lokalen Arbeitsstand.

[2026-10-30](../../validation/OCTOBER_2026_VALIDATION_STATUS.md).
<!-- checkpoint-2026-10-30:end -->

BTDoor Security+ zielt auf **Home Assistant Core 2026.1.0 bis zur aktuellen stabilen Version**. Die aktuelle Linie, derzeit 2026.12.x, ist die primäre Abschlussumgebung; eine Mindestversion gilt erst nach bestandenen Prüfungen. Ein erfolgreicher Import beweist keine Runtime-Kompatibilität.

Kompilierung, automatische Tests, Home-Assistant-Runtime, physisches Gateway, Alexa und Google Assistant sind getrennte Nachweise. Saubere Installation, Upgrade, Setup, Reload, Unload, Neustart, Registry-Identität und Multi-Entry-Isolation sind Stable-Pflichten.

Alexa ist real validiert. Google Assistant wird über die Home-Assistant-Entitätsfreigabe unterstützt, ist jedoch noch nicht verifiziert.
