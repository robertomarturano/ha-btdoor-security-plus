# Problemi comuni

## Messaggi durante la configurazione

| Messaggio | Che cosa fare |
|---|---|
| Impossibile collegarsi a MyHomeWeb. | Controlla che Home Assistant raggiunga Internet, poi riprova. |
| E-mail o password MyHomeWeb errate. Verifica le credenziali usate nell’app BTicino Door Entry. | Accedi all’app ufficiale Door Entry con la stessa e-mail e la stessa password, poi inseriscile di nuovo. |
| Il cloud BTicino ha restituito una risposta inattesa. | Aspetta qualche minuto e riprova. Se continua, leggi il log. |
| Non è stato trovato alcun gateway Door Entry compatibile. | Controlla nell’app Door Entry che questo account veda il gateway. |
| Impossibile collegarsi al server SIP BTicino. | Controlla la connessione a Internet. Se hai attivato la verifica del certificato del server SIP, disattivala nel modulo e riprova. |
| Credenziali SIP o certificato generato rifiutati. | Ripeti la configurazione dal primo passo. |
| Impossibile registrare o verificare il dispositivo SIP BTicino. | Ripeti la configurazione. Se continua, leggi il log. Controlla che l’account veda il gateway configurato. Se la verifica del certificato del server SIP è attiva, disattivala da *Riconfigura*. |
| Errore imprevisto. Controlla il log di Home Assistant. | Apri **Impostazioni → Sistema → Log** e cerca `btdoor_security_plus`. |
| Questo gateway è già configurato. | Non serve fare nulla: usa la voce esistente o scegli un altro gateway. |
| L'account selezionato non contiene il gateway configurato. | Accedi con l’account che possiede il gateway configurato. |

## Avvisi in Home Assistant

| Messaggio | Che cosa fare |
|---|---|
| Certificato BTicino mancante | Apri *Riconfigura* e completa la configurazione: il certificato viene richiesto di nuovo. |
| Riavvio richiesto per le frasi Assist di BTDoor | Riavvia Home Assistant una volta: le nuove frasi si caricano all’avvio. |

## Il cancello non si apre

1. Controlla che la connessione SIP sia registrata.
2. Guarda il cancello prima di ripetere il comando. Se la connessione è caduta dopo l’invio, potrebbe essersi già aperto: l’integrazione non rimanda il comando da sola.
3. Con più gateway, scegli quale aprire.

## Segnalare un problema

Apri **Impostazioni → Dispositivi e servizi → BTDoor Security+** e scegli **Scarica diagnostica**. I dati sensibili vengono rimossi, ma leggi il file prima di condividerlo. Non pubblicare mai password, certificati o chiavi.

## Rimuovere l’integrazione

1. Apri **Impostazioni → Dispositivi e servizi → BTDoor Security+**, poi scegli **Elimina** dal menu della voce (si chiama **Bticino DS+ Suite**). Home Assistant cancella allora, in modo definitivo, stato salvato, eventi, **registro delle chiamate**, file esportati, log e rapporti di supporto di questa integrazione. Con l’ultima voce cancella anche le frasi vocali, tranne quelle modificate da te. Se vuoi conservare il registro delle chiamate, copialo prima altrove.
2. Rimuovi BTDoor Security+ da HACS, oppure elimina `custom_components/btdoor_security_plus`. **Si cancellano anche i certificati salvati in quella cartella.**
3. Fino alla versione 1.1.0-rc.17 questi file restano nella cartella di configurazione. Se non ti servono più, eliminali a mano:
   - `custom_sentences/<lingua>/btdoor_security_plus.yaml` e `.sha256`: le frasi vocali.
   - `.storage/btdoor_security_plus.*`: stato salvato, eventi e **registro delle chiamate**.
   - `btdoor_security_plus/`: file esportati, se presente.
4. Riavvia Home Assistant.

La rimozione non contatta BTicino: Home Assistant non cancella il nome del dispositivo registrato nel suo cloud.
