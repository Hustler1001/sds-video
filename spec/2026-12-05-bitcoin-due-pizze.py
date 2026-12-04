# TREND (4/12/2026): crollo del bitcoin, -10% sotto i 53.000 dollari, minimi da oltre due anni (ANSA 3/12/2026; AGI 4/12/2026),
#   per i timori sulla crittografia dopo l'allarme NSA sul passaggio alla crittografia post-quantistica.
# Record storico: 126.210 dollari il 6 ottobre 2025 (KuCoin News; Bloomberg 5/10/2025 "record"; CoinMarketCap "126K").
# Pizza Day: 22 maggio 2010, 10.000 bitcoin per due pizze grandi, valore di allora circa 41 dollari (Guinness World Records,
#   "First commercial Bitcoin transaction"; CoinDesk "What is Bitcoin Pizza Day").
# Niente consigli di investimento: solo storia e numeri.
BTC, P_OGGI, P_RECORD, VALORE_2010 = 10_000, 53_000, 126_210, 41
assert BTC * P_OGGI == 530_000_000
assert BTC * P_RECORD == 1_262_100_000
assert round(VALORE_2010 / BTC, 4) == 0.0041
assert round((P_RECORD - P_OGGI) / P_RECORD * 100) == 58
TITLE = "Bitcoin e le due pizze"
UNDER = "Bitcoin"
YEAR = 2010
TIMELINE = (1990, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="cart", big="10.000 bitcoin", sub1="Due pizze, 22 maggio 2010",
         sub2="Allora valevano circa 41 dollari", src="Fonte: Guinness World Records · CoinDesk", year=2010,
         text="10.000 bitcoin per due pizze. Era il 22 maggio 2010, il primo acquisto pagato in bitcoin: allora circa 41 dollari."),
    dict(kind="list", heading="Quanto valgono quelle due pizze", year=2026,
         items=[("2010: circa 41 dollari", "41"), ("Ottobre 2025, record: 1,26 miliardi", "record"),
                ("Oggi, dopo il crollo: 530 milioni", "oggi")],
         src="Prezzi: ANSA 3/12/2026 · record 126.210 $ (6/10/2025) · esempio calcolato",
         text="Questa settimana il bitcoin è crollato del 10 per cento, sotto i 53.000 dollari. Facciamo i conti. Nel 2010 le due pizze valevano 41 dollari. Al record di ottobre 2025 sarebbero state 1,26 miliardi. E oggi, dopo il crollo, valgono ancora 530 milioni di dollari."),
    dict(kind="hero", icon="chart", big="-58%", sub1="Dal record di ottobre 2025 a oggi",
         sub2="Da 126.210 a circa 53.000 dollari", src="Esempio calcolato · non è un consiglio di investimento", year=2026,
         text="Dal record il bitcoin ha perso il 58 per cento. Il motivo? La paura che nuovi computer violino la crittografia che lo protegge."),
    dict(kind="end", big="Tu cosa avresti fatto?", sub1="Pizze o bitcoin?", sub2="Scrivi l'anno del tuo primo acquisto online",
         text="E tu, avresti speso 10.000 bitcoin per due pizze? Scrivi l'anno del tuo primo acquisto su internet."),
]
PUBLISH = dict(
    title="Bitcoin crolla a 53.000 dollari: le due pizze da 10.000 bitcoin valgono ancora 530 milioni",
    paragraphs=[
        "Il bitcoin è crollato del 10%, sotto i 53.000 dollari: i minimi da oltre due anni, per i timori sulla sicurezza della crittografia. Ma il 22 maggio 2010 un programmatore pagò 10.000 bitcoin per due pizze, circa 41 dollari di allora.",
        "Esempio calcolato: al record del 6 ottobre 2025 (126.210 dollari a bitcoin) quelle due pizze sarebbero valse 1,26 miliardi di dollari; a 53.000 dollari valgono 530 milioni. Dal record il prezzo è sceso del 58%. Non è un consiglio di investimento: raccontiamo solo la storia e i numeri.",
        "Nel 2010 avresti speso 10.000 bitcoin per due pizze? E in che anno hai fatto il tuo primo acquisto su internet? Scrivilo nei commenti.",
        "Fonti: ANSA, «Tonfo del Bitcoin (-10%) sui timori per la crittografia», 3 dicembre 2026; AGI, 4 dicembre 2026; Guinness World Records, «First commercial Bitcoin transaction»; CoinDesk, «What Is Bitcoin Pizza Day?»; record storico 126.210 dollari del 6 ottobre 2025 (KuCoin News, Bloomberg). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#bitcoin #criptovalute #pizzaday #storiadeisoldi",
    ],
)
