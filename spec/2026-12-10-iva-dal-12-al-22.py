# Short "Iva dal 12% al 22%" (collegato al Doc 03 «Tasse al 72%», ma con fatti diversi dallo short Irpef del 9/12).
# Fonti: Agenzia delle Entrate, circolare 32/E del 5/11/2013: aumento "dal 21 al 22 per cento, a decorrere dal 1° ottobre 2013"
# (DL 76/2013 art. 11 che modifica art. 40 c. 1-ter DL 98/2011) e "precedente aumento ... dal 20 al 21 per cento, intervenuto il 17 settembre 2011"
# (DL 138/2011, L. 148/2011); comunicato AdE 30/9/2013. Agenzia delle Entrate, Ufficio studi 2006 "Come accrescere l'Iva", app. 1:
# "con decorrenza 1 ottobre 1997 - col D.L. n. 328/1997 ... le aliquote (4%, 10% e 20%)". 12% nel 1973 (DPR 633/1972): Doc 03 e stampa
# (Libero 2/6/2013 "Nel 1973 era al 12%"); fonte primaria non letta in questa sessione.
# Esempi calcolati: Iva contenuta in 100 euro di prezzo finale = 100*a/(100+a).
iva = lambda a: round(100 * a / (100 + a), 2)
assert iva(22) == 18.03 and iva(12) == 10.71
TITLE = "Iva: quanta ne paghi su 100 €?"
UNDER = "Iva"
YEAR = 2013
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="receipt", big="18,03 €", sub1="L'Iva dentro 100 € di scontrino",
         sub2="Sui prodotti con l'aliquota al 22%", src="Esempio calcolato · aliquota ordinaria 22%", year=2013,
         text="18 euro e 3 centesimi. Su 100 euro pagati alla cassa per un prodotto con l'Iva al 22 per cento, tanti vanno allo Stato. Nel 1973 erano 10 euro e 71."),
    dict(kind="list", heading="L'aliquota ordinaria, a scatti", year=2013,
         items=[("1973: 12%", "1973"), ("1° ottobre 1997: 20%", "1997"),
                ("17 settembre 2011: 21%", "2011"), ("1° ottobre 2013: 22%", "2013")],
         src="Fonte: Agenzia delle Entrate, circolare 32/E del 2013 e studio del 2006",
         text="L'Iva nasce nel 1973 al 12 per cento. Dal primo ottobre 1997 l'aliquota normale è al 20. Il 17 settembre 2011 sale al 21. E dal primo ottobre 2013 è al 22, dove è ancora oggi."),
    dict(kind="hero", icon="cart", big="4% · 10%", sub1="Le aliquote ridotte",
         sub2="Lo schema 4, 10 e 20 è del 1997; poi il 20 è diventato 22", src="Fonte: Agenzia delle Entrate, studio del 2006", year=1997,
         text="Non tutto paga il 22. Dal 1997 ci sono anche le aliquote ridotte del 4 e del 10 per cento, per molti prodotti di prima necessità."),
    dict(kind="end", big="4, 10 o 22?", sub1="Quanta Iva c'è su un caffè al bar?", sub2="Rispondi nei commenti · la storia delle tasse è sul canale",
         text="Secondo te, su un caffè al bar quanta Iva paghi: il 4, il 10 o il 22 per cento? Rispondi nei commenti. E la storia completa delle tasse è nel documentario sul canale."),
]
PUBLISH = dict(
    title="Iva: su 100 euro di spesa 18,03 vanno allo Stato. Dal 12% del 1973 al 22%",
    paragraphs=[
        "Su 100 euro pagati alla cassa per un prodotto con l'Iva ordinaria al 22%, 18,03 euro sono Iva (esempio calcolato). Nel 1973, con l'aliquota al 12%, erano 10,71 euro.",
        "L'aliquota ordinaria nasce al 12% nel 1973. Dal 1° ottobre 1997 è al 20%, il 17 settembre 2011 sale al 21% e dal 1° ottobre 2013 è al 22%. Dal 1997 esistono anche le aliquote ridotte del 4% e del 10%.",
        "La storia completa, dalla tassa sul macinato all'Irpef, è nel documentario «Tasse al 72%: la storia delle tasse in Italia dal 1864 al 2026», sul canale.",
        "Secondo te, su un caffè al bar quanta Iva paghi: il 4, il 10 o il 22%? Rispondi nei commenti.",
        "Fonti: Agenzia delle Entrate, circolare n. 32/E del 5 novembre 2013 e comunicato stampa del 30 settembre 2013; Agenzia delle Entrate, Ufficio studi, «Come accrescere l'Iva» (2006), appendice 1; DPR 26 ottobre 1972, n. 633. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#iva #tasse #storiadeisoldi",
    ],
)
