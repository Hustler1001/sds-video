# TREND "La famiglia Panini" (serie Rai1/RaiPlay dal 22/11/2026, Avvenire 26/10/2026).
# Fonti: Il Post 21/9/2016 "storia delle figurine": "Il primo album Panini uscì in abbinamento alla stagione calcistica 1961-1962",
#   "C'erano due figurine in ogni bustina e una bustina costava dieci lire", "La prima collezione Calciatori del 1961-62 vendette
#   tre milioni di figurine" ... "che divennero 15 l'anno dopo e 29 quello dopo ancora". Il Foglio 9/11/2025: prima edizione Calciatori 1961.
# Il Sole 24 Ore Radiocor 14/10/2026: ricavi 2025 "2,02 miliardi di euro, dagli 1,6 miliardi", utile netto "+80% a 531 milioni".
# Istat, coefficienti annuali 1861-2025 (FOI): 1961 = 30,338 (indice 1913=1: 306,116; 2025: 9.286,869). Cambio 1.936,27.
c1961 = 30.338
assert abs(9286.869 / 306.116 - c1961) < 0.001
cent = 10 * c1961 / 1936.27 * 100
assert round(cent) == 16          # 10 lire del 1961 = circa 16 centesimi di oggi
assert round((2.02 / 1.6 - 1) * 100) == 26   # ricavi +26% sul 2024 (esempio calcolato)
TITLE = "La famiglia Panini: 10 lire"
UNDER = "Panini"
YEAR = 1961
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="coin:10", big="10 lire", sub1="La prima bustina Panini, 1961",
         sub2="2 figurine dentro · oggi circa 16 centesimi", src="Fonti: Il Post · Istat, coefficienti di rivalutazione", year=1961,
         text="10 lire. Tanto costava una bustina di figurine Panini nel 1961, con dentro 2 figurine. Con l'inflazione Istat, oggi farebbero circa 16 centesimi."),
    dict(kind="list", heading="Figurine vendute, album Calciatori", year=1963,
         items=[("1961-62: 3 milioni", "tre"), ("1962-63: 15 milioni", "15"), ("1963-64: 29 milioni", "29")],
         src="Fonte: Il Post, storia delle figurine",
         text="La famiglia Panini, quella della serie su Rai 1, partì da un'edicola di Modena. Il primo album Calciatori vendette tre milioni di figurine. L'anno dopo 15 milioni. Quello dopo ancora, 29 milioni."),
    dict(kind="hero", icon="chart", big="2,02 miliardi", sub1="I ricavi di Panini nel 2025",
         sub2="Utile netto: 531 milioni di euro (+80%)", src="Fonte: Il Sole 24 Ore, 14 ottobre 2026", year=2025,
         text="E oggi? Nel 2025 il gruppo Panini ha incassato 2,02 miliardi di euro, contro 1,6 dell'anno prima. L'utile netto è salito dell'80 per cento, a 531 milioni."),
    dict(kind="end", big="Il tuo primo album?", sub1="Che anno era?", sub2="Scrivilo nei commenti · e chi non trovavi mai",
         text="E il tuo primo album Panini, di che anno era? Scrivilo nei commenti, insieme alla figurina che non trovavi mai."),
]
PUBLISH = dict(
    title="La famiglia Panini: la prima bustina costava 10 lire, oggi Panini incassa 2 miliardi",
    paragraphs=[
        "Nel 1961, con il primo album Calciatori, una bustina di figurine Panini costava 10 lire e conteneva 2 figurine. Con i coefficienti Istat di rivalutazione, 10 lire del 1961 valgono oggi circa 16 centesimi (esempio calcolato).",
        "Mentre su Rai 1 va in onda la serie «La famiglia Panini», ecco i numeri: la prima collezione vendette 3 milioni di figurine, poi 15 milioni l'anno dopo e 29 milioni quello dopo ancora. Nel 2025 il gruppo Panini ha avuto ricavi per 2,02 miliardi di euro (1,6 miliardi nel 2024) e un utile netto di 531 milioni, +80%.",
        "Il tuo primo album Panini di che anno era? E qual era la figurina che non trovavi mai? Scrivilo nei commenti.",
        "Fonti: Il Post, «Storia delle figurine» (21 settembre 2016); Il Foglio, «Alfabeto figurine Panini» (9 novembre 2025); Il Sole 24 Ore Radiocor, 14 ottobre 2026 (bilancio consolidato 2025); Istat, «Il valore della moneta in Italia dal 1861 al 2025», coefficiente 1961 = 30,338; cambio 1 euro = 1.936,27 lire. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#lafamigliapanini #figurine #panini #storiadeisoldi",
    ],
)
