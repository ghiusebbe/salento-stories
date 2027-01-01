"""Misure dell'autopompa dei Vigili del Fuoco (ricetta: autopompa.py), in metri: muso verso -Y, sinistra = +X, terra a z = 0, ruote a
y = -2,10 e +2,10. Lette su quattro foto dello stesso modello raddrizzate con Tools/foto_simmetria.py (autopompa_foto.json: errore medio
1,0-1,7 pixel; due foto danno lo stesso punto entro 1-3 cm). Il mezzo delle foto sta un filo piu' alto dietro: qui e' in piano (`in_piano`).
Solo numeri, niente Blender: li usano la ricetta e il foglio di controllo sopra le foto."""

PASSO, R = 4.20, 0.505
Y_ANT, Y_POST = -PASSO / 2, PASSO / 2


def in_piano(y, z):
    """Dalla quota letta sulle foto a quella del modello; `sulla_foto` e' il contrario."""
    return z + sbanda(y)


def sulla_foto(y, z):
    return z - sbanda(y)


def sbanda(y):
    return -0.0064 * y - (0.0066 * (y + 1.7) if y < -0.15 else 0.0038 * (y - 2.0))


# ---- cabina doppia: fianco (y, z) -------------------------------------------------------------------------------------------------
CAB_Z = (0.73, 1.067, 1.836, 2.71, 2.80)                       # sotto le porte dietro, sotto il cofano, cima del cofano, gronda, colmo
PORTA_AV = [(-3.262, 1.075), (-3.262, 1.50), (-3.250, 1.855), (-3.128, 2.27), (-3.028, 2.698), (-2.60, 2.698), (-2.108, 2.698), (-2.110, 2.20), (-2.114, 1.70), (-2.118, 1.290)]
PORTA_DI = [(-1.328, 0.735), (-1.332, 1.20), (-1.336, 1.70), (-1.344, 2.698), (-0.90, 2.698), (-0.448, 2.698), (-0.442, 2.0), (-0.436, 1.30), (-0.432, 0.735)]
QUARTINO = [(-3.165, 1.53), (-3.155, 1.83), (-3.010, 2.590), (-2.985, 2.622), (-2.838, 2.622), (-2.855, 1.83), (-2.868, 1.53)]
VETRO_AV = [(-2.830, 1.860), (-2.190, 2.022), (-2.185, 2.590), (-2.215, 2.622), (-2.815, 2.622)]
VETRO_2 = (-2.028, 1.885, -1.440, 2.622)                        # riquadri: y0, z0, y1, z1
VETRO_3 = (-1.278, 1.880, -0.542, 2.622)
PIEGHE = [[(-2.86, 1.530), (-2.118, 1.552), (-1.336, 1.556), (-0.235, 1.558)], [(-1.555, 1.100), (-1.330, 1.100), (-0.220, 1.100)]]
FASCIA_CAB = (-3.262, -0.215, 1.292, 1.348)                     # riga gialla
MANIGLIE = ((-2.345, -2.155, 1.360, 1.490), (-0.665, -0.475, 1.360, 1.490))
# parafango bianco: attacco alla cabina e labbro sulla ruota, da davanti a dietro
ATTACCO = [(-2.90, 0.49), (-2.83, 0.62), (-2.775, 0.90), (-2.70, 1.03), (-2.60, 1.145), (-2.45, 1.235), (-2.30, 1.278), (-2.10, 1.286), (-1.95, 1.284), (-1.895, 1.275),
           (-1.75, 1.185), (-1.60, 1.065), (-1.50, 0.955), (-1.42, 0.825), (-1.375, 0.72), (-1.385, 0.60), (-1.39, 0.445)]
LABBRO = [(-2.80, 0.485), (-2.72, 0.645), (-2.643, 0.860), (-2.564, 0.970), (-2.465, 1.060), (-2.366, 1.110), (-2.169, 1.138), (-1.942, 1.145), (-1.853, 1.105),
          (-1.724, 0.990), (-1.635, 0.860), (-1.586, 0.730), (-1.561, 0.555), (-1.547, 0.445)]
GIUNTA = [(-1.900, 1.275), (-1.945, 1.145)]                     # dove il parafango si divide in due

# ---- cabina: fronte (x, z) --------------------------------------------------------------------------------------------------------
COFANO = [(0, 1.836), (0.970, 1.836), (0.970, 1.705), (1.000, 1.690), (1.000, 1.110), (0.985, 1.090), (0.975, 1.067)]
COFANO_PIEGA, RIENTRO = 1.694, 0.014                            # sotto il labbro il pannello con le feritoie rientra
PARABREZZA = [(0, 1.852), (1.060, 1.852), (1.084, 1.880), (1.074, 2.10), (1.060, 2.35), (1.038, 2.54), (0.998, 2.625), (0.940, 2.662), (0.860, 2.678), (0.50, 2.688), (0, 2.692)]
FERITOIE = ((0.826, 1.315, 1.362), (0.633, 1.205, 1.284), (0.826, 1.114, 1.163))        # mezza larghezza, z sotto, z sopra
MANIGLIE_COFANO = (0.26, 0.53, 1.736, 1.810)
BLU_GRIGLIA = (0.721, 1.242, 0.160, 0.095)
SCRITTA_MUSO = (1.60, 1.485, 1.650)                             # larga, z sotto, z sopra
# paraurti di lamiera: pianta (x, y) da mezzeria a fianco, quote
PARAURTI = [(0, -3.545), (0.30, -3.538), (0.568, -3.520), (0.842, -3.500), (1.018, -3.480), (1.090, -3.455), (1.140, -3.405), (1.158, -3.340), (1.160, -3.270)]
PARA_Z = (0.622, 1.000)
FARO_BUCA = (0.568, 0.680, 1.018, 0.898)
FARO_VETRO = (0.700, 0.706, 0.952, 0.866)
FRECCIA = (0.842, 0.908, 0.987, 0.970)
FENDINEBBIA = (0.700, 0.466, 0.902, 0.569)
BUCA_SX, BUCA_TROMBE, TARGA_ANT = (-0.413, 0.764, -0.105, 0.868), (-0.095, 0.800, 0.258, 0.938), (-0.080, 0.655, 0.247, 0.785)
LAMPEGGIANTE = (0.835, -2.905, 2.80, 3.085, 0.100)

