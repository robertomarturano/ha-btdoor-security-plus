# Aan de slag

## Installatie
Installeer BTDoor Security+ via HACS als aangepaste repository of kopieer `custom_components/btdoor_security_plus` naar de Home Assistant-configuratie. Herstart Home Assistant en kies onder **Instellingen → Apparaten & diensten → Integratie toevoegen** BTDoor Security+.

## Configuratie
Gebruik het door de eigenaar geautoriseerde MyHomeWeb-account van de officiële Door Entry-app. Selecteer de juiste gateway en voltooi de SIP-provisioning. Kopieer geen identiteiten, certificaten of aanmeldgegevens uit een andere installatie.

### Configuratievelden

| Veld | Wat u invult |
|---|---|
| **MyHomeWeb-e-mail** | Het e-mailadres waarmee u zich aanmeldt bij de officiële Door Entry-app. |
| **MyHomeWeb-wachtwoord** | Het wachtwoord van hetzelfde account. Home Assistant bewaart het om het SIP-certificaat te vernieuwen. |
| **Geregistreerde apparaatnaam (DeviceName)** | De naam waarmee Home Assistant in de BTicino-cloud wordt geregistreerd. Behoud `HomeAssistant-BTicino-DoorEntry` of kies een herkenbare naam. |
| **SIP-server** | De SIP-server van BTicino. Behoud `sipserver.bs.iotleg.com`, tenzij BTicino deze wijzigt. |
| **SIP-servercertificaat verifiëren** | Standaard uitgeschakeld. Indien ingeschakeld controleert Home Assistant met de certificaatketen uit de configuratie of de server echt van BTicino is. Mislukt de verbinding daarna, schakel de optie dan weer uit via *Opnieuw configureren*. |
| **Gateway** | Verschijnt alleen als het account meer dan één gateway heeft. Kies die van de installatie die u wilt verbinden. |

U kunt deze waarden later wijzigen via *Opnieuw configureren*; de gateway blijft dezelfde. Als BTicino de opgeslagen gegevens weigert, vraagt Home Assistant opnieuw om het e-mailadres en wachtwoord.

## Opties
Open **Instellingen → Apparaten & diensten → BTDoor Security+** en selecteer het configuratiepictogram. Als u een module verbergt, verdwijnen het apparaat en de entiteiten ervan; oproepen en het openen van de poort blijven werken.

| Optie | Standaard | Effect |
|---|---|---|
| **Cloudstatus tonen** | Aan | Cloudverbinding, gatewaysynchronisatie en authenticatie. |
| **SIP-monitor tonen** | Aan | SIP-registratie, lijnstatus en communicatie. |
| **Oproepbeheer tonen** | Aan | Oproepstatus, geschiedenis, statistieken en laatste oproep. |
| **Multimediamonitor tonen** | Aan | Status van de mediasessie, codecs en RTP/SRTP-informatie. |
| **Snelle spraakopdracht voor de poort inschakelen** | Uit | Maakt een schakelaar voor Alexa en Google Assistant die de poort **zonder code** opent. Iedereen die een geautoriseerd apparaat kan bedienen, kan de poort openen; daarom moet u het inschakelen bevestigen. |
| **Ontwikkelaarsmodus inschakelen** | Uit | Voegt hulpmiddelen voor probleemoplossing toe: gebeurtenismonitor, runtime-inspectie, zelftests en supportrapporten. |
| **Geavanceerde diagnostiek tonen** | Uit | Toont het apparaat Geavanceerde diagnostiek. Vereist de ontwikkelaarsmodus. |
| **Support-debugmodus** | *Uitgeschakeld* | *Ondersteuning* en *Diepgaande debug* leggen meer details vast. Gebruik ze alleen tijdens het reproduceren van een probleem en download daarna de diagnostische gegevens van de integratie. |

## Eerste controle
Controleer dat gateway en logische apparaten maar één keer verschijnen. Controleer Cloud en SIP en gebruik `button.apri_cancello` alleen wanneer fysieke bediening veilig is. Setup, reload en herstart mogen de poort nooit automatisch openen. Support Bundles blijven privé.
