# Short serie "Quanto valgono oggi X lire?" (foglio Idee, In corso), a tema Natale (uscita 22/12).
# Fonte: Istat, coefficienti annuali 1861-2025 (FOI, valori del 2025): 1975 = 12,456; 1985 = 3,011; 1995 = 1,785; 2001 = 1,551.
# Esempio calcolato: 50.000 lire x coefficiente / 1.936,27.
CAMBIO = 1936.27
C = {1975: 12.456, 1985: 3.011, 1995: 1.785, 2001: 1.551}
V = {y: round(50_000 * c / CAMBIO, 2) for y, c in C.items()}
assert V == {1975: 321.65, 1985: 77.75, 1995: 46.09, 2001: 40.05}, V
assert round(50_000 / CAMBIO, 2) == 25.82
assert round(V[1975] / V[2001], 1) == 8.0
TITLE = "La busta di Natale in lire"
UNDER = "Natale"
YEAR = 1975
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="envelope", big="321 euro", sub1="50.000 lire del 1975, a prezzi di oggi",
         sub2="Al cambio dell'euro: solo 25,82 €", src="Fonte: Istat, coefficienti di rivalutazione · Esempio calcolato", year=1975,
         text="321 euro. Tanto valgono oggi 50.000 lire del 1975. Pensa a una busta di Natale con quella cifra: "
              "al cambio dell'euro sembrerebbero solo 25 euro e 82."),
    dict(kind="list", heading="La stessa busta, anno per anno", year=2001,
         items=[("1975: 321,65 €", "1975"), ("1985: 77,75 €", "1985"), ("1995: 46,09 €", "1995"), ("2001: 40,05 €", "2001")],
         src="Esempio calcolato con i coefficienti Istat",
         text="Ma le stesse 50.000 lire valevano sempre meno. Nel 1985, 77 euro di oggi. Nel 1995, 46. "
              "E nel 2001, l'ultimo Natale in lire, 40 euro: otto volte meno del 1975."),
    dict(kind="end", big="La tua busta?", sub1="Quante lire ti davano a Natale, e in che anno?", sub2="Scrivilo nei commenti · iscriviti",
         text="E a te, a Natale, quante lire mettevano nella busta? E in che anno? Scrivilo nei commenti, e iscriviti: ogni settimana un anno nuovo."),
]
PUBLISH = dict(
    title="La busta di Natale: 50.000 lire del 1975 oggi valgono 321 euro (non 25,82)",
    paragraphs=[
        "50.000 lire del 1975 valgono oggi circa 321,65 euro, secondo i coefficienti di rivalutazione Istat. Al cambio fisso dell'euro (1.936,27 lire) sembrerebbero solo 25,82 euro (esempio calcolato).",
        "Con l'inflazione la stessa cifra valeva sempre meno: 77,75 euro di oggi nel 1985, 46,09 nel 1995 e 40,05 nel 2001, l'ultimo Natale in lire. Otto volte meno che nel 1975.",
        "A Natale quante lire ti mettevano nella busta, e in che anno? Scrivilo nei commenti.",
        "Fonte: Istat, «Il valore della moneta in Italia dal 1861 al 2025», coefficienti 1975 = 12,456, 1985 = 3,011, 1995 = 1,785, 2001 = 1,551. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#natale #lira #inflazione #storiadeisoldi",
    ],
)
