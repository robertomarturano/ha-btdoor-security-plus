# Compatibiliteit

<!-- checkpoint-2026-10-30:start -->
## 2026-10-30

Op 30 oktober 2026 doorstond de geïnstalleerde kandidaat na de herstart door de gebruiker de controles zonder fysieke acties op Home Assistant 2026.10.4. Via SSH zijn alle 119 bestanden en ongewijzigde controlesommen van certificaten en sleutels bevestigd. Volledige levenscyclus-, HACS-/rollback-, beveiligings-, apparaat- en gebruikerstests blijven nodig; deze resultaten certificeren geen afwijkende lokale werkkopie.

[2026-10-30](../../validation/OCTOBER_2026_VALIDATION_STATUS.md).
<!-- checkpoint-2026-10-30:end -->

BTDoor Security+ richt zich op **Home Assistant Core 2026.1.0 tot en met de huidige stabiele versie**. De huidige lijn, nu 2026.12.x, is de primaire eindvalidatieomgeving; een minimumversie geldt pas na geslaagde controles. Alleen importeren bewijst geen runtimecompatibiliteit.

Compilatie, automatische tests, Home Assistant-runtime, fysieke gateway, Alexa en Google Assistant zijn afzonderlijke bewijssoorten. Schone installatie, upgrade, setup, reload, unload, herstart, registeridentiteit en multi-entry-isolatie zijn verplicht voor Stable.

Alexa heeft echte validatie. Google Assistant wordt ondersteund via Home Assistant-entiteitsblootstelling, maar is nog niet geverifieerd.
