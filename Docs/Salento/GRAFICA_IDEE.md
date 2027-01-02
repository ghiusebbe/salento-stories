# Idee di grafica: la lista del video, adattata al gioco

Lista vista dall'utente il 29/12/2026 (cosa dire all'IA per migliorare un gioco), confrontata con lo stile PS2 di [STILE.md](STILE.md) e con il telefono come bersaglio.

## Già nel gioco
| Voce | Dove |
|---|---|
| Color grade per ora del giorno: curva a esse, ombre e luci di due colori, neri e bianchi mai pieni, freno sui colori già accesi (rifatto il 2/1/2027 misurando un video scelto dall'utente, **non provato in Unity**) | `PsxPost.shader` + `World/SalentoAtmosphere.cs` |
| Vignettatura | stesso shader (`_SalentoGrade.w`) |
| Nebbia in lontananza | `SalentoBootstrap.cs`, `SalentoAtmosphere.cs` |
| Ombre morbide del sole | `SalentoAtmosphere.cs` |
| Cielo disegnato da noi (al posto dell'HDRI) | `World/Cielo.cs`, `Tools/genera_cielo.py` |
| Ciclo giorno/notte, lampioni | `SalentoAtmosphere.cs`, `World/Lampioni.cs` |
| Particelle (fumo, scintille, fuochi, gocce) | `Core/Effetti.cs` |
| **Bloom leggero** (29/12/2026, **non provato in Unity**) | `PsxPost.shader`, `bloom` in `PsxLook.cs` (0 lo spegne) |
| **Polvere nell'aria** (29/12/2026, **non provata in Unity**) | `World/Polvere.cs`: di giorno e all'aperto, spenta di notte, al chiuso e col temporale; metà su telefono |
| **Notte più chiara** (29/12/2026, **non provata in Unity**, chiesta dall'utente: troppi punti al buio fra un lampione e l'altro) | luce dei lampioni da 13 a 16 m di raggio (`Lampioni.cs`) e forza da 1,6 a 2,2 negli shader `Mondo`, `Asfalto`, `Facciata`, `Palazzo`, `Terreno`; ambiente notturno (`SalentoAtmosphere.cs`) schiarito di circa un terzo |
| **Occlusione ambientale finta** sulle facciate (29/12/2026, **non provata in Unity**) | `Tools/ao_facciate.py`: ombra in basso sul piano terra e sotto le cornici, scritta nelle 138 texture `facciata_*` (non nelle `_n`). Intensità = costanti in cima allo script. Dopo `genera_texture_citta.py` va rilanciato (le texture si rifanno da zero) |

## Da fare, in ordine di resa
1. **Vento** su alberi, ulivi e bandiere. Non fatto: gli alberi sono fusi in pezzi unici (`MeshBatcher`) col materiale `Mondo.shader` in comune, quindi serve un materiale o un colore dei vertici che dica cosa può ondeggiare.
2. ~~Polvere nell'aria~~ fatta.
3. **Ombre finte (blob)** sotto personaggi e auto, per risparmiare ombre vere sul telefono.
4. ~~Occlusione ambientale finta~~ fatta sulle facciate; restano muri di campagna, stradine e monumenti.
5. **Fasci di luce finti** (piani trasparenti) nelle chiese e all'alba. Mai volumetrico vero sul telefono.
6. Foschia più calda al tramonto; grana leggera (si nota poco, ultima).

7. **Luce sull'asfalto**: un po' di lucido (speculare) sotto i lampioni e i fari. Chiesto il 29/12/2026, non fatto: serve provare in Unity quanto il filtro PS2 lo mostra.

## Scartate per lo stile PS2 e il telefono
| Voce | Perché no |
|---|---|
| PBR textures, roughness | STILE.md: niente PBR. Un solo valore per materiale. |
| Detailed geometry | Poligoni pochi, tranne chiese e monumenti. |
| Planar reflection | Troppo pesante. Pozzanghere e vetrine si fingono. |
| Subsurface scattering | Con personaggi PS2 non si vede. |
| HDRI sky vero | Il cielo disegnato è già più leggero e coerente con la nebbia. |
| Volumetric light vero | Solo su PC, se mai. |

## Come chiederlo all'IA
Una richiesta sola, con l'effetto voluto e il vincolo: «Look tramonto salentino in stile PS2, fluido sul telefono: aggiungi polvere nell'aria e vento sugli ulivi».
