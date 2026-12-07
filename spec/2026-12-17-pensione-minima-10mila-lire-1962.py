# Serie "Pensioni allora e oggi" (short del 17/12/2026).
# Trattamento minimo di pensione:
#   - L. 4 aprile 1952 n. 218, art. 10 c. 2: importo minimo ANNUO lire 60.000 per vecchiaia con almeno 65 anni e invalidità,
#     42.000 sotto i 65 anni e superstiti (testo della legge, miolegale.it).
#   - L. 9 gennaio 1963 n. 9 (GU 28 del 31/1/1963), art. 1: "a decorrere dal 1 luglio 1962" trattamento minimo elevato
#     "a lire 10.000 mensili" per tutte le categorie (testo su edizionieuropee.it).
#   - 2026: trattamento minimo 611,85 euro al mese (INPS, notizia "Pensioni 2026: i nuovi importi", circ. 153 del 19/12/2025).
# Istat, Il valore della moneta in Italia dal 1861 al 2025 (tavole 30/7/2026), coefficienti in valori 2025:
#   1952 = 38,5211; 1962 = 28,8656. Esempi calcolati.
C = 1936.27
k1952, k1962 = 38.5211, 28.8656
e1962 = 10000 * k1962 / C
e1952 = 60000 * k1952 / C
assert round(e1962, 2) == 149.08
assert round(e1952) == 1194
assert round(611.85 / e1962, 1) == 4.1
TITLE = "La pensione minima nel 1962"
UNDER = "1962"
YEAR = 1962
TIMELINE = (1950, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="oldman", big="10.000 lire", sub1="La pensione minima, al mese",
         sub2="Dal 1° luglio 1962 · legge 9 del 1963", src="Fonte: legge 9 gennaio 1963, n. 9, art. 1", year=1962,
         text="10.000 lire al mese. Dal primo luglio 1962 era questa la pensione minima in Italia, "
              "uguale per tutte le categorie."),
    dict(kind="hero", icon="calendar", big="60.000 lire", sub1="Nel 1952: un minimo all'anno",
         sub2="Per chi aveva almeno 65 anni", src="Fonte: legge 4 aprile 1952, n. 218, art. 10", year=1952,
         text="Dieci anni prima, nel 1952, la legge fissava il minimo all'anno: 60.000 lire per chi aveva almeno 65 anni, "
              "42.000 per i più giovani e per le vedove."),
    dict(kind="list", heading="Con l'inflazione, in euro di oggi", year=2026,
         items=[("1962: 10.000 lire = 149,08 €", "1962"), ("2026: pensione minima 611,85 €", "2026"),
                ("Oggi vale 4,1 volte di più", "volte")],
         src="Istat, coefficienti di rivalutazione · INPS 2026 · esempio calcolato",
         text="Con i coefficienti Istat, quelle 10.000 lire del 1962 valgono 149 euro e 8 centesimi di oggi. "
              "Nel 2026 la pensione minima è 611,85 euro al mese: 4,1 volte di più, a parità di prezzi."),
    dict(kind="end", big="Ti ricordi?", sub1="La prima pensione in casa tua", sub2="Scrivi l'anno e quante lire erano",
         text="Ti ricordi la prima pensione arrivata in casa tua? Scrivi nei commenti l'anno e quante lire erano."),
]
PUBLISH = dict(
    title="Pensione minima nel 1962: 10.000 lire al mese. Quanto vale oggi contro i 611,85 euro del 2026",
    paragraphs=[
        "10.000 lire al mese: dal 1° luglio 1962 era questo il trattamento minimo di pensione in Italia, per tutte le categorie (legge 9 gennaio 1963, n. 9). Nel 1952 la legge 218 lo fissava invece all'anno: 60.000 lire per chi aveva almeno 65 anni, 42.000 per i più giovani e per i superstiti.",
        "Con i coefficienti di rivalutazione Istat, le 10.000 lire del 1962 valgono circa 149,08 euro di oggi; le 60.000 lire annue del 1952 circa 1.194 euro l'anno (esempi calcolati). Nel 2026 il trattamento minimo INPS è di 611,85 euro al mese: circa 4,1 volte quello del 1962 a parità di prezzi.",
        "Ti ricordi la prima pensione arrivata in casa tua? Scrivi nei commenti l'anno e quante lire erano.",
        "Fonti: legge 4 aprile 1952, n. 218, art. 10; legge 9 gennaio 1963, n. 9, art. 1; INPS, Pensioni 2026: i nuovi importi (circolare n. 153 del 19/12/2025); Istat, Il valore della moneta in Italia dal 1861 al 2025 (coefficienti 1952: 38,5211; 1962: 28,8656). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#pensioni #pensioneminima #lira #storiadeisoldi",
    ],
)
