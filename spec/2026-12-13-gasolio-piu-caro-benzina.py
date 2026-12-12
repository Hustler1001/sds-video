# TREND (12/12/2026): prezzi di benzina e gasolio in calo col tonfo del petrolio (ANSA 11/12: greggio a 77,20 $ a New York;
#   LaPresse/Agenzia Nova/SoldiOnline 12/12: comunicato MIMIT, allarme Adusbef sui viaggi di Natale). Il fatto che colpisce:
#   il gasolio costa più della benzina.
# Oggi: MIMIT, Osservatorio prezzi carburanti, prezzo medio self 12/12/2026: benzina 1,883 €/l, gasolio 2,158 €/l
#   (LaPresse, Agenzia Nova, La Sicilia, SoldiOnline 12/12/2026).
# 1996: MASE (ex MISE) DGSAIE, prezzi medi mensili dei carburanti, export ufficiale sisen.mase.gov.it:
#   gennaio 1996 benzina 904,18 €/1000 l, gasolio auto 728,52 €/1000 l (valori in lire convertiti al cambio).
#   Da gennaio 2026 accisa uguale per i due: 672,90 €/1000 l (stesso file MASE + Il Post 31/12/2025: allineamento,
#   D.Lgs. 43/2025 e legge di bilancio 2026). Prima del 2026 il gasolio è costato più della benzina solo in pochi mesi (2022).
# Istat, «Il valore della moneta in Italia dal 1861 al 2025», tavola 1996: 2025 = 0,582 -> coefficiente 1/0,582. Esempio calcolato.
CAMBIO = 1936.27
b96, g96 = 904.18 / 1000, 728.52 / 1000
b96_lire, g96_lire = round(b96 * CAMBIO), round(g96 * CAMBIO)
assert (b96_lire, g96_lire) == (1751, 1411), (b96_lire, g96_lire)
assert b96_lire - g96_lire == 340
k = 1 / 0.582
g96_oggi, b96_oggi = round(g96 * k, 2), round(b96 * k, 2)
assert (g96_oggi, b96_oggi) == (1.25, 1.55), (g96_oggi, b96_oggi)
assert round((2.158 / (g96 * k) - 1) * 100) == 72
assert round((1.883 / (b96 * k) - 1) * 100) == 21
assert round(2.158 - 1.883, 3) == 0.275
assert round(50 * 2.158, 2) == 107.90 and round(50 * 1.883, 2) == 94.15 and round(50 * (2.158 - 1.883), 2) == 13.75
assert round(672.90 / 10, 2) == 67.29
TITLE = "Il gasolio costa più della benzina"
UNDER = "gasolio"
YEAR = 2026
TIMELINE = (1990, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+7%"
SCENES = [
    dict(kind="hero", icon="car", big="2,158 €", sub1="Un litro di gasolio, self, oggi",
         sub2="La benzina: 1,883 €", src="Fonte: MIMIT, prezzi medi self del 12/12/2026", year=2026,
         text="2 euro e 158: un litro di gasolio al self, oggi. La benzina? 1 euro e 883. Il diesel costa di più."),
    dict(kind="list", heading="Gennaio 1996, al litro", year=1996,
         items=[("Benzina: 1.751 lire", "Benzina"), ("Gasolio: 1.411 lire", "gasolio"),
                ("Il gasolio costava 340 lire in meno", "340")],
         src="Fonte: Ministero, prezzi medi mensili dei carburanti",
         text="Gennaio 1996. Benzina, 1.751 lire al litro. Gasolio, 1.411 lire: 340 lire in meno. E per quasi trent'anni è rimasto più economico."),
    dict(kind="hero", icon="scale", big="67,29 cent", sub1="Accisa al litro, uguale per tutti e due",
         sub2="Dal 1° gennaio 2026", src="Fonti: Ministero dell'Ambiente; Il Post", year=2026,
         text="Cosa è cambiato? Dal primo gennaio 2026 l'accisa è uguale per tutti e due: 67,29 centesimi al litro."),
    dict(kind="hero", icon="percent", big="+72%", sub1="Il gasolio di oggi contro il 1996",
         sub2="1.411 lire di allora = 1,25 € di oggi", src="Istat, coefficienti di rivalutazione · Esempio calcolato", year=2026,
         text="Con l'inflazione Istat, quelle 1.411 lire valgono 1 euro e 25. Il gasolio di oggi costa il 72 per cento in più. La benzina, solo il 21."),
    dict(kind="end", big="Benzina o diesel?", sub1="La tua auto cosa beve?", sub2="E il pieno nel 1996, quanto?",
         text="La tua auto, benzina o diesel? Scrivi quanto pagavi il pieno nel 1996."),
]
PUBLISH = dict(
    title="Prezzi benzina: il gasolio a 2,158 € costa più della benzina. Nel 1996 costava 340 lire in meno",
    paragraphs=[
        "Prezzi della benzina in calo con il crollo del petrolio, ma c'è un dettaglio: oggi il gasolio costa più della benzina. Prezzo medio self del 12 dicembre 2026: gasolio 2,158 euro al litro, benzina 1,883.",
        "Nel gennaio 1996 la benzina costava 1.751 lire al litro e il gasolio 1.411 lire: 340 lire in meno. Dal 1° gennaio 2026 l'accisa è uguale per tutti e due, 67,29 centesimi al litro. Con i coefficienti Istat le 1.411 lire del 1996 valgono 1,25 euro di oggi: il gasolio oggi costa il 72% in più, la benzina il 21% (esempio calcolato). Un pieno da 50 litri di diesel costa 13,75 euro più della benzina.",
        "La tua auto va a benzina o a diesel? E quanto pagavi un pieno nel 1996? Scrivilo nei commenti.",
        "Fonti: Ministero delle Imprese e del Made in Italy, Osservatorio prezzi carburanti, prezzi medi self del 12/12/2026; Ministero dell'Ambiente e della Sicurezza Energetica (DGSAIE), prezzi medi mensili dei carburanti dal 1996 e accise 2026; Il Post, 31/12/2025, allineamento delle accise; Istat, «Il valore della moneta in Italia dal 1861 al 2025». Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#prezzibenzina #gasolio #carburanti #storiadeisoldi",
    ],
)
