# TREND (11/12/2026): "aumenti sigarette 11 dicembre 2026" (Google Trends Italia, 50K+ ricerche in 24 ore).
#   Dall'11/12 aumentano 42 referenze, ma sono sigaretti, sigari e un trinciato: le sigarette in pacchetto restano ferme
#   (FIRSTonline, Leggo, Sky TG24 11/12/2026). Lo diciamo a voce.
#   Scelto al posto di Hapoel Beer Sheva-Juventus (500K+): l'aggancio sarebbero i premi UEFA, già fatti con Napoli-Bruges il 9/12 (niente stampino).
# 1991: Gazzetta Ufficiale 21/10/1991 (decreto del Ministro delle Finanze, tariffa di vendita dei tabacchi lavorati dal 1/10/1991),
#   tabella A, lire al chilo convenzionale: MS (cart.) 110.000; Marlboro (Filter) (cart.) 167.500; Nazionali senza filtro 20.000.
#   Chilo convenzionale = 1.000 sigarette (L. 825/1965, nota C alle tabelle) -> pacchetto da 20 = prezzo/50.
# 2026: listino ADM aggiornato al 6/5/2026 (copia FIRSTonline/fiscoetasse): MS Classic (cartoccio) 290 €/kg = 5,80 €;
#   Marlboro KS (cartoccio) 315 €/kg = 6,30 €. MS 5,80 € anche in newsprima.it (13/3/2026). Aumenti 26/11 e 11/12: non toccano MS e Marlboro.
# Istat, coefficienti annuali 1861-2025: 1991 = 2,147. Esempio calcolato.
CAMBIO = 1936.27
ms91, mb91, naz91 = 110_000 // 50, 167_500 // 50, 20_000 // 50
assert (ms91, mb91, naz91) == (2200, 3350, 400)
assert round(290 / 50, 2) == 5.80 and round(315 / 50, 2) == 6.30
ms91_oggi = round(ms91 * 2.147 / CAMBIO, 2)
assert ms91_oggi == 2.44, ms91_oggi
assert round(mb91 * 2.147 / CAMBIO, 2) == 3.71
assert round(5.80 / ms91_oggi, 1) == 2.4
assert round(5.80 * CAMBIO) == 11230
TITLE = "Sigarette, quanto costavano"
UNDER = "costavano"
YEAR = 1991
TIMELINE = (1960, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="receipt", big="2.200 lire", sub1="Un pacchetto di MS nel 1991",
         sub2="Tariffa di Stato dal 1° ottobre 1991", src="Fonte: Gazzetta Ufficiale del 21/10/1991", year=1991,
         text="2.200 lire. Tanto costava un pacchetto di MS nell'ottobre del 1991. Oggi si parla di nuovi aumenti: "
              "toccano sigari e sigaretti, non le sigarette. Ma quanto sono già salite?"),
    dict(kind="list", heading="Pacchetto da 20: 1991 e 2026", year=2026,
         items=[("MS: 2.200 lire, oggi 5,80 €", "MS"), ("Marlboro: 3.350 lire, oggi 6,30 €", "Marlboro"),
                ("Nazionali senza filtro: 400 lire", "Nazionali")],
         src="Fonti: Gazzetta Ufficiale 1991; listino ADM 2026",
         text="Una MS costava 2.200 lire, oggi 5 euro e 80, cioè 11.230 lire. Una Marlboro 3.350 lire, oggi 6 euro e 30. "
              "E le Nazionali senza filtro? 400 lire al pacchetto."),
    dict(kind="hero", icon="percent", big="2,4 volte", sub1="Più cara anche dopo l'inflazione",
         sub2="2.200 lire del 1991 = 2,44 € di oggi", src="Istat, coefficienti di rivalutazione · Esempio calcolato", year=2026,
         text="E con l'inflazione? Secondo i coefficienti Istat, quelle 2.200 lire valgono oggi 2 euro e 44. "
              "Il pacchetto costa 5 euro e 80: 2,4 volte tanto. Il prezzo è corso molto più dell'inflazione."),
    dict(kind="end", big="Quanto lo pagavi?", sub1="Il tuo primo pacchetto: anno e prezzo", sub2="Scrivilo nei commenti",
         text="E tu, il tuo primo pacchetto, in che anno e a quanto lo pagavi? Scrivilo nei commenti."),
]
PUBLISH = dict(
    title="Aumenti sigarette: nel 1991 un pacchetto di MS costava 2.200 lire, oggi 5,80 euro",
    paragraphs=[
        "Aumenti sigarette dell'11 dicembre: rincarano 42 prodotti, ma sono sigaretti, sigari e un trinciato. Le sigarette in pacchetto restano ferme. Quanto sono già salite? Nell'ottobre 1991 un pacchetto di MS costava 2.200 lire, una Marlboro 3.350 lire, le Nazionali senza filtro 400 lire.",
        "Oggi, nel listino 2026, un pacchetto di MS costa 5,80 euro (11.230 lire) e una Marlboro 6,30 euro. Con i coefficienti Istat le 2.200 lire del 1991 valgono 2,44 euro di oggi: anche al netto dell'inflazione il pacchetto oggi costa circa 2,4 volte tanto (esempio calcolato).",
        "Il tuo primo pacchetto: in che anno e a quanto lo pagavi? Scrivilo nei commenti.",
        "Fonti: Gazzetta Ufficiale del 21/10/1991, tariffa di vendita dei tabacchi lavorati dal 1° ottobre 1991 (prezzi in lire al chilo convenzionale = 1.000 sigarette, legge 825/1965); listino prezzi dei tabacchi dell'Agenzia delle Dogane e dei Monopoli aggiornato al 6/5/2026; Istat, «Il valore della moneta in Italia dal 1861 al 2025» (1991 = 2,147). Video a scopo informativo ed educativo: il fumo nuoce gravemente alla salute.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#aumentisigarette #sigarette #lira #storiadeisoldi",
    ],
)
