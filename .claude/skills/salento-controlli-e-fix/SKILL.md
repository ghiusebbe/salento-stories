---
name: salento-controlli-e-fix
description: Eseguire e sistemare i controlli automatici di Salento Stories — validatore dati (Tools/validate_salento.py), dialetto (Tools/controlla_dialetto.py), compilazione C# (Tools/compila_csharp.py, Tools/librerie_unity.sh) e fallimenti CI (.github/workflows/controlli.yml). Usala prima di chiudere una modifica, quando fallisce un controllo o una GitHub Action, o quando l'utente chiede di "controllare tutto", "verificare se compila" o "sistemare gli errori".
---

# Controlli automatici e fix

Usa questa checklist prima di dire "fatto" o quando fallisce `.github/workflows/controlli.yml`.

## 1. Quale controllo lanciare

| Hai modificato | Comando (Linux / cloud) | Cosa deve uscire |
|---|---|---|
| JSON mondo, paesi, missioni, veicoli, personaggi | `python3 Tools/validate_salento.py` | `0 errori` |
| Dialetto in missioni, radio o `frasi_salento.json` | `python3 Tools/controlla_dialetto.py -a` | `0 errori` (esamina ogni avviso uno a uno) |
| Codice C# (`Assets/Salento/Scripts/`) | `python3 Tools/compila_csharp.py` | `C#: 0 errori` |
| Tutto insieme (prima di aprire PR) | tutti e tre i comandi sopra | `0 errori` ovunque |

Sul PC Windows dell'utente (senza Python di sistema), usa Blender:
```bash
B="/c/Program Files/Blender Foundation/Blender 4.4/blender.exe"
"$B" -b --python-exit-code 1 --python Tools/validate_salento.py
"$B" -b --python-exit-code 1 --python Tools/controlla_dialetto.py -- -a
```

## 2. Compilazione C# nelle sessioni cloud (senza Unity)

Se `python3 Tools/compila_csharp.py` non trova le librerie di Unity:
```bash
bash Tools/librerie_unity.sh   # una sola volta, scarica solo ~150 MB di librerie
python3 Tools/compila_csharp.py
```
In CI il workflow `.github/workflows/controlli.yml` usa la cache `unity-librerie-<versione>-1` e lancia:
```bash
python3 Tools/compila_csharp.py --unity unity-librerie/Editor/Data
```
Nota: anche se compila con `0 errori`, ricorda sempre all'utente se non hai potuto provare la scena dentro l'editor di Unity.

## 3. Come leggere e risolvere gli errori più comuni

- **`validate_salento.py`**: correggi direttamente il JSON segnalato (`world.json`, `towns/*.json`, `missions/*.json`) invece di aggiungere workaround nel codice C#.
- **`controlla_dialetto.py -a`**: carica la skill `salento-dialetto` prima di cambiare grafie o forme dialettali (Galatina, Lecce, Grecìa, Gallipoli non si mischiano).
- **`compila_csharp.py`**: controlla namespace (`Salento.*`), usings mancanti e firme modificate; non disattivare mai i controlli né lasciare file commentati.
- **Fallimento in GitHub Actions ("Controlli")**: guarda quale job è rosso (`dati` o `csharp`), riproducilo in locale con lo stesso comando esatto e sistema la causa radice.
