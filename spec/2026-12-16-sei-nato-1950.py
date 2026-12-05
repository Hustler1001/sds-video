# Short serie "Sei nato nel 19XX?" (1960, 1970, 1980, 1990 già fatti). Anno 1950, prodotti diversi dal 1960 dove possibile.
# Fonte: Istat, Sommario di statistiche storiche, cap. 21 Prezzi, Tavola 21.3 "Prezzi medi al consumo di alcuni prodotti del comparto
#   alimentare - Anni 1861-2010", euro correnti (controllo: 1960 latte 0,04338 e burro 0,61923 -> 84 e 1.199 lire, come lo short del 1960).
# 1950 (euro): pane kg 0,05991; pasta kg 0,09296; uova pezzo 0,01601; olio di oliva litro 0,23395; carne bovina kg 0,44932.
# Istat, «Il valore della moneta in Italia dal 1861 al 2025»: coefficiente 1950 = 44,057 (come lo short del 2/12).
CAMBIO, C1950 = 1936.27, 44.057
E = dict(pane=0.05991, pasta=0.09296, uova=0.01601, olio=0.23395, carne=0.44932)
L = {k: round(v * CAMBIO) for k, v in E.items()}
assert L == dict(pane=116, pasta=180, uova=31, olio=453, carne=870), L
assert round(L["pane"] * C1950 / CAMBIO, 2) == 2.64     # pane 1950 in euro di oggi
assert round(E["pane"] * C1950, 2) == 2.64
TITLE = "Sei nato nel 1950? Ecco i prezzi"
UNDER = "1950?"
YEAR = 1950
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="wheat", big="116 lire", sub1="Un chilo di pane nel 1950",
         sub2="Con l'inflazione: 2,64 € di oggi", src="Istat, prezzi medi · coefficienti di rivalutazione", year=1950,
         text="116 lire per un chilo di pane. Era il 1950. Con l'inflazione, secondo l'Istat, sono 2 euro e 64 di oggi."),
    dict(kind="list", heading="La spesa del 1950, in lire", year=1950,
         items=[("Un uovo: 31 lire", "uovo"), ("Pasta, 1 chilo: 180 lire", "pasta"),
                ("Olio di oliva, 1 litro: 453 lire", "olio"), ("Carne di manzo, 1 chilo: 870 lire", "manzo")],
         src="Fonte: Istat, prezzi medi al consumo (serie storiche)",
         text="E il resto della spesa? Un uovo costava 31 lire. Un chilo di pasta 180 lire. Un litro di olio di oliva 453. E un chilo di carne di manzo 870 lire."),
    dict(kind="end", big="Sei del 1950?", sub1="Cosa costava di più?", sub2="Scrivi il tuo anno: faccio il prossimo",
         text="Sei del 1950? Scrivi nei commenti cosa ricordi dei prezzi di allora. E il tuo anno di nascita: il prossimo video lo faccio su quello."),
]
PUBLISH = dict(
    title="1950: un uovo a 31 lire e il pane a 116. Sei nato quell'anno?",
    paragraphs=[
        "Nel 1950 un chilo di pane costava in media 116 lire, un uovo 31 lire, un chilo di pasta 180, un litro di olio di oliva 453 e un chilo di carne di manzo 870 lire.",
        "Esempio calcolato con i coefficienti di rivalutazione Istat: le 116 lire del pane valgono circa 2,64 euro di oggi.",
        "Sei del 1950? Cosa ricordi dei prezzi di allora? Scrivi nei commenti anche il tuo anno di nascita: il prossimo video lo faccio su quello.",
        "Fonti: Istat, Sommario di statistiche storiche, cap. 21 Prezzi, Tavola 21.3 (prezzi medi al consumo, convertiti in lire a 1.936,27); Istat, «Il valore della moneta in Italia dal 1861 al 2025» (coefficiente 1950: 44,057). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#1950 #lira #prezzi #storiadeisoldi",
    ],
)
