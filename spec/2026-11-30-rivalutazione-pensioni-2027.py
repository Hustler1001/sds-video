# Short TREND "rivalutazione pensioni 2027" (Google Trends Italia 28/11/2026, 5.000+ ricerche; trend piu' forte "harry kane" scartato:
# solo una partita, nessuna cifra di soldi verificabile su fonte primaria).
# Fonte primaria: Decreto interministeriale MEF-Lavoro 13/11/2026 "Perequazione delle pensioni con decorrenza dal 1 gennaio 2027",
# G.U. n. 274 del 24/11/2026 (testo letto nel PDF del decreto ripreso da lavorosi.it): art. 1 "+1,4 dal 1 gennaio 2026" (definitivo 2025);
# art. 2 "+3,2 dal 1 gennaio 2027, salvo conguaglio". Il 3,2 e' provvisorio (stima Istat di ott-dic 2026).
# Trattamento minimo 2026: 603,40 x 1,014 = 611,85 euro; soglia 4 volte il minimo = 2.447,40 (aumento pieno fino a li': regola attuale e anche
# nella manovra 2027 in discussione, che taglia solo sopra). Storia: Istat FOI medie annue 2022 +8,1, 2023 +5,4, 2024 +0,8, 2025 +1,4
# (gia' verificati, spec 2026-12-07). Esempi in euro LORDI calcolati.
assert round(603.40 * 1.014, 2) == 611.85
assert round(611.85 * 4, 2) == 2447.40
ex = {b: round(b * 0.032, 2) for b in (1000, 1500, 2000)}
assert ex == {1000: 32.0, 1500: 48.0, 2000: 64.0}
assert round(1000 * 0.032 * 13) == 416
TITLE = "Rivalutazione pensioni 2027"
UNDER = "2027"
YEAR = 2027
TIMELINE = (1900, 2027)
VOICE = "it-IT-ElsaNeural"
RATE = "+7%"
SCENES = [
    dict(kind="hero", icon="percent", big="+3,2%", sub1="Pensioni più alte da gennaio 2027",
         sub2="Percentuale provvisoria, salvo conguaglio", src="Fonte: Decreto MEF-Lavoro 13/11/2026, G.U. n. 274 del 24/11/2026", year=2027,
         text="Più 3,2 per cento. È l'aumento delle pensioni dal primo gennaio 2027. Lo fissa il decreto del 13 novembre, pubblicato in Gazzetta il 24."),
    dict(kind="list", heading="Quanto in più al mese (lordo)", year=2027,
         items=[("Su 1.000 €: +32 €", "mille"), ("Su 1.500 €: +48 €", "1.500"), ("Su 2.000 €: +64 €", "2.000"),
                ("Pieno fino a 2.447 € lordi", "pieno")],
         src="Esempio calcolato, importi lordi",
         text="In euro, al lordo: su una pensione di mille euro sono 32 euro in più al mese. Su 1.500, 48 euro. Su 2.000, 64 euro. L'aumento è pieno fino a 2.447 euro lordi al mese; sopra, è più basso."),
    dict(kind="list", heading="Il carovita degli ultimi anni", year=2026,
         items=[("2022: +8,1%", "2022"), ("2023: +5,4%", "2023"), ("2024: +0,8%", "2024"),
                ("2025: +1,4%", "2025"), ("2026: +3,2% (stima)", "torna")],
         src="Fonte: Istat, indice FOI, usato per adeguare le pensioni",
         text="Il motivo è l'inflazione: più 8,1 per cento nel 2022, 5,4 nel 2023, poi 0,8 nel 2024 e 1,4 nel 2025. Nel 2026 torna a salire: più 3,2, per ora una stima."),
    dict(kind="end", big="Quanto prendi in più?", sub1="Moltiplica la tua pensione per 0,032", sub2="Scrivi il risultato nei commenti",
         text="Moltiplica la tua pensione lorda per zero virgola zero trentadue: quanto ti viene? Scrivilo nei commenti."),
]
PUBLISH = dict(
    title="Rivalutazione pensioni 2027: +3,2% da gennaio. Quanto aumentano in euro",
    paragraphs=[
        "Rivalutazione pensioni 2027: dal 1° gennaio le pensioni salgono del 3,2%. Lo stabilisce il decreto del Ministero dell'Economia e del Ministero del Lavoro del 13 novembre 2026, pubblicato nella Gazzetta Ufficiale n. 274 del 24 novembre 2026. La percentuale è provvisoria: si basa su una stima Istat degli ultimi mesi del 2026 e verrà conguagliata l'anno dopo.",
        "Esempi calcolati, al lordo: una pensione di 1.000 euro al mese sale di 32 euro, una di 1.500 euro di 48 euro, una di 2.000 euro di 64 euro. L'aumento è pieno fino a quattro volte il trattamento minimo, cioè 2.447,40 euro lordi al mese; sopra, la percentuale è più bassa (la legge di bilancio 2027, ancora in discussione, può cambiare le fasce sopra questa soglia).",
        "Il motivo è l'inflazione misurata dall'Istat con l'indice FOI: +8,1% nel 2022, +5,4% nel 2023, +0,8% nel 2024, +1,4% nel 2025 e, per ora, +3,2% stimato per il 2026.",
        "Moltiplica la tua pensione lorda per 0,032: quanto ti viene? Scrivilo nei commenti.",
        "Fonti: Decreto interministeriale 13 novembre 2026, «Perequazione delle pensioni con decorrenza dal 1° gennaio 2027» (G.U. n. 274 del 24/11/2026), art. 1 e 2; Istat, indice dei prezzi FOI, medie annue. Video a scopo informativo ed educativo, non è consulenza previdenziale.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#rivalutazionepensioni #pensioni2027 #inflazione #storiadeisoldi",
    ],
)
