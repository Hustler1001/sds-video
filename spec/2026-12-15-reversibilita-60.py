# Serie "Pensioni: allora e oggi" (foglio Idee, priorità alta). Pensione ai superstiti (reversibilità).
# Fonte: INPS, scheda «Pensione ai superstiti indiretta e di reversibilità»: coniuge solo 60%, coniuge e un figlio 80%,
#   coniuge e due o più figli 100%; riduzioni per reddito del beneficiario 25%, 40%, 50% (Tabella F, art. 1 comma 41,
#   legge 8 agosto 1995 n. 335, riforma Dini); limite: il taglio non può superare il reddito (Corte cost. 162/2022).
# Soglie 2026 = 3, 4, 5 volte il trattamento minimo annuo: 611,85 € x 13 = 7.954,05 € (INPS circ. 153/2025);
#   23.862,15 / 31.816,20 / 39.770,25 € (LeggiOggi, «Pensione di reversibilità: nuovi limiti e importi per il 2026»).
# Esempio calcolato: pensione del defunto 1.500 € al mese -> 900 € al coniuge; con 30.000 € di reddito -25% -> 675 €.
TM = 611.85 * 13
assert round(TM, 2) == 7954.05
assert [round(TM * k, 2) for k in (3, 4, 5)] == [23862.15, 31816.2, 39770.25]
PENS = 1500
assert PENS * 0.60 == 900 and PENS * 0.60 * 0.75 == 675 and PENS * 0.60 * 0.50 == 450
assert 23862.15 < 30000 <= 31816.20
TITLE = "Reversibilità: quanto spetta"
UNDER = "Reversibilità:"
YEAR = 1995
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="people", big="60%", sub1="Reversibilità al coniuge",
         sub2="Con un figlio 80%, con due o più 100%", src="Fonte: INPS, pensione ai superstiti", year=2026,
         text="60 per cento. È la parte della pensione che va al coniuge quando il pensionato muore. Con un figlio sale all'80 per cento, con due o più al 100."),
    dict(kind="list", heading="Ma c'è un taglio, se hai altri redditi", year=1995,
         items=[("Oltre 23.862 €: meno 25%", "25"), ("Oltre 31.816 €: meno 40%", "40"),
                ("Oltre 39.770 €: meno 50%", "metà")],
         src="Legge 335/1995, Tabella F · soglie 2026: 3, 4, 5 volte il minimo",
         text="Ma dal 1995, con la riforma Dini, c'è un taglio se chi resta ha altri redditi. Oltre 23.862 euro l'anno si perde il 25 per cento. Oltre 31.816 euro il 40. Oltre 39.770 euro si perde la metà."),
    dict(kind="hero", icon="calendar", big="675 euro", sub1="Pensione 1.500 €: al coniuge 900",
         sub2="Con 30.000 € di reddito: meno 25%", src="Esempio calcolato · senza figli minori nel nucleo", year=2026,
         text="Un esempio. Il marito prendeva 1.500 euro al mese: alla moglie ne spettano 900. Ma se lei ha 30.000 euro di reddito, il taglio del 25 per cento la porta a 675 euro."),
    dict(kind="end", big="Lo sapevi?", sub1="Il taglio c'è dal 1995", sub2="Scrivi l'anno in cui sei andato in pensione",
         text="Lo sapevi che il taglio esiste dal 1995? Scrivi nei commenti in che anno sei andato in pensione."),
]
PUBLISH = dict(
    title="Pensione di reversibilità: 60% al coniuge, ma con altri redditi si perde fino alla metà",
    paragraphs=[
        "Quando un pensionato muore, al coniuge va il 60% della sua pensione: l'80% se c'è un figlio, il 100% con due o più figli (INPS).",
        "Dalla riforma Dini (legge 335 del 1995, Tabella F) la reversibilità si taglia se chi la riceve ha altri redditi: meno 25% oltre 3 volte il trattamento minimo, meno 40% oltre 4 volte, meno 50% oltre 5 volte. Nel 2026 le soglie sono 23.862,15, 31.816,20 e 39.770,25 euro l'anno. Il taglio non si applica se nel nucleo ci sono figli minori, studenti o inabili, e non può superare il reddito stesso (Corte costituzionale, sentenza 162/2022).",
        "Esempio calcolato: pensione del defunto 1.500 euro al mese, al coniuge 900 euro; con 30.000 euro di altri redditi il taglio del 25% la porta a 675 euro.",
        "Lo sapevi? Scrivi nei commenti in che anno sei andato in pensione.",
        "Fonti: INPS, «Pensione ai superstiti indiretta e di reversibilità»; legge 8 agosto 1995 n. 335, art. 1 comma 41 e Tabella F; INPS, circolare 153/2025 (trattamento minimo 2026: 611,85 euro). Video a scopo informativo ed educativo: per il tuo caso rivolgiti all'INPS o a un patronato.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#pensioni #reversibilità #inps #storiadeisoldi",
    ],
)
