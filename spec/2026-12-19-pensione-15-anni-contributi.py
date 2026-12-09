# Serie "Pensioni allora e oggi" (short del 19/12/2026).
# Requisito contributivo per la pensione di vecchiaia:
#   - fino al 31/12/1992: 15 anni; dal 1/1/1993 passa a 20 anni (INPS, circolare n. 16 del 1/2/2013).
#   - D.Lgs. 30/12/1992 n. 503, art. 2 c. 1: "almeno venti anni di contribuzione"; Tabella B: 1993-94 16 anni,
#     1995-96 17, 1997-98 18, 1999-2000 19, dal 2001 20 (testo del decreto, presidenza.governo.it).
#   - art. 2 c. 3 lett. a) e c): deroghe per chi aveva i requisiti al 31/12/1992 o poca anzianità (fino ai 15 anni).
#   - Tabella A, età: uomini da 61 anni (1994) a 65 (dal 2000), donne da 56 a 60.
#   - 2026: pensione di vecchiaia a 67 anni con almeno 20 anni di contributi (INPS).
anni = {1993: 16, 1995: 17, 1997: 18, 1999: 19, 2001: 20}
assert anni[2001] - 15 == 5
assert (2001 - 1993) == 8
TITLE = "Pensione: bastavano 15 anni"
UNDER = "15 anni"
YEAR = 1992
TIMELINE = (1950, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="stairs", big="15 anni", sub1="Di contributi per la pensione",
         sub2="Pensione di vecchiaia, fino al 31/12/1992", src="Fonte: INPS, circolare n. 16 del 2013", year=1992,
         text="15 anni di contributi. Fino alla fine del 1992 bastavano questi, per avere la pensione di vecchiaia."),
    dict(kind="list", heading="La scala del decreto 503", year=1997,
         items=[("1993: 16 anni", "1993"), ("1995: 17 anni", "1995"), ("1997: 18 anni", "1997"),
                ("1999: 19 anni", "1999"), ("Dal 2001: 20 anni", "2001")],
         src="Fonte: decreto legislativo 503 del 1992, tabella B",
         text="Poi il decreto 503 del 1992 alza l'asticella di un anno ogni due. Nel 1993 servono 16 anni. "
              "Nel 1995, 17. Nel 1997, 18. Nel 1999, 19. E dal 2001, 20 anni."),
    dict(kind="hero", icon="oldman", big="67 + 20", sub1="Oggi: età + contributi",
         sub2="Nel 1992: 55 anni le donne, 60 gli uomini", src="Fonte: INPS; decreto 503/1992", year=2026,
         text="Oggi, nel 2026, la pensione di vecchiaia arriva a 67 anni, con almeno 20 anni di contributi. "
              "Nel 1992 l'età era 55 anni per le donne e 60 per gli uomini."),
    dict(kind="end", big="Ti bastavano 15?", sub1="Quanti anni di contributi avevi nel 1992?", sub2="Scrivilo nei commenti",
         text="E tu, nel 1992, quanti anni di contributi avevi già? Scrivilo nei commenti."),
]
PUBLISH = dict(
    title="Pensione con 15 anni di contributi: la regola fino al 1992 (oggi ne servono 20 e 67 anni)",
    paragraphs=[
        "Fino al 31 dicembre 1992 per la pensione di vecchiaia bastavano 15 anni di contributi. Dal 1993 il decreto legislativo 503 del 1992 ha alzato il requisito a 20 anni, un anno ogni due: 16 anni nel 1993, 17 nel 1995, 18 nel 1997, 19 nel 1999 e 20 dal 2001.",
        "Lo stesso decreto ha portato l'età da 55 a 60 anni per le donne e da 60 a 65 per gli uomini. Chi aveva già maturato i requisiti entro il 31/12/1992, e alcuni lavoratori con poca anzianità, hanno conservato la vecchia regola dei 15 anni (deroghe dell'art. 2, comma 3). Oggi, nel 2026, la pensione di vecchiaia si ottiene a 67 anni con almeno 20 anni di contributi.",
        "E tu, nel 1992, quanti anni di contributi avevi già? Scrivilo nei commenti.",
        "Fonti: decreto legislativo 30 dicembre 1992, n. 503 (art. 1, art. 2, tabelle A e B); INPS, circolare n. 16 del 1° febbraio 2013; INPS, pensione di vecchiaia. Video a scopo informativo ed educativo, non è una consulenza previdenziale.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#pensioni #contributi #inps #storiadeisoldi",
    ],
)
