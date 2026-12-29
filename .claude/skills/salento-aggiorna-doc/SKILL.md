---
name: salento-aggiorna-doc
description: Sapere subito quale file di Docs/Salento/ aggiornare dopo una modifica in Salento Stories, senza rileggere tutta la cartella Docs/. Usala ogni volta che aggiungi o cambi qualcosa che si vede o si usa nel gioco, un modello 3D, un comando, una missione, una dipendenza o la struttura delle cartelle, per mantenere README.md corto e i documenti coerenti nello stesso commit.
---

# Aggiornare la documentazione giusta (senza rileggere tutto)

`README.md` deve restare **corto**: toccalo solo per numeri generali, requisiti o novità grosse.
Per tutto il resto, apri **solo** il file corrispondente qui sotto e aggiornalo nello stesso commit della modifica.

| Cosa è cambiato | File da aggiornare |
|---|---|
| Funzionalità visibile o giocabile aggiunta/rimossa | `Docs/Salento/COSA_CE.md` |
| Tasti, controlli o scorciatoie | `Docs/Salento/COMANDI.md` |
| Cartelle, script principali o organizzazione del repo | `Docs/Salento/STRUTTURA.md` |
| Modello 3D creato, rifatto o rimosso | `Docs/Salento/MODELLI_ELENCO.md` |
| Asset esterni CC0, fonti, autori o licenze | `Docs/Salento/CREDITI.md` |
| Trama, atti, personaggi principali, finale | `Docs/Salento/STORIA.md` |
| Elenco o dettagli delle missioni | `Docs/Salento/MISSIONI.md` |
| Regole di stile visivo, scala o misure | `Docs/Salento/STILE.md` |
| Nuovi file/cartelle o cambio di routing delle skill | `AGENTS.md` e `CLAUDE.md` |

## Regole rapide

- Non riscrivere pagine intere se basta aggiornare una riga o una sezione.
- Non duplicare lo stesso elenco in più file: ogni file ha un solo ruolo.
- Prima di pushare, controlla conflitti con `salento-git-parallelo` perché altre sessioni aggiornano spesso gli stessi elenchi.
