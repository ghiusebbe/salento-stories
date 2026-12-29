# Salento Stories

Gioco open-world in Unity 6 ambientato nel Salento (il repository si chiama ancora GTA-Galatina). L'utente non scrive codice e non
modella a mano: chiede in italiano, spesso dal telefono, e guarda il risultato in immagini o giocando.
Rispondi in italiano, con parole semplici, e mostra anteprime quando c'è qualcosa da vedere.

> Questo file è l'equivalente di [CLAUDE.md](CLAUDE.md) per gli agent che leggono `AGENTS.md`. Le regole `salento-*` vincono sempre sulle skill generiche in inglese.

## Dove sta cosa (e quale skill caricare prima)

Carica la skill del tema **prima** di toccare i file: contiene regole che dal codice non si vedono.

| Cosa / Richiesta | Dove | Skill da usare |
|---|---|---|
| Codice di gioco (C#, namespace `Salento.*`), prestazioni, lag, FPS | `Assets/Salento/Scripts/` | `salento-unity` |
| Mondo: paesi, strade, luoghi/POI, import OSM | `Assets/Salento/Resources/Salento/world.json`, `towns/` | `salento-mondo` |
| Missioni e struttura JSON dei capitoli | `Assets/Salento/Resources/Salento/missions/` | `salento-missioni` |
| Trama, svolte, archi dei personaggi, finale | `Docs/Salento/STORIA.md`, missioni principali | `salento-storia` |
| Umanizzare dialoghi, ritmo, comicità | battute in missioni, radio, passanti | `salento-dialoghi` |
| Dialetto salentino (scrivere, tradurre, verificare) | battute, `frasi_salento.json`, `Tools/controlla_dialetto.py` | `salento-dialetto` |
| Modelli 3D (edifici, piazze, veicoli, personaggi) | `Modelli/`, `Tools/`, `Assets/Salento/Modelli/` | `salento-modelli-3d` |
| Monumenti ai caduti, statue su piedistallo, busti, cippi | `Modelli/`, `Tools/` (con `salento-modelli-3d` + `salento-mondo`) | `salento-monumenti-statue` |
| Veicolo nuovo da disegni ortogonali / moto da foto | `Modelli/`, `Tools/` (dopo `salento-modelli-3d`) | `salento-veicolo-da-disegni` |
| Insegne, stemmi delle marche, loghi, targhe | `Tools/stemmi.py`, `Tools/insegne_galatina.py`, `Tools/grafiche_ia/` | `salento-grafiche` |
| Validazione dati, dialetto, compilazione C# e CI | `Tools/validate_salento.py`, `Tools/compila_csharp.py`, `.github/workflows/controlli.yml` | `salento-controlli-e-fix` |
| Git con sessioni parallele, LFS selettivo, conflitti, PR | repo root, `README.md`, `Docs/Salento/MODELLI_ELENCO.md` | `salento-git-parallelo` |
| Aggiornare la documentazione giusta dopo una modifica | `Docs/Salento/` | `salento-aggiorna-doc` |

Per le skill generiche in inglese presenti in `.claude/skills/`, leggi prima `salento-unity/skill-generiche.md` per sapere quando usarle e cosa cambia qui.

## Evita di rileggere tutto il progetto

Non scansionare a tappeto `Assets/` o `Docs/Salento/`: apri solo il file che serve al compito.

| Se devi capire... | Apri subito |
|---|---|
| Cosa c'è già nel gioco | `Docs/Salento/COSA_CE.md` |
| Come è organizzato il repo | `Docs/Salento/STRUTTURA.md` |
| Comandi di gioco | `Docs/Salento/COMANDI.md` |
| Stile visivo e misure | `Docs/Salento/STILE.md` |
| Trama attuale | `Docs/Salento/STORIA.md` |
| Missioni | `Docs/Salento/MISSIONI.md` |
| Elenco modelli 3D | `Docs/Salento/MODELLI_ELENCO.md` |
| Flusso modelli / render | `Docs/Salento/MODELLI.md`, `Docs/Salento/WORKFLOW_VELOCE.md` |
| Crediti e licenze | `Docs/Salento/CREDITI.md` |

## Dove stai lavorando

Controlla una volta, all'inizio: `command -v blender python3`.

| | PC dell'utente (Windows) | Sessione cloud (Linux) |
|---|---|---|
| Python | Non c'è: usa Blender (`"$B" -b --python <script> -- <argomenti>`) | `python3`, con numpy e pillow |
| Blender 4.4 | `B="/c/Program Files/Blender Foundation/Blender 4.4/blender.exe"` | `B=blender`, se già installato; se manca, dillo |
| Unity 6000.6.3f1 | Installato; compilazione in batch (vedi `salento-unity`) | Non c'è. Usa `UnityMCP` se collegato; altrimenti compila solo il C# e di' che non hai provato in Unity |
| File pesanti (`.blend`, `.fbx`, `.glb`, `.bin`) | Presenti | Segnaposto Git LFS da 130 byte: `git lfs pull --include="<percorso>"` solo per quelli che servono |

## Controlli prima di dire "fatto"

```bash
python3 Tools/validate_salento.py        # dati di gioco: "0 errori"
python3 Tools/controlla_dialetto.py -a   # dialetto: "0 errori"; guarda gli avvisi uno a uno
```

Per il codice C# nelle sessioni cloud:
```bash
bash Tools/librerie_unity.sh             # solo la prima volta
python3 Tools/compila_csharp.py          # "C#: 0 errori"
```

## Regole fisse

- **Dati prima del codice**: missioni, luoghi, veicoli e personaggi si cambiano nei JSON.
- **Stile PS2 con misure vere** (`Docs/Salento/STILE.md`). Niente persone, clan o marchi reali.
- **README**: resta corto. Aggiorna invece il file di dettaglio in `Docs/Salento/` nello stesso commit (vedi `salento-aggiorna-doc`).
- **Modelli**: aggiorna `Docs/Salento/MODELLI_ELENCO.md` nello stesso commit quando fai, rifai o togli un modello.
- **Sessioni parallele**: fai sempre `git fetch` prima di pushare (vedi `salento-git-parallelo`).
- Asset esterni solo CC0 o con licenza compatibile, annotati dove dice `salento-modelli-3d`.
