# TREND (9/12/2026): "sanremo 2027" in tendenza su Google Trends Italia; l'11/12/2026 Stefano De Martino annuncia i Big
#   a "Sarà Sanremo" su Rai1 (Sorrisi). Festival 2027: 16-20 febbraio (Il Fatto Quotidiano, 6/6/2026).
# Sanremo 2026:
#   - raccolta pubblicitaria 72 milioni, "oltre il 10% in più" del 2025 (Luca Poggi, ad Rai Pubblicità; ANSA/LaPresse 1/3/2026).
#   - listino Rai Pubblicità riportato da ItaliaOggi (17/2/2026): finale 28/2, spot 15" slot "Sanremo 2" (21.45) 159.219 euro;
#     spot 15" alle 25.00-25.15: 62.080,52 euro (netto Iva). Listino riportato dalla stampa.
#   - impatto economico stimato 252,1 milioni (EY, comunicato 13/2/2026: stima).
#   - finale: share 68,8% (ANSA).
# Calcoli (esempio calcolato), cambio fisso 1.936,27.
C = 1936.27
spot, raccolta = 159_219, 72_000_000
assert round(spot / 15) == 10615
assert round(spot * C / 1e6) == 308              # circa 308 milioni di lire
assert round(raccolta * C / 1e9) == 139          # circa 139 miliardi di lire
TITLE = "Sanremo, quanto vale uno spot"
UNDER = "spot"
YEAR = 2026
TIMELINE = (1990, 2027)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="tv", big="159.219 €", sub1="15 secondi di pubblicità",
         sub2="Finale di Sanremo 2026, prima serata", src="Listino Rai Pubblicità riportato da ItaliaOggi", year=2026,
         text="159.219 euro per 15 secondi. Tanto costava uno spot nella finale di Sanremo 2026, in prima serata: "
              "10.615 euro al secondo."),
    dict(kind="hero", icon="coin:L.", big="308 milioni", sub1="Quello spot, in lire",
         sub2="Tutta la pubblicità del Festival: 139 miliardi", src="Esempio calcolato · cambio 1.936,27", year=2026,
         text="In lire fanno 308 milioni per un quarto di minuto. E tutta la pubblicità del Festival 2026, "
              "72 milioni di euro, vale 139 miliardi di lire."),
    dict(kind="list", heading="Sanremo 2026 in numeri", year=2026,
         items=[("Pubblicità: 72 milioni (+10%)", "pubblicità"), ("Finale: 68,8% di share", "share"),
                ("Impatto stimato: 252 milioni", "impatto"), ("Big 2027: annuncio l'11 dicembre", "dicembre")],
         src="Rai Pubblicità · ANSA · stima EY",
         text="La pubblicità è cresciuta di oltre il 10% in un anno. La finale ha fatto il 68,8% di share. "
              "Secondo una stima di EY, l'impatto economico vale 252 milioni. E i Big del 2027 si scoprono l'11 dicembre."),
    dict(kind="end", big="Più o meno di 72?", sub1="Milioni di pubblicità nel 2027", sub2="Scrivi la tua cifra nei commenti",
         text="Secondo te Sanremo 2027 supera i 72 milioni di pubblicità, o scende? Scrivi la tua cifra nei commenti."),
]
PUBLISH = dict(
    title="Sanremo 2027: uno spot nella finale costa 159.219 euro per 15 secondi (308 milioni di lire)",
    paragraphs=[
        "Sanremo: nella finale del Festival 2026 uno spot di 15 secondi in prima serata costava 159.219 euro di listino, cioè circa 10.615 euro al secondo (esempio calcolato). In lire, al cambio fisso di 1.936,27, sono circa 308 milioni.",
        "Sanremo 2026 ha raccolto 72 milioni di euro di pubblicità, oltre il 10% in più del 2025 (dato di Rai Pubblicità), pari a circa 139 miliardi di lire. La finale ha avuto il 68,8% di share e, secondo una stima di EY, l'impatto economico complessivo del Festival è di circa 252 milioni. I Big di Sanremo 2027 vengono annunciati l'11 dicembre; il Festival è in programma dal 16 al 20 febbraio 2027.",
        "Secondo te Sanremo 2027 supera i 72 milioni di pubblicità o scende? Scrivi la tua cifra nei commenti.",
        "Fonti: Rai Pubblicità (Luca Poggi, conferenza stampa del 1/3/2026, ANSA e LaPresse); listino Rai Pubblicità riportato da ItaliaOggi il 17/2/2026; EY, comunicato del 13/2/2026 (stima di impatto economico); TV Sorrisi e Canzoni (annuncio dei Big). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#sanremo2027 #sanremo #lira #storiadeisoldi",
    ],
)
