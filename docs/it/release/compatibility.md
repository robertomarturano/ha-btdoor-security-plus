# Compatibilità

<!-- checkpoint-2026-10-30:start -->
## 2026-10-30

Il 30 ottobre 2026 il candidato installato ha superato i controlli senza azioni fisiche su Home Assistant 2026.10.4 dopo il riavvio dell’utente. Via SSH sono stati verificati tutti i 119 file e gli hash invariati di certificati e chiavi. Restano da completare ciclo di vita, HACS/rollback, sicurezza, prove fisiche e UX; questa evidenza non certifica una copia locale diversa.

[2026-10-30](../../validation/OCTOBER_2026_VALIDATION_STATUS.md).
<!-- checkpoint-2026-10-30:end -->

BTDoor Security+ è destinato a **Home Assistant Core dalla 2026.1.0 fino alla versione stabile corrente**. La linea corrente, ora 2026.12.x, è l’ambiente principale di validazione finale; la versione minima 2026.x viene accettata solo dopo il superamento dei relativi gate. Il solo import del codice non dimostra la compatibilità runtime.

Le evidenze sono separate tra compilazione, test automatici, runtime Home Assistant, gateway fisico, Alexa e Google Assistant. Installazione pulita, upgrade supportato, setup, reload, unload, riavvio, identità del registry e isolamento multi-entry sono gate obbligatori per la Stable.

Alexa dispone di evidenza reale di scoperta e funzionamento. Google Assistant è supportato architetturalmente tramite l’esposizione delle entità Home Assistant, ma è attualmente indicato come non verificato.
