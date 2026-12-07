# TREND (7/12/2026): Prima della Scala, Otello di Verdi (dir. Myung-whun Chung), lunedì 7/12/2026 ore 18, tutto esaurito
#   (Il Giorno; scheda ufficiale teatroallascala.org: "Sold out", inizio 18:00).
# Prezzi Prima 2026 (listino 2026/27 riportato da L'Opera per Tutti 10/6/2026, Il Giorno, Fanpage; il sito ufficiale a
#   biglietti esauriti non mostra più il listino): platea e palchi 3.500 / 2.500 / 2.000; gallerie 400 / 250 / 150;
#   ingressi senza visibilità 50. Nel 2025 il massimo era 3.200 (Il Giorno: "circa +10%").
# Incasso della Prima (ANSA 7/12/2025): 2025 Lady Macbeth 2.679.482 euro (record); 2024 Forza del destino 2.560.000;
#   2023 Don Carlo 2.582.000.
# Lire al cambio fisso 1.936,27 (esempio calcolato).
CAMBIO = 1936.27
assert round(3500 * CAMBIO) == 6776945
assert 3500 / 50 == 70
assert round((3500 / 3200 - 1) * 100, 1) == 9.4
TITLE = "Prima della Scala: quanto costa"
UNDER = "Scala"
YEAR = 2026
TIMELINE = (1990, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="receipt", big="3.500 €", sub1="Una poltrona alla Prima della Scala",
         sub2="Otello, 7 dicembre 2026 · tutto esaurito", src="Listino 2026/27 riportato dalla stampa", year=2026,
         text="3.500 euro. Tanto costava una poltrona in platea alla Prima della Scala di ieri sera, l'Otello di Verdi. "
              "Ed era tutto esaurito."),
    dict(kind="list", heading="I prezzi della Prima 2026", year=2026,
         items=[("Platea e palchi: fino a 3.500 €", "platea"), ("Gallerie: da 150 a 400 €", "gallerie"),
                ("Senza vedere il palco: 50 €", "vedere"), ("Nel 2025 il massimo era 3.200 €", "2025")],
         src="Listino 2026/27 riportato dalla stampa",
         text="In platea e nei palchi si andava da 2.000 a 3.500 euro. In galleria da 150 a 400. "
              "E per 50 euro un posto da cui il palco non si vede: si ascolta e basta. "
              "Nel 2025 il biglietto più caro costava 3.200 euro: 300 euro in più in un anno."),
    dict(kind="hero", icon="coin:L.", big="6.776.945 lire", sub1="La poltrona più cara, in lire",
         sub2="Incasso della Prima 2025: 2.679.482 €", src="Cambio 1.936,27 · Incasso: ANSA, 7/12/2025", year=2026,
         text="In lire, quella poltrona fa 6.776.945 lire. E l'anno scorso la sola serata della Prima "
              "ha incassato 2.679.482 euro, il record di sempre."),
    dict(kind="end", big="Ci sei mai stato?", sub1="Alla Scala, anche in galleria", sub2="Scrivi l'anno e quanto hai pagato",
         text="E tu sei mai stato alla Scala, anche in galleria? Scrivi nei commenti l'anno e quanto hai pagato il biglietto."),
]
PUBLISH = dict(
    title="Prima della Scala 2026: 3.500 euro a poltrona per l'Otello, cioè 6,8 milioni di lire",
    paragraphs=[
        "Prima della Scala 2026: per l'Otello di Verdi del 7 dicembre una poltrona in platea costava fino a 3.500 euro, cioè 6.776.945 lire al cambio fisso (esempio calcolato). Tutto esaurito.",
        "Secondo il listino 2026/27 riportato dalla stampa, platea e palchi andavano da 2.000 a 3.500 euro, le gallerie da 150 a 400 euro e i posti senza visibilità del palco 50 euro: 70 volte meno della poltrona più cara. Nel 2025 il biglietto più caro costava 3.200 euro. La Prima del 2025 ha incassato 2.679.482 euro, record di sempre (2.560.000 nel 2024).",
        "Sei mai stato alla Scala, anche in galleria? Scrivi nei commenti l'anno e quanto hai pagato il biglietto.",
        "Fonti: Teatro alla Scala, scheda ufficiale Otello - Prima 7 dicembre (tutto esaurito, inizio ore 18); listino 2026/27 riportato da L'Opera per Tutti (10/6/2026), Il Giorno e Fanpage; ANSA 7/12/2025 (incassi della Prima 2023-2025). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#primadellascala #otello #lira #storiadeisoldi",
    ],
)
