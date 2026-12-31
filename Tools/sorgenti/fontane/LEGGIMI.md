# Fontane vere dei paesi

41 fontane di piazze, ville e rotonde, più la fontanina di ghisa dell'Acquedotto (una sola forma per tutte, chiesto dall'utente il 31/12/2026).
La Fontana di Piazza Mazzini a Lecce, la Pupa di Galatina, la Cascata di Leuca, la Fontana Greca e quella del Toro hanno i loro modelli a parte.

| Cosa | Dove |
|---|---|
| Quali sono, dove stanno, quali punti di OpenStreetMap non sono fontane | `fontane.json` (qui) |
| Le forme e l'acqua | `Tools/modelli/fontane.py`, statue in `Tools/modelli/statue_fontana.py`, disegni in `Tools/genera_texture_fontane.py` |
| Metterle nei paesi | `python3 Tools/fontane.py` (`--controlla` dice soltanto che cosa c'è attorno) |
| Nel gioco | `Scripts/World/Fontana.Paesi.cs`, dai pezzi `Props/fontana_*.json` e da `fontane.json` |

Dopo una modifica: `fontane.py` di `modelli/`, poi `Tools/fontane.py`, poi il validatore. `--vista <file.png> 7,268,2,-2,20,900,1200` disegna una fontana dal punto di
una foto (distanza dal centro, da che parte in gradi da est, altezza degli occhi, quota guardata, lente, pixel).

## Da dove vengono le misure

Posizioni e contorni: OpenStreetMap (ODbL), corretti sulle foto aeree della Regione Puglia (SIT Puglia) del 2023, 2019 e 2016. Le foto non sono nel progetto: sono di altri, coi diritti
riservati, e si sono solo guardate.

**Viste in foto da terra** (la forma è quella vera; le altezze hanno un margine di 10-20 cm):

| Fontana | Che cosa si vede | Che cosa resta stimato |
|---|---|---|
| `fontana_nardo_diaz` | guscio di cemento a stella col mosaico, sei zampe, vaschette ai piedi, vasca, un getto per spicchio; i faretti a led col vetro violetto, puntati sulla fontana: ai piedi delle zampe, sul bordo interno, sugli ugelli | il catino in cima (si vede solo dall'alto); quanto è forte la luce di notte (nessuna foto notturna); misure da una foto risolta con la fotocamera, più l'aerea |
| `fontana_nardo_settembre` | la capasa sul dado di pietra, vasca, aiuola, ringhiera | le piante |
| `fontana_galatone_itria` | vasca bianca, tronco di piramide coi leoni, coppa, getti | altezza dei gradoni |
| `fontana_corigliano_sannicola` | vasca, piedistallo col mascherone, coppa, statua (foto piccola) | la figura: si legge la posa, non il viso né che cosa tiene; i getti dai mascheroni |
| `fontana_frigole_settembre` | vasca a ciambella, pilastrino | il getto |
| `fontana_lecce_armonia` | tutto | la coppia di bronzo nel vero è nuda: nel gioco ha una veste |
| `fontana_lecce_villa`, `_getti` | vasche, ringhiera, anello di getti | l'altezza del getto alto |
| `fontana_ugento_colonna` | vasca alta col labbro che sporge (foto piccola e lontana) | la coppa in mezzo e i colori |
| `fontana_casarano_sandomenico` | la vasca mistilinea, dai disegni del progetto della piazza | le altezze |
| `fontanina` | la fontanina dell'Acquedotto, da foto e materiali AQP | |

**Viste solo dall'alto**: tutte le altre. Pianta e colori sono quelli veri, le altezze vengono dalle ombre e il disegno di muri, coppe e getti è stimato: Noha, Soleto, Sogliano, Cutrofiano (due), Corigliano piazza
Vittoria, Maglie (sei), Lecce viale Calasso e via Realino, Copertino, Nardò laghetto della villa, Gallipoli (quattro), Casarano via Friuli, Corsano (due), Tricase, Leuca (due), San Cataldo, Aradeo
(tre), Frigole via dei Rododendri. **Servono foto dal basso**: a Nardò la fontana di piazza Diaz fatta solo dall'aerea era venuta tutta diversa.

Da ricontrollare:
- Tricase, piazza Cappuccini: un progetto del 1999 parla di una fioriera e di un obelisco di ferro che fa da meridiana, ma nelle aeree del 2016-2023 l'ombra è di un blocco largo e basso: è rimasto quello.
- Maglie, villa comunale: la "Fontana dei pesci" coi bronzi citata dai giornali potrebbe non essere `fontana_maglie_villa`.
- Nardò, via Aldo Moro: un articolo cita un'altra fontana in una rotatoria. Non c'è in OpenStreetMap e non c'è nel gioco.
- Lecce: due fontane in cortili chiusi restano fuori, perché nel gioco lì c'è l'isolato pieno.

## Fonti guardate

- Nardò, piazza Diaz: [LeccePrima](https://www.lecceprima.it/zone/nardo/la-fontana-di-piazza-diaz-in-completo-abbandono-13193955.html), [L'Ora del Salento](https://www.lorasalento.it/2014/05/15/loradinardosalentoloraweb-482/), [Leccecronaca](https://www.leccecronaca.it/index.php/2015/03/24/nardo-la-fontana-di-piazza-diaz-e-tornata-a-zampillare-siamo-felici/), [Carriero Architetti](http://www.carrieroarchitetti.it/concorso-nard)
- Nardò, la capasa: [LeccePrima](https://www.lecceprima.it/zone/nardo/arredo-urbano-sulla-fontana-della-villa-di-nardo-torna-la-storica-capasa.html), [Corriere Salentino](https://www.corrieresalentino.it/2022/04/sulla-villa-di-nardo-e-tornata-la-storica-capasa/)
- Galatone: [Giardini della Puglia](https://www.giardinidellapuglia.it/i-giardini/lecce-1/galatone/)
- Corigliano: [Melting Sisters](https://meltingsisters.com/corigliano-dotranto-tale-of-a-beautiful-dormant-village-in-apulia/)
- Frigole: [Corriere Salentino](https://www.corrieresalentino.it/2020/07/frigole-stasera-la-riattivazione-della-fontana/)
- Lecce, Armonia: [Visit Lecce](https://visitlecce.eu/it/luogo/fontana-dellarmonia), [Leccenews24](https://www.leccenews24.it/turismo/viaggi-itinerari/fontana-armonia-lecce.htm); villa comunale: [LeccePrima](https://www.lecceprima.it/cronaca/villa-bomboniera-ma-la-fontana-fa-acqua-stagnante.html)
- Ugento: [Loquis](https://www.loquis.com/it/loquis/234868/Piazza+Pompeo+Colonna)
- Casarano: [Il Gallo](https://www.ilgallo.it/dai-comuni/casarano/casarano-si-fa-bella-ecco-come-sara-piazza-san-domenico/), [LeccePrima](https://www.lecceprima.it/zone/casarano/piazza-san-domenico-casarano-riqualificazione-pieno-regime-lavori-nuovo-basolato.html)
- Tricase: [progetto di piazza Cappuccini](http://web.tiscali.it/tricase/news/cappuccini.htm); Maglie: [il Giornale](https://www.ilgiornale.it/news/cronache/maglie-danneggiata-fontana-dai-lavori-pulitura-1651841.html); Gallipoli, rotatoria: [Spazio Aperto Salento](https://www.spazioapertosalento.it/news/ripristinate-le-luci-del-sottopassaggio-delle-fontanelle-della-fontana-antica-e-della-fontana-della-rotatoria/)
- Fontanina: [Acquedotto Pugliese, cartella stampa](https://www.aqp.it/sites/default/files/2023-04/cartella_stampa_cape_firr-centenario2015.pdf)
