# TREND (5-6/12/2026): Frosinone-Inter 4-4 (14a giornata Serie A, 5/12/2026), prima ricerca su Google Trends Italia (500K+).
#   Frosinone avanti 4-1 a fine primo tempo, Inter pareggia nel recupero con doppietta di Pio Esposito (ANSA 5/12/2026).
# Dati di bilancio, esercizio 2025/26 (chiuso al 30/6/2026):
#   Inter: ricavi 517,7 milioni (comunicato inter.it 12/10/2026: "€518 milioni"), costo del personale 239,7 milioni
#          (bilancio, riportato da Calcio e Finanza).
#   Frosinone (stagione in Serie B, poi promosso): ricavi totali 22,4 milioni, costo del personale 19,9 milioni,
#          perdita 13,4 milioni (bilancio al 30/6/2026, riportato da TuttoFrosinone).
# Conversione in lire al cambio fisso 1.936,27 (esempio calcolato).
CAMBIO = 1936.27
RI, RF = 517.7, 22.4
PI, PF = 239.7, 19.9
assert round(RI / RF) == 23
assert round(PI / PF) == 12
assert round(RI * CAMBIO / 1000) == 1002
assert round(RF * CAMBIO / 1000) == 43
TITLE = "Frosinone-Inter 4-4"
UNDER = "4-4"
YEAR = 2026
TIMELINE = (1990, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="scale", big="23 a 1", sub1="Frosinone-Inter: 4-4 in campo",
         sub2="Ma nei bilanci la partita è un'altra", src="Bilanci dei club, stagione 2025/26", year=2026,
         text="Frosinone-Inter 4 a 4 in campo. Ma nei bilanci la partita finisce 23 a 1. "
              "Il Frosinone era avanti 4 a 1 all'intervallo, e l'Inter ha pareggiato solo nel recupero."),
    dict(kind="list", heading="Ricavi 2025/26", year=2026,
         items=[("Inter: 517,7 milioni", "Inter"), ("Frosinone: 22,4 milioni", "Frosinone"),
                ("All'Inter 23 volte di più", "volte")],
         src="Bilanci al 30/6/2026 · il Frosinone era in Serie B",
         text="Nell'ultima stagione l'Inter ha incassato 517,7 milioni di euro. Il Frosinone, che giocava ancora in Serie B, 22,4 milioni. "
              "Ventitré volte di meno."),
    dict(kind="list", heading="Stipendi e staff 2025/26", year=2026,
         items=[("Inter: 239,7 milioni", "Inter"), ("Frosinone: 19,9 milioni", "Frosinone"),
                ("In lire: 1.002 miliardi contro 43", "lire")],
         src="Costo del personale a bilancio · lire al cambio 1.936,27",
         text="Per giocatori e staff l'Inter ha speso 239,7 milioni, il Frosinone 19,9: 12 volte di meno. "
              "E in lire? I ricavi dell'Inter sono 1.002 miliardi di lire, quelli del Frosinone 43 miliardi."),
    dict(kind="end", big="Davide contro Golia", sub1="Ti ricordi un'altra partita così?", sub2="Scrivi squadre e anno nei commenti",
         text="Ti ricordi un'altra partita in cui una piccola ha fatto tremare una grande? Scrivi le squadre e l'anno nei commenti."),
]
PUBLISH = dict(
    title="Frosinone-Inter 4-4, ma nei bilanci è 23 a 1: ricavi e stipendi a confronto",
    paragraphs=[
        "Frosinone-Inter 4-4: il Frosinone era avanti 4-1 all'intervallo, l'Inter ha pareggiato nel recupero con la doppietta di Pio Esposito. Ma nei bilanci la partita è un'altra.",
        "Nella stagione 2025/26 l'Inter ha avuto ricavi per 517,7 milioni di euro, il Frosinone (allora in Serie B) per 22,4 milioni: 23 volte di meno. Il costo del personale, cioè giocatori e staff, è stato di 239,7 milioni per l'Inter e di 19,9 milioni per il Frosinone. In lire, al cambio fisso di 1.936,27, i ricavi dell'Inter sarebbero circa 1.002 miliardi, quelli del Frosinone circa 43 miliardi (esempio calcolato).",
        "Ti ricordi un'altra partita in cui una piccola ha fatto tremare una grande? Scrivi le squadre e l'anno nei commenti.",
        "Fonti: comunicato FC Internazionale Milano del 12/10/2026 (ricavi 2025/26) e bilancio Inter al 30/6/2026 riportato da Calcio e Finanza (costo del personale); bilancio Frosinone Calcio al 30/6/2026 riportato da TuttoFrosinone; ANSA 5/12/2026 (risultato). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#frosinoneinter #seriea #lira #storiadeisoldi",
    ],
)
