# Problemen oplossen

## Meldingen tijdens de configuratie

| Melding | Wat te doen |
|---|---|
| Kan geen verbinding maken met MyHomeWeb. | Controleer of Home Assistant het internet kan bereiken en probeer het opnieuw. |
| Onjuist e-mailadres of wachtwoord voor MyHomeWeb. Controleer de inloggegevens die u in de BTicino Door Entry-app gebruikt. | Meld u met hetzelfde e-mailadres en wachtwoord aan in de officiële Door Entry-app en voer ze opnieuw in. |
| De BTicino-cloud gaf een onverwacht antwoord. | Wacht een paar minuten en probeer het opnieuw. Blijft het probleem, lees dan het logboek. |
| Geen compatibele Door Entry-gateway gevonden. | Controleer in de Door Entry-app of dit account de gateway ziet. |
| Kan geen verbinding maken met de BTicino SIP-server. | Controleer de internetverbinding. Hebt u de certificaatcontrole van de SIP-server ingeschakeld, schakel die dan uit in het formulier en probeer het opnieuw. |
| De ingerichte SIP-gegevens of het certificaat zijn geweigerd. | Herhaal de configuratie vanaf de eerste stap. |
| Het BTicino SIP-apparaat kon niet worden ingericht of gevalideerd. | Herhaal de configuratie. Blijft het probleem, lees dan het logboek. Controleer of het account de geconfigureerde gateway ziet. Staat de certificaatcontrole van de SIP-server aan, schakel die dan uit via *Opnieuw configureren*. |
| Onverwachte fout. Controleer het Home Assistant-logboek. | Open **Instellingen → Systeem → Logboeken** en zoek naar `btdoor_security_plus`. |
| Deze gateway is al geconfigureerd. | U hoeft niets te doen: gebruik de bestaande vermelding of kies een andere gateway. |
| Het geselecteerde account bevat de geconfigureerde gateway niet. | Meld u aan met het account waartoe de geconfigureerde gateway behoort. |

## Meldingen in Home Assistant

| Melding | Wat te doen |
|---|---|
| BTicino-certificaat ontbreekt | Open *Opnieuw configureren* en voltooi de configuratie: het certificaat wordt opnieuw aangevraagd. |
| Herstart vereist voor BTDoor Assist-zinnen | Herstart Home Assistant één keer: de nieuwe zinnen worden bij het opstarten geladen. |

## De poort gaat niet open

1. Controleer of de SIP-verbinding geregistreerd is.
2. Kijk naar de poort voordat u het commando herhaalt. Viel de verbinding weg na het verzenden, dan kan de poort al open zijn: de integratie stuurt het commando niet vanzelf opnieuw.
3. Kies bij meerdere gateways welke u wilt openen.

## Een probleem melden

Open **Instellingen → Apparaten & diensten → BTDoor Security+** en kies **Diagnostische gegevens downloaden**. Gevoelige gegevens worden verwijderd, maar lees het bestand voordat u het deelt. Publiceer nooit wachtwoorden, certificaten of sleutels.

## De integratie verwijderen

1. Open **Instellingen → Apparaten & diensten → BTDoor Security+** en kies **Verwijderen** in het menu van de vermelding (met de naam **Bticino DS+ Suite**). Home Assistant verwijdert dan definitief de opgeslagen status, gebeurtenissen, **oproepgeschiedenis**, geëxporteerde bestanden, logboeken en ondersteuningsrapporten van deze integratie. Met de laatste vermelding worden ook de spraakzinnen verwijderd, behalve die u hebt aangepast. Kopieer de oproepgeschiedenis eerst naar een andere plek als u die wilt bewaren.
2. Verwijder BTDoor Security+ uit HACS of verwijder `custom_components/btdoor_security_plus`. **De certificaten in die map worden dan ook verwijderd.**
3. Tot en met versie 1.1.0-rc.17 blijven deze bestanden in de configuratiemap staan. Verwijder ze handmatig als u ze niet meer nodig hebt:
   - `custom_sentences/<taal>/btdoor_security_plus.yaml` en `.sha256`: de spraakzinnen.
   - `.storage/btdoor_security_plus.*`: opgeslagen status, gebeurtenissen en **oproepgeschiedenis**.
   - `btdoor_security_plus/`: geëxporteerde bestanden, indien aanwezig.
4. Herstart Home Assistant.

Bij het verwijderen wordt geen contact opgenomen met BTicino: Home Assistant wist de apparaatnaam die in de cloud is geregistreerd niet.
