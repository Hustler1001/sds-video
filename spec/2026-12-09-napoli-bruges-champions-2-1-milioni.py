# TREND (8/12/2026): Napoli-Club Brugge, 6a giornata della fase campionato di Champions League (8/12/2026, Maradona).
#   Prima del match il Napoli era 28° con 4 punti in 5 partite (1 vittoria, 1 pareggio, 3 sconfitte) (Goal.com, UEFA.com).
# Premi UEFA Champions League 2026/27 (circolare UEFA 2026/48 del 13/7/2026; Calcio e Finanza 13/7/2026):
#   quota di partenza 18,62 mln; vittoria 2,1 mln; pareggio 700.000; playoff 1 mln; ottavi 11 mln; quarti 12,5;
#   semifinali 15; finale 18,5; vincitore +6,5. Esclusi pilastro "valore" (market pool + coefficiente), variabili.
# Calcoli (esempio calcolato), lire al cambio fisso 1.936,27.
CAMBIO = 1936.27
V, P, Q = 2_100_000, 700_000, 18_620_000
assert round(V / 90) == 23333
assert round(V * CAMBIO / 1e6) == 4066          # 4.066 milioni di lire = 4 miliardi e 66 milioni
assert round(P * CAMBIO / 1e6) == 1355          # 1 miliardo e 355 milioni
napoli = Q + 1 * V + 1 * P
assert napoli == 21_420_000
assert round(11_000_000 / V, 1) == 5.2          # gli ottavi valgono più di 5 vittorie
TITLE = "Napoli-Bruges, quanto vale"
UNDER = "vale"
YEAR = 2026
TIMELINE = (1990, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="euro", big="2,1 milioni", sub1="Il premio UEFA per ogni vittoria",
         sub2="Champions League 2026/27", src="Fonte: UEFA, distribuzione dei ricavi 2026/27", year=2026,
         text="2,1 milioni di euro. È quanto paga la UEFA per una sola vittoria in Champions League. "
              "Napoli-Bruges valeva questo: 23.333 euro al minuto."),
    dict(kind="list", heading="Il listino Champions 2026/27", year=2026,
         items=[("Solo per esserci: 18,62 milioni", "esserci"), ("Pareggio: 700.000 euro", "pareggio"),
                ("Ottavi di finale: 11 milioni", "ottavi"), ("Vincere la coppa: +6,5 milioni", "coppa")],
         src="Premi fissi UEFA · esclusa la quota variabile",
         text="Solo per esserci, ogni squadra prende 18,62 milioni. Un pareggio vale 700.000 euro. "
              "Arrivare agli ottavi di finale, 11 milioni: più di 5 vittorie. E vincere la coppa, altri 6,5 milioni."),
    dict(kind="hero", icon="coin:L", big="4 miliardi", sub1="Una vittoria, in lire",
         sub2="Un pareggio: 1 miliardo e 355 milioni", src="Esempio calcolato · cambio 1.936,27", year=2026,
         text="E in lire? Una vittoria in Champions sono 4 miliardi e 66 milioni di lire. Un pareggio, 1 miliardo e 355 milioni. "
              "Prima della partita col Bruges, il Napoli aveva già 21 milioni e 420.000 euro di premi fissi."),
    dict(kind="end", big="Quanto incasserà?", sub1="Napoli agli ottavi?", sub2="Scrivi la tua cifra nei commenti",
         text="Secondo te il Napoli arriva agli ottavi, e quanti milioni incassa in tutto? Scrivi la tua cifra nei commenti."),
]
PUBLISH = dict(
    title="Napoli-Bruges: in Champions una vittoria vale 2,1 milioni di euro (4 miliardi di lire)",
    paragraphs=[
        "Napoli-Bruges, sesta giornata di Champions League: ogni vittoria nella fase campionato vale 2,1 milioni di euro di premio UEFA, cioè circa 23.333 euro al minuto (esempio calcolato).",
        "I premi fissi della Champions 2026/27: 18,62 milioni solo per partecipare, 2,1 milioni a vittoria, 700.000 euro a pareggio, 1 milione per gli spareggi, 11 milioni per gli ottavi, 12,5 per i quarti, 15 per le semifinali, 18,5 per la finale e altri 6,5 per chi vince. In lire, al cambio fisso di 1.936,27, una vittoria sono circa 4 miliardi e 66 milioni e un pareggio circa 1 miliardo e 355 milioni. Prima della partita con il Bruges il Napoli (1 vittoria e 1 pareggio in 5 gare) aveva già 21,42 milioni di premi fissi, esclusa la quota variabile legata a diritti tv e ranking (esempio calcolato).",
        "Secondo te il Napoli arriva agli ottavi, e quanti milioni incassa in tutto? Scrivi la tua cifra nei commenti.",
        "Fonti: UEFA, circolare n. 48/2026 sulla distribuzione dei ricavi delle competizioni UEFA per club 2026/27; Calcio e Finanza, 13/7/2026; UEFA.com e Goal.com (classifica prima della partita). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#napolibruges #championsleague #lira #storiadeisoldi",
    ],
)
