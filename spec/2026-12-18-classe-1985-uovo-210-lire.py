# Short serie "Sei nato nel 19XX?" (18/12/2026), anno 1985.
# Fonte: Istat, Sommario di statistiche storiche, cap. 21 Prezzi, Tavola 21.3 (prezzi medi al consumo, euro correnti),
#   file istat.it/it/files/2019/03/cap_21.pdf. 1985: uova (pezzo) 0,10846; pane kg 0,83873; latte l 0,52834;
#   zucchero kg 0,66210; burro kg 3,94935; salame kg 8,02316. Lire = euro x 1.936,27.
# Istat, Il valore della moneta 1861-2025 (tavole 30/7/2026): coefficiente 1985 in valori 2025 = 3,0106.
C = 1936.27
K = 3.0106
P = dict(uovo=0.10846, pane=0.83873, latte=0.52834, zucchero=0.66210, burro=3.94935, salame=8.02316)
L = {k: round(v * C) for k, v in P.items()}
assert L == dict(uovo=210, pane=1624, latte=1023, zucchero=1282, burro=7647, salame=15535)
assert round(P["salame"] * K, 2) == 24.15
assert round(P["uovo"] * K, 2) == 0.33
TITLE = "Classe 1985: la spesa in lire"
UNDER = "1985"
YEAR = 1985
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="coin:210", big="210 lire", sub1="Un uovo, nel 1985",
         sub2="Prezzo medio al consumo in Italia", src="Fonte: Istat, prezzi medi al consumo (serie storiche)", year=1985,
         text="210 lire per un uovo. Nel 1985, l'anno in cui sei nato, se sei della classe '85."),
    dict(kind="list", heading="La spesa del 1985", year=1985,
         items=[("Latte, 1 litro: 1.023 lire", "latte"), ("Zucchero, 1 chilo: 1.282 lire", "zucchero"),
                ("Pane, 1 chilo: 1.624 lire", "pane"), ("Burro, 1 chilo: 7.647 lire", "burro")],
         src="Fonte: Istat, Tavola 21.3, prezzi medi al consumo",
         text="Un litro di latte costava 1.023 lire. Un chilo di zucchero, 1.282. Un chilo di pane, 1.624 lire. "
              "E un chilo di burro, 7.647 lire."),
    dict(kind="hero", icon="cart", big="15.535 lire", sub1="Un chilo di salame nel 1985",
         sub2="Con l'inflazione: 24,15 € di oggi", src="Istat · esempio calcolato con i coefficienti di rivalutazione", year=1985,
         text="Il prodotto più caro della lista? Il salame: 15.535 lire al chilo. Con i coefficienti Istat, sono 24 euro e 15 di oggi."),
    dict(kind="end", big="Sei del 1985?", sub1="Iscriviti: ogni settimana un anno nuovo", sub2="Scrivi il tuo anno nei commenti",
         text="Sei del 1985? Iscriviti: ogni settimana un anno nuovo. E scrivi nei commenti il tuo anno di nascita."),
]
PUBLISH = dict(
    title="Classe 1985: un uovo costava 210 lire. Latte, pane, burro e salame in lire ed euro di oggi",
    paragraphs=[
        "Nel 1985 un uovo costava in media 210 lire, un litro di latte 1.023, un chilo di zucchero 1.282, un chilo di pane 1.624, un chilo di burro 7.647 e un chilo di salame 15.535 lire.",
        "Con i coefficienti di rivalutazione Istat, le 15.535 lire del salame valgono circa 24,15 euro di oggi, le 210 lire dell'uovo circa 33 centesimi (esempi calcolati).",
        "Sei del 1985? Scrivi nei commenti il tuo anno di nascita e iscriviti: ogni settimana un anno nuovo.",
        "Fonti: Istat, Sommario di statistiche storiche, cap. 21 Prezzi, Tavola 21.3 (prezzi medi al consumo, convertiti in lire a 1.936,27); Istat, Il valore della moneta in Italia dal 1861 al 2025 (coefficiente 1985: 3,0106). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#1985 #lira #prezzi #storiadeisoldi",
    ],
)
