# BTDoor Security+ — verifica e installazione sul sistema reale

**Stato del documento:** istantanea storica dell’installazione del 28 ottobre. Il successivo riavvio e tutti i controlli SSH sono completati nel [rapporto del 30 ottobre](POST_RESTART_VALIDATION_2026-10-30.md).

Data: 28 ottobre 2026. Home Assistant 2026.10.4, interfaccia di amministrazione remota.

## Stato della consegna

I file del commit `f6489f092280b2d358200602adb4dccdecec1742` sono stati copiati via SSH sul server.
**Il riavvio è riservato all'utente e non è stato eseguito. La nuova versione non è ancora validata in esecuzione.**
Il manifest continua a dichiarare `1.1.0-rc.15`: il numero versione, da solo, non distingue il pacchetto precedente dal candidato.

ZIP sorgente verificato: `btdoor-entry-plus-linux-ci-verified-f6489f0.zip`.
SHA256: `1d5777b665b831a5c592b10431c094ce4b572c33975ab7a0709149a1bd62b916`.

## Controlli effettivamente eseguiti

| Controllo | Esito e ambito |
| --- | --- |
| Amministrazione remota | Connessione e funzioni disponibili verificate |
| Home Assistant | 2026.10.4 RUNNING; integrazione BTDoor loaded prima della copia |
| Configurazione HA | Config check valido, nessun errore prima della copia |
| Cloud della versione precedente | Login riuscito; gateway configurato trovato |
| Certificati della versione precedente | File certificato e chiave presenti; scadenza certificato 16 luglio 2028 |
| TLS della versione precedente | Connessione TLS 1.3 riuscita; `verify_server=false` nella configurazione attuale |
| SIP della versione precedente | Test restituisce 200, runtime registrato; nessuna nuova registrazione forzata o sessione interrotta |
| Candidato su HA 2026.10.4 isolato | Import/API smoke PASS in ambiente Linux separato |
| Confronto codice installato/originale | Differenze esaminate; audit AST normalizzato senza differenze residue da rivedere |
| Copia SSH | 54 file aggiornati; tutti i 119 file del componente coincidono con il candidato |
| Integrità certificati/chiavi | SHA256 dei quattro file PEM invariati prima/dopo la copia |

Il test SIP può riusare la sessione già registrata; l'esito non dimostra un nuovo handshake SIP dopo un riavvio.
Il successo TLS dimostra la connessione, ma non chiude la verifica di sicurezza: la verifica dell'identità del server risulta disattivata. Nessuna impostazione TLS è stata cambiata.
I tempi dei singoli test diagnostici non costituiscono un benchmark di carico.

## Copie di ripristino

Backup HA completato e riscontrato nell'elenco. Nome e identificativo sono nella nota locale non pubblicata.
Il ripristino non è stato provato.

Copia aggiuntiva del componente sul server; percorso e SHA256 sono nella stessa nota locale.
Permessi: cartella riservata 0700, archivio 0600. Include codice e certificati; esclude log e cache Python.
Log, report di supporto e certificati non sono stati cancellati né sostituiti.

## Controlli precedenti, non rieseguiti in questa fase

La consegna del commit f6489f0 aveva superato Ruff/format, 347 test pytest, mypy,
coverage 95.01%, integrità e governance; tutti i controlli GitHub erano verdi.
Questa fase aggiunge il controllo isolato su HA 2026.10.4 e le evidenze del sistema reale:
non presenta i test precedenti come appena rieseguiti.

## Avvisi presenti prima della copia

Home Assistant aveva già segnalato l'uso di `via_device` deprecato e un'importazione
del gestore dispositivi nel ciclo eventi. L'integrazione era comunque caricata.
Questi avvisi vanno confrontati con i log dopo il riavvio e non attribuiti automaticamente all'aggiornamento.

## Handoff

1. L'utente riavvia Home Assistant e comunica il completamento.
2. Rileggere lo stato RUNNING e configurazione BTDoor loaded; controllare i log del nuovo avvio.
3. Ripetere i test Cloud/certificati/TLS/SIP e confrontare lo stato runtime con questa situazione di partenza.
4. Verificare le entità e l'interfaccia; pianificare separatamente le prove fisiche con l'utente presente.

Non sono stati eseguiti riavvio, rollback, apertura cancello, gestione chiamate attive o altri comandi fisici.
Restano non conclusi i collaudi reali di benchmark, ciclo di vita HA/HACS/rollback, sicurezza e UX.
BTDoor non risultava installato tramite HACS: questa copia SSH non certifica il ciclo di aggiornamento HACS.
La PR #1 resta draft; nessun merge o rilascio Final è stato eseguito in questa fase.
