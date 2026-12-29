---
name: salento-git-parallelo
description: Lavorare in sicurezza su git in Salento Stories quando più sessioni operano in parallelo — git fetch prima del push, pull selettivo di Git LFS solo per i file necessari, gestione conflitti su file condivisi (README.md, Docs/Salento/MODELLI_ELENCO.md, COSA_CE.md) e chiusura pulita. Usala prima di committare/pushare, quando ci sono conflitti di merge/rebase, o quando devi scaricare un file .blend/.fbx/.glb/.bin da Git LFS.
---

# Git con sessioni parallele e LFS selettivo

Altre sessioni lavorano in parallelo su questo repository e spesso toccano gli stessi file (`README.md`, `Docs/Salento/MODELLI_ELENCO.md`, `Docs/Salento/COSA_CE.md`).

## 1. Prima di pushare

1. Controlla lo stato e porta gli aggiornamenti remoti:
   ```bash
   git status
   git fetch origin
   ```
2. Se `origin/main` (o il branch di base) è andato avanti, allinea il tuo lavoro con rebase o merge **prima** di pushare:
   ```bash
   git pull --rebase origin main
   ```
3. Se ci sono conflitti su file di elenco o tabelle (`MODELLI_ELENCO.md`, `COSA_CE.md`, `README.md`, `CREDITI.md`):
   - **Non** buttare mai le righe aggiunte da altre sessioni (`ours`/`theirs` cieco).
   - Unisci entrambe le aggiunte mantenendo ordine e formattazione della tabella.

## 2. File pesanti e Git LFS (sessioni cloud)

Nel cloud i file `.blend`, `.fbx`, `.glb`, `.bin` sono segnaposto LFS da ~130 byte.
- **Non** fare `git lfs pull` di tutto il repo.
- Scarica solo i file che servono davvero al compito:
  ```bash
  git lfs pull --include="percorso/del/file.glb"
  ```
- Quando fai controlli solo su JSON, testo, Python o C#, non serve scaricare file LFS.

## 3. Prima del commit finale

- Verifica con `git diff --stat` di aver modificato solo file pertinenti al compito.
- Se hai aggiunto o modificato modelli, assicurati di aver aggiornato `Docs/Salento/MODELLI_ELENCO.md` nello stesso commit.
- Se hai lanciato i controlli (`salento-controlli-e-fix`), indica nel riepilogo finale cosa è stato verificato e cosa no.
