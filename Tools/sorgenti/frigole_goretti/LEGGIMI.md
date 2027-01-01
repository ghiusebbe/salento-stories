# Chiesa di Santa Maria Goretti (Frigole): fonti

Modello tutto di geometria (`Modelli/frigole_goretti.py`), senza foto incollate: circa 18.000 triangoli da vicino, 12.700 da lontano, 264 per le collisioni.

- **Pianta**: ortofoto 2006-2023 della Regione Puglia (SIT Puglia) e OpenStreetMap (© contributori OSM, ODbL).
- **Alzati**, foto usate solo come riferimento, mai come texture né copiate qui (autori e licenze non indicati nelle pagine):
  - `via` (facciata a est): Arcidiocesi di Lecce, https://www.diocesilecce.org/diocesi-di-lecce/vicaria-di-lecce/frigole/
  - `spigolo` e `spigolo2` (fianco a sud e spigolo): Portalecce, https://www.portalecce.it/index.php/comunita-diocesi-di-lecce/lecce-diocesi-di-lecce/17879-frigole-in-festa-per-la-stella-maris-la-sera-della-vigilia-veglia-di-preghiera-in-spiaggia
    e https://www.portalecce.it/index.php/piazza-duomo-diocesi-di-lecce/dagli-uffici-della-curia-diocesi-di-lecce/visita-pastorale/20131-visita-pastorale-a-lecce-frigole-e-borgo-piave-pronti-ad-accogliere-con-gioia-l-arcivescovo
  - `campo` (da lontano, quando era bianca; campanile): Ecomuseo delle Bonifiche di Frigole, https://www.ecomuseofrigole.it/pillole-di-cultura/la-masseria-frigole-era-un-casale-gia-10-secoli-fa-al-tempo-dei-normanni.html
- **Storia**: giornale "Voci da Frigole" (https://www.ecomuseofrigole.it/images/voci-da-frigole.pdf): locali del borgo trasformati in chiesa nel 1954-1955, al tempo dell'Ente Riforma;
  parrocchia dal 7 ottobre 1955, dedicata il 17 maggio 1990 (sito dell'Arcidiocesi).
- **Rilievi e planimetrie**: cercati, non trovati.

## Come sono state prese le misure

Quattro foto risolte insieme con `Tools/fotocamera_foto.py` (`misure.json`): scarto medio 1-2 pixel. La scala viene dalla larghezza della facciata (15,7 m),
presa dall'alto: il tappeto rosso davanti al portale segna la mezzeria. Fra le due facciate ci sono 87 gradi, come in OSM e nelle ortofoto.
Colori di oggi (giallo e arancio); il campanile è rimasto chiaro, come si vede nelle foto recenti e dall'alto.

## Stimati o plausibili

- Fianco a sud oltre i 20 metri dallo spigolo: la finestra a ponente è copiata da quella verso lo spigolo, gli ultimi 4 metri sono un muro liscio.
- Lati nord e ovest, volumetti sul tetto (visti solo dall'alto), lati nord e ovest del campanile uguali agli altri due.
- Il marciapiede sud è largo 1,65 m invece di 2, per non salire sulla via della mappa.
- La masseria accanto resta una casa del gioco: qui c'è solo il tratto di muro dipinto come la chiesa, con la porticina. Dietro quel tratto la casa è rifilata di 80 cm (`stacca_case.py --strisce frigole_goretti`), così porte e balconi generati non lo bucano.
