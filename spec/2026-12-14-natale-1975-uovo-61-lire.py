# Short di dicembre: la spesa per il Natale del 1975 (idea foglio Idee "Natale 1975", qui in versione short).
# Fonte: Istat, Sommario di statistiche storiche, cap. 21 Prezzi, Tavola 21.3 "Prezzi medi al consumo di alcuni prodotti
#   del comparto alimentare - Anni 1861-2010", euro correnti, anno 1975: uova (pezzo) 0,03150; zucchero kg 0,21485;
#   burro kg 1,36758; salame kg 1,78488; carne bovina kg 2,01728. Conversione in lire a 1.936,27.
# Istat, «Il valore della moneta in Italia dal 1861 al 2025», coefficiente 1975 in valori 2025 = 12,4564.
CAMBIO, c1975 = 1936.27, 12.4564
E = dict(uova=0.03150, zucchero=0.21485, burro=1.36758, salame=1.78488, carne=2.01728)
L = {k: round(v * CAMBIO) for k, v in E.items()}
assert L == dict(uova=61, zucchero=416, burro=2648, salame=3456, carne=3906), L
assert round(E["carne"] * c1975, 2) == 25.13
assert round(E["uova"] * c1975 * 6, 2) == 2.35   # 6 uova del 1975 = 2,35 euro di oggi
TITLE = "Natale 1975: la spesa in lire"
UNDER = "1975"
YEAR = 1975
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="list", heading="Natale 1975, la spesa in lire", year=1975,
         items=[("Un uovo: 61 lire", "uovo"), ("Zucchero, 1 chilo: 416 lire", "zucchero"),
                ("Burro, 1 chilo: 2.648 lire", "burro"), ("Salame, 1 chilo: 3.456 lire", "salame")],
         src="Fonte: Istat, prezzi medi al consumo (serie storiche)",
         text="61 lire. Tanto costava un uovo nel 1975. Per i dolci di Natale, un chilo di zucchero costava 416 lire e un chilo di burro 2.648. Per l'antipasto, un chilo di salame: 3.456 lire."),
    dict(kind="hero", icon="cart", big="3.906 lire", sub1="Un chilo di carne di manzo, 1975",
         sub2="Con l'inflazione: 25,13 € di oggi", src="Istat · Esempio calcolato con i coefficienti di rivalutazione", year=1975,
         text="E l'arrosto? La carne di manzo costava 3.906 lire al chilo. Con l'inflazione, secondo l'Istat, sono 25 euro e 13 di oggi."),
    dict(kind="end", big="Il tuo Natale 1975", sub1="Cosa non mancava mai?", sub2="Scrivi il piatto di casa tua",
         text="E a casa tua, nel Natale del 1975, quale piatto non mancava mai? Scrivilo nei commenti."),
]
PUBLISH = dict(
    title="Natale 1975: un uovo costava 61 lire. La spesa delle feste in lire",
    paragraphs=[
        "Nel 1975 un uovo costava in media 61 lire, un chilo di zucchero 416, un chilo di burro 2.648, un chilo di salame 3.456 e un chilo di carne di manzo 3.906 lire.",
        "Esempio calcolato con i coefficienti di rivalutazione Istat: le 3.906 lire della carne di manzo valgono circa 25,13 euro di oggi.",
        "E a casa tua, nel Natale del 1975, quale piatto non mancava mai? Scrivilo nei commenti.",
        "Fonti: Istat, Sommario di statistiche storiche, cap. 21 Prezzi, Tavola 21.3 (prezzi medi al consumo, convertiti in lire a 1.936,27); Istat, «Il valore della moneta in Italia dal 1861 al 2025», coefficiente 1975 = 12,4564. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#natale #1975 #lira #storiadeisoldi",
    ],
)
