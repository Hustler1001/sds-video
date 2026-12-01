# TREND "pagamento naspi dicembre 2026" (Google Trends Italia, 1/12/2026: la ricerca più in crescita del giorno, 2000+).
# Fonti: Corte costituzionale, sentenza n. 497/1988 (decisa il 21/4/1988, depositata il 27/4/1988): illegittimo l'art. 13
#   del DL 2 marzo 1974 n. 30 (conv. L. 114/1974) "nella parte in cui fissa in lire 800 al giorno l'indennità ordinaria di
#   disoccupazione" ... "per la parte in cui non prevede un meccanismo di adeguamento del valore monetario". La sentenza cita
#   il DL 21/3/1988 n. 86, art. 7: dal 1988 l'importo "è fissato in una misura percentuale della retribuzione".
# INPS, circolare n. 4 del 28/1/2026 (riportata concorde da ANCE Enna, LeggiOggi, Manageritalia): NASpI 2026 = 75% della
#   retribuzione fino a 1.456,72 euro (+25% dell'eccedenza), massimo mensile 1.584,70 euro; riduzione del 3% al mese dal 6° mese
#   (dall'8° per chi ha almeno 55 anni).
# Istat, coefficienti annuali 1861-2025 (FOI, valori del 2025): 1974 = 14,595; 1988 = 2,584. Cambio 1.936,27.
c1974, c1988, CAMBIO = 14.595, 2.584, 1936.27
e1974 = 800 * c1974 / CAMBIO
e1988 = 800 * c1988 / CAMBIO
assert round(e1974, 2) == 6.03
assert round(e1988, 2) == 1.07
assert 1988 - 1974 == 14
TITLE = "Naspi: in lire era 800 al giorno"
UNDER = "800"
YEAR = 1974
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+6%"
SCENES = [
    dict(kind="hero", icon="coin:800", big="800 lire", sub1="Al giorno, di disoccupazione",
         sub2="Fissato nel 1974, fermo per 14 anni", src="Fonte: DL 30/1974 · Corte costituzionale, sentenza 497/1988", year=1974,
         text="800 lire al giorno. Prima della Naspi, era il sussidio di disoccupazione, fissato nel 1974. E fermo per 14 anni."),
    dict(kind="list", heading="800 lire, a prezzi di oggi", year=1988,
         items=[("Nel 1974: circa 6,03 €", "1974"), ("Nel 1988: circa 1,07 €", "1988")],
         src="Esempio calcolato con i coefficienti Istat",
         text="Con l'inflazione Istat, nel 1974 valevano circa 6 euro di oggi. Nel 1988, appena 1 euro e 7 centesimi."),
    dict(kind="hero", icon="scale", big="Aprile 1988", sub1="La Corte costituzionale la boccia",
         sub2="Non era mai adeguata al costo della vita", src="Fonte: Corte costituzionale, sentenza 497/1988", year=1988,
         text="Nell'aprile 1988 la Corte costituzionale la bocciò: non era mai adeguata ai prezzi. Da allora il sussidio è una percentuale dello stipendio."),
    dict(kind="hero", icon="euro", big="1.584,70 €", sub1="Il tetto mensile della Naspi nel 2026",
         sub2="75% dello stipendio fino a 1.456,72 €", src="Fonte: INPS, circolare 4/2026", year=2026,
         text="Oggi la Naspi vale il 75 per cento dello stipendio fino a 1.456,72 euro, con un tetto di 1.584,70 euro al mese."),
    dict(kind="end", big="Te lo ricordi?", sub1="Il sussidio in lire: quanto prendevi?", sub2="Scrivi l'anno nei commenti · iscriviti",
         text="Ti ricordi il sussidio in lire? Scrivi l'anno nei commenti, e iscriviti."),
]
PUBLISH = dict(
    title="Naspi dicembre 2026: in lire il sussidio era 800 lire al giorno (1 euro di oggi)",
    paragraphs=[
        "Mentre tutti cercano la data del pagamento Naspi di dicembre, un numero dal passato: 800 lire al giorno. Era l'indennità ordinaria di disoccupazione fissata dal decreto legge 2 marzo 1974 n. 30, rimasta ferma fino al 1988.",
        "Con i coefficienti Istat, 800 lire valevano circa 6,03 euro di oggi nel 1974, ma solo 1,07 euro nel 1988 (esempio calcolato). Nell'aprile 1988 la Corte costituzionale (sentenza 497/1988) l'ha dichiarata illegittima perché priva di adeguamento al costo della vita; da allora il sussidio è una percentuale della retribuzione. Nel 2026 la Naspi è il 75% della retribuzione fino a 1.456,72 euro e non può superare 1.584,70 euro al mese.",
        "Ti ricordi il sussidio di disoccupazione in lire? Di che anno era e quanto prendevi? Scrivilo nei commenti.",
        "Fonti: Corte costituzionale, sentenza n. 497 del 1988; DL 2 marzo 1974 n. 30 (L. 114/1974), art. 13; INPS, circolare n. 4 del 28 gennaio 2026 (importi massimi 2026); Istat, «Il valore della moneta in Italia dal 1861 al 2025», coefficienti 1974 = 14,595 e 1988 = 2,584; cambio 1 euro = 1.936,27 lire. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#naspi #disoccupazione #lira #storiadeisoldi",
    ],
)
