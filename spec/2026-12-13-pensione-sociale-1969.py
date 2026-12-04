# Short serie "Pensioni: allora e oggi" (foglio Idee, priorità 1, Alta).
# Fonti: legge 30 aprile 1969 n. 153, art. 26, testo originario (Normattiva, versione vigente al 1/6/1969):
#   "che abbiano compiuto l'età di 65 anni ... una pensione sociale non riversibile di lire 156.000 annue
#    da ripartire in 13 rate mensili di lire 12.000 ciascuna".
# INPS, scheda Pensione sociale: sostituita dall'Assegno sociale (art. 3 c. 6-7 L. 335/1995), non più erogata dal 1/1/1996.
# INPS, scheda Assegno sociale: "L'importo dell'Assegno per il 2026 è pari a 546,24 euro per 13 mensilità"; requisito 67 anni.
# Istat, «Il valore della moneta in Italia dal 1861 al 2025» (tavole 30/7/2026), coefficiente 1969 in valori 2025 = 22,4227.
CAMBIO, c1969 = 1936.27, 22.4227
assert 12_000 * 13 == 156_000
oggi = 12_000 * c1969 / CAMBIO
assert round(oggi, 2) == 138.96
assert round(546.24 / oggi, 1) == 3.9
assert round(12_000 / CAMBIO, 2) == 6.20
TITLE = "La pensione sociale del 1969"
UNDER = "1969"
YEAR = 1969
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="oldman", big="12.000 lire", sub1="Al mese, la pensione sociale",
         sub2="Per chi aveva 65 anni e nessun reddito · 13 rate", src="Fonte: legge 153/1969, art. 26 (Normattiva)", year=1969,
         text="12.000 lire al mese. Nel 1969 nasce la pensione sociale: per chi aveva compiuto 65 anni ed era senza reddito e senza pensione. 13 rate da 12.000 lire, 156.000 lire l'anno."),
    dict(kind="hero", icon="coin:lire", big="138,96 €", sub1="Quelle 12.000 lire, con l'inflazione",
         sub2="Al cambio dell'euro sarebbero solo 6,20 €", src="Istat, coefficienti di rivalutazione · Esempio calcolato", year=1969,
         text="Quanto valevano davvero? Con i coefficienti dell'Istat, 12.000 lire del 1969 sono circa 138 euro e 96 di oggi."),
    dict(kind="list", heading="Ieri e oggi, al mese", year=2026,
         items=[("1969, pensione sociale: 138,96 € di oggi", "1969"), ("2026, assegno sociale: 546,24 €", "assegno"),
                ("Età: da 65 a 67 anni", "età")],
         src="Fonte: INPS, assegno sociale 2026 · Istat",
         text="Nel 1996 la pensione sociale è stata sostituita dall'assegno sociale. Oggi, nel 2026, l'assegno sociale vale 546 euro e 24 al mese, sempre per 13 mensilità: quasi 4 volte tanto, a prezzi costanti. Ma l'età è salita da 65 a 67 anni."),
    dict(kind="end", big="1969: chi la prendeva?", sub1="Un nonno, una zia?", sub2="Scrivilo nei commenti",
         text="Nella tua famiglia qualcuno prendeva la pensione sociale da 12.000 lire? Scrivilo nei commenti."),
]
PUBLISH = dict(
    title="Pensione sociale del 1969: 12.000 lire al mese. Quanto valgono oggi?",
    paragraphs=[
        "12.000 lire al mese per 13 mensilità: è la pensione sociale introdotta dalla legge 153 del 1969 per chi aveva compiuto 65 anni ed era senza reddito e senza pensione. 156.000 lire l'anno.",
        "Esempio calcolato con i coefficienti Istat di rivalutazione: 12.000 lire del 1969 valgono circa 138,96 euro di oggi (al cambio fisso sarebbero solo 6,20 euro). Dal 1996 la pensione sociale è stata sostituita dall'assegno sociale, che nel 2026 vale 546,24 euro al mese per 13 mensilità: quasi 4 volte tanto a prezzi costanti. Ma l'età richiesta è salita da 65 a 67 anni.",
        "Nella tua famiglia qualcuno prendeva la pensione sociale da 12.000 lire? Di che anno era? Scrivilo nei commenti.",
        "Fonti: legge 30 aprile 1969 n. 153, art. 26, testo originario (Normattiva); INPS, schede «Pensione sociale» e «Assegno sociale» (importo 2026); Istat, «Il valore della moneta in Italia dal 1861 al 2025», coefficiente 1969 = 22,4227; cambio 1 euro = 1.936,27 lire. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#pensioni #assegnosociale #lira #storiadeisoldi",
    ],
)
