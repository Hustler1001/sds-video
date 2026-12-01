# Short serie "Pensioni: allora e oggi" (foglio Idee, priorità 1).
# Fonti: art. 38 legge 28 dicembre 2001 n. 448, come descritto nel ddl Senato n. 1921 (XIV legislatura, 15/1/2003):
#   "a decorrere dal 1º gennaio 2002 è incrementata", "soggetti di età pari o superiore a settanta anni",
#   "fino a garantire un reddito proprio pari a 516,46 euro al mese per tredici mensilità"; PensioniOggi, «incremento al milione».
# INPS, notizia dicembre 2025 e circolare n. 153 del 19/12/2025: trattamento minimo 2026 = 611,85 euro al mese
#   (7.954,05 l'anno), rivalutazione provvisoria +1,4%.
# Istat, coefficienti annuali 1861-2025 (FOI, valori del 2025): 2002 = 1,514.
CAMBIO, c2002 = 1936.27, 1.514
assert round(1_000_000 / CAMBIO, 2) == 516.46
oggi = 516.46 * c2002
assert round(oggi, 2) == 781.92
assert round(611.85 * 13, 2) == 7954.05
assert round(oggi - 611.85) == 170
TITLE = "Il milione al mese del 2002"
UNDER = "2002"
YEAR = 2002
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="oldman", big="516,46 €", sub1="Un milione di lire al mese, dal 2002",
         sub2="Per i pensionati con almeno 70 anni e redditi bassi", src="Fonte: legge 448/2001, art. 38", year=2002,
         text="516 euro e 46 centesimi. Cioè un milione di lire. Dal primo gennaio 2002 una legge portò a questa cifra, per 13 mensilità, il reddito dei pensionati con almeno 70 anni e redditi bassi."),
    dict(kind="list", heading="Quel milione, oggi", year=2026,
         items=[("Con l'inflazione Istat: 781,92 €", "inflazione"), ("Trattamento minimo INPS 2026: 611,85 €", "minimo"),
                ("Differenza: circa 170 € al mese", "differenza")],
         src="Fonti: Istat, coefficienti · INPS, circolare 153/2025 · Esempio calcolato",
         text="Con l'inflazione Istat, quei 516 euro del 2002 oggi sarebbero 781 euro e 92. Il trattamento minimo INPS del 2026, invece, è di 611 euro e 85. La differenza è di circa 170 euro al mese."),
    dict(kind="end", big="Quanto prendeva?", sub1="La prima pensione dei tuoi nonni", sub2="Scrivi anno e cifra in lire · iscriviti",
         text="E la prima pensione dei tuoi nonni, quanto era in lire? Scrivi l'anno e la cifra nei commenti. E iscriviti: ogni settimana una pensione di ieri contro una di oggi."),
]
PUBLISH = dict(
    title="Il milione al mese del 2002: 516,46 euro, oggi con l'inflazione sarebbero 781 euro",
    paragraphs=[
        "516,46 euro, cioè un milione di lire: dal 1° gennaio 2002 l'articolo 38 della legge 448/2001 ha portato a questa cifra, per 13 mensilità, il reddito dei pensionati con almeno 70 anni e redditi bassi (il cosiddetto incremento al milione).",
        "Con i coefficienti Istat di rivalutazione, 516,46 euro del 2002 valgono oggi circa 781,92 euro (esempio calcolato). Il trattamento minimo INPS del 2026 è di 611,85 euro al mese, dopo la rivalutazione provvisoria dell'1,4%: circa 170 euro in meno.",
        "Quanto era la prima pensione dei tuoi nonni, in lire? Scrivi l'anno e la cifra nei commenti.",
        "Fonti: legge 28 dicembre 2001 n. 448, art. 38 (descritto nel disegno di legge Senato n. 1921, XIV legislatura); INPS, circolare n. 153 del 19 dicembre 2025 (importi 2026); Istat, «Il valore della moneta in Italia dal 1861 al 2025», coefficiente 2002 = 1,514; cambio 1 euro = 1.936,27 lire. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#pensioni #pensioneminima #lira #storiadeisoldi",
    ],
)
