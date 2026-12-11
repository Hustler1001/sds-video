# Short dal video lungo «La lira contro i mercati nel 1992, mossa per mossa» (uscita 11/12/2026, 7:35), mossa 2.
# Cifre già verificate con due fonti nella spec spec/2026-12-11-lira-1992-mossa-per-mossa.py:
#   D.L. 11 luglio 1992 n. 333 (conv. L. 359/1992): prelievo straordinario del 6 per mille sui depositi bancari e postali,
#   saldi al 9 luglio 1992 (Gazzetta Ufficiale; Corte costituzionale sent. 73/1996). Gettito circa 5.300 miliardi
#   (Banca d'Italia, Bollettini economici 19 e 20); manovra di settembre 93.000 miliardi.
# Istat, coefficienti annuali 1861-2025: 1992 = 2,039. Esempio calcolato.
CAMBIO = 1936.27
prelievo = 10_000_000 * 6 // 1000
assert prelievo == 60_000
assert round(prelievo * 2.039 / CAMBIO, 2) == 63.18
assert round(10_000_000 * 2.039 / CAMBIO) == 10531
assert round(5300 / 93000 * 100, 1) == 5.7
TITLE = "Il prelievo sui conti del 1992"
UNDER = "prelievo"
YEAR = 1992
TIMELINE = (1960, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="bank", big="6 per mille", sub1="Su tutti i conti in banca e alla posta",
         sub2="Saldi del 9 luglio 1992", src="Fonte: decreto-legge 11 luglio 1992, n. 333", year=1992,
         text="6 per mille. Nel luglio del 1992 lo Stato lo preleva da tutti i conti in banca e alla posta, "
              "sui saldi del 9 luglio. Senza chiedere a nessuno."),
    dict(kind="list", heading="Quanto è costato", year=1992,
         items=[("Su 10 milioni: 60.000 lire", "milioni"), ("Oggi sarebbero 63,18 €", "oggi"),
                ("Incasso: 5.300 miliardi di lire", "incasso"), ("Meno del 6% della manovra", "manovra")],
         src="Fonti: Banca d'Italia, Bollettini 19 e 20 · Istat · Esempio calcolato",
         text="Su un conto da 10 milioni di lire, se ne vanno 60.000. Con l'inflazione, oggi sarebbero 63 euro e 18. "
              "L'incasso totale? Circa 5.300 miliardi di lire. Ma è meno del 6 per cento della manovra che arriva a settembre."),
    dict(kind="end", big="Il documentario completo", sub1="è sul canale", sub2="«La lira contro i mercati, 1992» · 7 minuti",
         text="Tu nel 1992 avevi un conto? Te lo ricordi quel prelievo? Scrivilo nei commenti. "
              "E la partita completa della lira contro i mercati, mossa per mossa, è sul canale."),
]
PUBLISH = dict(
    title="Il prelievo del 6 per mille sui conti correnti: luglio 1992, quanto ci è costato",
    paragraphs=[
        "Luglio 1992: con il decreto-legge n. 333 dell'11 luglio lo Stato preleva il 6 per mille da tutti i depositi in banca e alla posta, calcolato sui saldi del 9 luglio. Su un conto da 10 milioni di lire erano 60.000 lire: con i coefficienti Istat, circa 63,18 euro di oggi (esempio calcolato).",
        "Il prelievo rese circa 5.300 miliardi di lire, meno del 6% della manovra da 93.000 miliardi di settembre. È la mossa 2 del nostro video «La lira contro i mercati nel 1992, mossa per mossa»: la trovi sul canale.",
        "Tu nel 1992 avevi un conto? Ti ricordi quel prelievo? Scrivilo nei commenti.",
        "Fonti: decreto-legge 11 luglio 1992, n. 333, convertito dalla legge 359/1992 (Gazzetta Ufficiale); Corte costituzionale, sentenza 73/1996; Banca d'Italia, Bollettini economici n. 19 (ottobre 1992) e n. 20 (febbraio 1993); Istat, «Il valore della moneta in Italia dal 1861 al 2025» (1992 = 2,039). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#1992 #lira #contocorrente #storiadeisoldi",
    ],
)
