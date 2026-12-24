# Per iniziare

## Installazione
Installa BTDoor Security+ tramite HACS come repository personalizzato oppure copia `custom_components/btdoor_security_plus` nella configurazione di Home Assistant. Riavvia Home Assistant, quindi apri **Impostazioni → Dispositivi e servizi → Aggiungi integrazione** e seleziona BTDoor Security+.

## Configurazione
Usa lo stesso account MyHomeWeb autorizzato dal proprietario e utilizzato dall’app ufficiale Door Entry. Seleziona il gateway corretto e completa il provisioning SIP. Non copiare identità, certificati o credenziali da un’altra installazione.

### Campi della configurazione

| Campo | Che cosa inserire |
|---|---|
| **E-mail MyHomeWeb** | L’indirizzo e-mail con cui accedi all’app ufficiale Door Entry. |
| **Password MyHomeWeb** | La password dello stesso account. Home Assistant la conserva per rinnovare il certificato SIP. |
| **Nome dispositivo registrato (DeviceName)** | Il nome con cui Home Assistant viene registrato nel cloud BTicino. Lascia `HomeAssistant-BTicino-DoorEntry` o scegli un nome riconoscibile. |
| **Server SIP** | Il server SIP di BTicino. Lascia `sipserver.bs.iotleg.com`, a meno che BTicino non lo cambi. |
| **Verifica certificato del server SIP** | Disattivata per impostazione. Se attiva, Home Assistant controlla che il server sia davvero di BTicino, usando la catena di certificati ricevuta durante la configurazione. Se dopo averla attivata la connessione non riesce, disattivala di nuovo da *Riconfigura*. |
| **Gateway** | Compare solo se l’account ha più di un gateway. Scegli quello dell’impianto da collegare. |

Puoi cambiare questi valori in seguito con *Riconfigura*; il gateway resta lo stesso. Se BTicino rifiuta le credenziali salvate, Home Assistant chiede di nuovo e-mail e password.

## Opzioni
Apri **Impostazioni → Dispositivi e servizi → BTDoor Security+** e seleziona l’icona di configurazione. Nascondere un modulo ne rimuove dispositivo ed entità; le chiamate e l’apertura del cancello continuano a funzionare.

| Opzione | Predefinita | Effetto |
|---|---|---|
| **Visualizza stato Cloud** | Attiva | Connessione al cloud, sincronizzazione del gateway e autenticazione. |
| **Visualizza monitor SIP** | Attiva | Registrazione SIP, stato della linea e comunicazioni. |
| **Visualizza Monitor Chiamate** | Attiva | Stato, storico e statistiche delle chiamate, ultima chiamata. |
| **Visualizza Monitor Multimediale** | Attiva | Stato della sessione multimediale, codec e informazioni RTP/SRTP. |
| **Abilita comando rapido per assistenti vocali** | Disattivata | Crea un interruttore per Alexa e Google Assistant che apre il cancello **senza codice**. Chiunque possa comandare un dispositivo autorizzato può aprirlo: per questo l’attivazione richiede una conferma. |
| **Abilita Developer mode** | Disattivata | Aggiunge gli strumenti di diagnosi: monitor degli eventi, ispettore del runtime, autotest e report di supporto. |
| **Visualizza Diagnostica Avanzata** | Disattivata | Mostra il dispositivo Diagnostica Avanzata. Richiede la Developer mode. |
| **Modalità Support Debug** | *Disattivato* | *Supporto* e *Debug approfondito* registrano più dettagli. Usali solo mentre riproduci un problema, poi scarica la diagnostica dell’integrazione. |

## Prima verifica
Controlla che gateway e dispositivi logici compaiano una sola volta. Verifica Cloud e SIP, quindi premi `button.apri_cancello` soltanto quando è sicuro azionare il cancello fisico. Setup, reload e riavvio non devono mai aprirlo automaticamente.

Abilita Developer Mode o Support Debug solo durante la diagnosi. I Support Bundle sono sanitizzati ma vanno comunque trattati come privati.
