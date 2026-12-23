# BTDoor Security+ — controlli dopo il riavvio

Data della verifica: 30 ottobre 2026. Il riavvio è stato eseguito dall'utente.
Questa verifica aggiorna lo stato «in attesa di riavvio» del rapporto del 28 ottobre.

## Esito

Home Assistant 2026.10.4 è RUNNING; BTDoor è loaded, abilitato e registrato SIP.
La configurazione HA è valida. Cloud connesso e nessuna chiamata attiva al momento dei test.
Il runtime riferisce connessione dal 29 ottobre 2026, ore 18:44:38 circa (Europe/Rome), successiva alla copia del pacchetto.

| Controllo eseguito dopo il riavvio | Esito |
| --- | --- |
| Stato integrazione | loaded, nessuna disabilitazione |
| Cloud | Login riuscito; un gateway, quello configurato, trovato |
| Certificati | Certificato e chiave presenti; scadenza certificato 16 luglio 2028 |
| TLS | Connessione TLS 1.3 riuscita; verifica server disattivata nella configurazione attuale |
| SIP | Servizio diagnostico restituisce 200; runtime registered=true |
| Ultimo errore runtime | null |
| Configurazione Home Assistant | valid, nessun errore |
| Entità individuate dalla ricerca BTDoor | 15 risultati; nessuno unavailable; riepilogo e ispettore runtime healthy |

Il sensore «ultimo errore Cloud» è unknown; login e stato Cloud risultano comunque positivi e il runtime non riporta un errore.
La ricerca delle entità era completa per la query; la scansione aggiuntiva delle configurazioni di automazioni e script era parziale per limiti di tempo. Non è stata usata per certificare le automazioni.
Il contatore di riconnessioni è 8, come nella verifica precedente: è un contatore storico, non otto nuovi errori.
Il test SIP può riusare la connessione già attiva e non forza una nuova registrazione. Nessuna sessione è stata chiusa per provarlo.

## Log e limiti

Nei risultati system_log filtrati su BTDoor non compaiono errori; restano due avvisi già presenti prima dell'aggiornamento:

- Parametro `via_device` deprecato nel registro dispositivi; HA ne annuncia la rimozione per 2027.8.
- Importazione del gestore dispositivi eseguita nel ciclo eventi durante il caricamento.

Il controllo TLS conferma la connessione, non una verifica completa di sicurezza: `verify_server=false` è rimasto invariato. Nessuna impostazione è stata modificata.

## Controllo file via SSH: superato

Accesso riuscito con la chiave privata locale indicata dall'utente. Il precedente blocco di autenticazione è risolto.
Il confronto in sola lettura dopo il riavvio conferma 119/119 file del componente uguali al pacchetto verificato, senza discrepanze.
Gli hash dei quattro PEM coincidono con quelli registrati dopo l'installazione del 28 ottobre: certificati e chiavi invariati.
La chiave SSH privata non è stata mostrata né inclusa nei report o negli archivi.
Non sono state cambiate credenziali, chiavi autorizzate, impostazioni di accesso o file sul server.

Pacchetto installato il 28 ottobre: commit `f6489f092280b2d358200602adb4dccdecec1742`.
ZIP: `btdoor-entry-plus-linux-ci-verified-f6489f0.zip`.
SHA256: `1d5777b665b831a5c592b10431c094ce4b572c33975ab7a0709149a1bd62b916`.
Il manifest continua a dichiarare 1.1.0-rc.15; l'identità dei file è stata verificata tramite SHA256, oltre al numero versione.

## Handoff

Il caricamento e i controlli non fisici dopo il riavvio sono passati.
Non sono stati eseguiti apertura cancello, prove di chiamata/audio/video, azioni su dispositivi, ulteriori riavvii o rollback.
Restano da collaudare le funzioni fisiche insieme all'utente, benchmark, ciclo HA/HACS/rollback, sicurezza e UX.
Ruff, pytest (347 test), mypy, coverage e governance erano già passati per il pacchetto consegnato; non sono stati rieseguiti in questa fase sul server.
Il superamento dei controlli diagnostici non chiude da solo il rilascio Final. La PR non è stata modificata o unita in questa fase.