# ---- furgonatura: fianco (y, z) ---------------------------------------------------------------------------------------------------
CASSA_Y, CASSA_X, CASSA_Z = (-0.075, 4.075), 1.225, (0.465, 2.605, 2.850)               # fondo, piano del tetto, cima delle sponde
FASCIA_ALTA = 2.468                                             # dove cominciano le serrande
SERRANDE = [(-0.035, 0.530, 1.355), (1.414, 1.262, 2.733), (2.795, 0.838, 4.015)]       # cornice: y0, z sotto, y1
GIALLE = [(-0.075, 0.465, 1.430, 0.530), (1.376, 1.203, 2.795, 1.262), (2.755, 0.783, 4.090, 0.838)]
MANIGLIE_SERR = [(0.507, 0.860, 0.553, 0.588), (1.910, 2.260, 1.300, 1.334), (3.240, 3.600, 0.858, 0.895)]
# la serranda che si apre, dietro a sinistra: cornice (y0, y1) e fondo del vano (x); rullo: asse (x, z), flange (y), raggio, raggio a cui sta il tubo
# avvolto (Core/Tubo.cs); lancia nella forcella: origine e verso della punta (Core/PrendeLancia.cs). Nel gioco x e' -x e z e' 0,35 - y
NASPO_VANO = (2.795, 4.015, 0.665)
NASPO, NASPO_AVVOLTO = (0.900, 1.095, 2.870, 3.335, 0.215), 0.175
NASPO_LANCIA = ((1.080, 3.460, 1.360), (-0.513, -0.321, 0.796))
RULLINO = (1.158, 0.872, 0.014)                                  # sulla soglia: x, z, raggio
CORNICE = [(1.425, 0.485), (1.425, 1.198), (2.752, 1.198), (2.752, 0.485)]
ARCO_POST = [(1.526, 0.483), (1.550, 0.645), (1.598, 0.848), (1.669, 0.975), (1.776, 1.050), (1.895, 1.076), (2.324, 1.078), (2.419, 1.047), (2.514, 0.960), (2.586, 0.842), (2.645, 0.665), (2.686, 0.483)]
CASSETTO = [(2.755, 0.783), (4.090, 0.783), (4.090, 0.690), (3.835, 0.465), (2.755, 0.465)]
SCRITTE = {"VIGILI": (0.484, 1.244), "DEL": (1.390, 1.851), "FUOCO": (1.989, 2.848), "115": (3.152, 3.535)}     # inizio e fine, fianco sinistro
DISCO, SCRITTE_Z = (3.050, 0.084), (2.561, 2.721)
SCRITTE_DX, DISCO_DX = {"115": (3.361, 2.981), "VIGILI": (2.850, 2.090), "DEL": (1.935, 1.459), "FUOCO": (1.333, 0.466)}, 3.466   # destra: dalla coda al muso
CAB_115 = ((-1.972, 1.670, 0.082), (-1.860, -1.456, 1.590, 1.766))   # sulla cabina: disco (y, z, raggio) e numero

# ---- furgonatura: dietro (x, z) ---------------------------------------------------------------------------------------------------
SERRANDA_DI = (0.507, 1.005, 2.478)
GIALLO_DI = [(1.200, 1.227), (0.585, 1.227), (0.585, 0.951), (-0.585, 0.951), (-0.585, 1.227), (-1.200, 1.227)]
VANO_DI = (-0.640, 0.643, 0.766, 0.945)                         # apertura scura coi bocchettoni: x0, x1, z sotto dei fianchi, z sopra
MANDORLATO = (0.690, 0.766, 1.060, 2.336)
FANALE_DI = (0.862, 0.620, 1.180, 0.744)
PIASTRE = (0.493, 0.450, 1.078, 0.597, 3.940)
TARGA_POST = (-0.165, 0.472, 0.172, 0.591)
BLU_DI = (1.110, 2.314, 0.160, 0.095)
SCALA = ((0.715, 1.005), 4.180, 0.862, 2.800)                    # mezzeria dei montanti, distanza, piede, cima
PIOLI = (0.881, 1.203, 1.519, 1.834, 2.153, 2.473, 2.786)
LAMPEGGIANTE_DI = (0.010, 4.150, 2.600, 2.812, 0.076)           # il terzo, su una mensola dietro
RULLO = (-0.542, -1.161, 4.115, 2.622, 0.028)
