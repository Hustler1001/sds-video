# TREND (5/12/2026): le tredicesime di dicembre. Stima Ufficio studi Confcommercio (ANSA 5/12/2026, La Notte Online 5/12/2026):
#   tredicesime nette 2026 (dipendenti e pensionati) 57,4 miliardi (55,8 nel 2025); disponibili ai consumi 48,6 miliardi,
#   "il valore più elevato di sempre in termini nominali" (+1,7 miliardi sul 2025); spesa media per famiglia a dicembre
#   finanziata dalla tredicesima 1.922 euro; regali di Natale 8,4 miliardi (8,9 nel 2025, circa mezzo miliardo in meno).
# Conversione in lire al cambio fisso 1.936,27 (esempio calcolato). Sono STIME: dirlo a voce e a schermo.
CAMBIO = 1936.27
assert round(57.4e9 * CAMBIO / 1e12) == 111       # 111.000 miliardi di lire
assert round(1922 * CAMBIO, -3) == 3_722_000 and int(1922 * CAMBIO) == 3_721_510
assert round(57.4 - 55.8, 1) == 1.6 and round(8.9 - 8.4, 1) == 0.5
TITLE = "Tredicesime 2026"
UNDER = "Tredicesime"
YEAR = 2026
TIMELINE = (1990, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="envelope", big="57,4 miliardi", sub1="Le tredicesime nette del 2026",
         sub2="Dipendenti e pensionati · stima", src="Stima Confcommercio · ANSA 5/12/2026", year=2026,
         text="57,4 miliardi di euro. È quanto valgono le tredicesime di quest'anno, secondo una stima di Confcommercio. In lire sarebbero più di 111.000 miliardi."),
    dict(kind="list", heading="Dove finiscono (stime)", year=2026,
         items=[("Nei negozi: 48,6 miliardi", "negozi"), ("A famiglia: 1.922 euro", "famiglia"),
                ("Regali: 8,4 miliardi", "regali")],
         src="Stime Confcommercio · Natale 2026",
         text="Nei negozi ne arriveranno 48,6 miliardi: in euro correnti, il valore più alto di sempre. In media ogni famiglia spenderà a dicembre 1.922 euro. Ma per i regali solo 8,4 miliardi: mezzo miliardo in meno dell'anno scorso."),
    dict(kind="hero", icon="coin:L.", big="3.721.000 lire", sub1="I 1.922 euro a famiglia, in lire",
         sub2="Al cambio fisso di 1.936,27", src="Esempio calcolato", year=2026,
         text="Per capirci: quei 1.922 euro a famiglia, in lire, sono 3.721.000 lire. Tutti spesi in un mese."),
    dict(kind="end", big="E tu quanto spendi?", sub1="Più o meno di 1.922 euro?", sub2="Scrivi la tua cifra nei commenti",
         text="E tu, a dicembre spendi più o meno di 1.922 euro? Scrivi la tua cifra nei commenti."),
]
PUBLISH = dict(
    title="Tredicesime 2026: 57,4 miliardi. Quanto spende una famiglia a dicembre, in lire?",
    paragraphs=[
        "Tredicesime 2026: secondo una stima dell'Ufficio studi di Confcommercio valgono 57,4 miliardi di euro netti tra dipendenti e pensionati (55,8 nel 2025). Nei negozi ne arriveranno 48,6 miliardi, il valore più alto di sempre in euro correnti.",
        "In media ogni famiglia spenderà a dicembre 1.922 euro, cioè circa 3.721.000 lire al cambio fisso di 1.936,27 (esempio calcolato). Per i regali di Natale la stima è di 8,4 miliardi, circa mezzo miliardo in meno del 2025.",
        "E tu, a dicembre spendi più o meno di 1.922 euro? Scrivi la tua cifra nei commenti.",
        "Fonti: ANSA, «Confcom, dalle tredicesime 48,6 miliardi per i consumi, livello record», 5 dicembre 2026 (stime Ufficio studi Confcommercio con Format Research). Le cifre sono stime, non dati ufficiali. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#tredicesima #natale2026 #lira #storiadeisoldi",
    ],
)
