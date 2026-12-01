# Short serie "Quanto valgono oggi X lire?" (foglio Idee, In corso).
# Fonti: Istat, coefficienti annuali 1861-2025 (FOI, valori del 2025): 1985 = 3,011; 1990 = 2,285; 1995 = 1,785; 2001 = 1,551.
# Banca d'Italia, Museo della banconota, «Emissioni» (1982-97): "Tra il 1982 e il 1985 la serie delle banconote in circolazione
#   fu completamente rinnovata dall'emissione di cinque nuovi biglietti nei tagli da 1.000, 5.000, 10.000, 50.000 e 100.000 lire."
CAMBIO = 1936.27
C = {1985: 3.011, 1990: 2.285, 1995: 1.785, 2001: 1.551}
V = {y: round(100_000 * c / CAMBIO, 2) for y, c in C.items()}
assert V == {1985: 155.51, 1990: 118.01, 1995: 92.19, 2001: 80.10}, V
assert round(100_000 / CAMBIO, 2) == 51.65
TITLE = "100.000 lire del 1985, oggi"
UNDER = "1985"
YEAR = 1985
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="bank", big="155,51 €", sub1="Oggi: 100.000 lire del 1985",
         sub2="Al cambio dell'euro erano solo 51,65 €", src="Fonte: Istat, coefficienti di rivalutazione · Esempio calcolato", year=1985,
         text="155 euro e 51. Tanto valgono oggi 100.000 lire del 1985, secondo i coefficienti dell'Istat. Al cambio dell'euro, invece, erano solo 51 euro e 65."),
    dict(kind="hero", icon="coin:lire", big="1982-1985", sub1="Banconote tutte nuove",
         sub2="1.000, 5.000, 10.000, 50.000 e 100.000 lire", src="Fonte: Banca d'Italia, Museo della banconota", year=1983,
         text="Proprio tra il 1982 e il 1985 la Banca d'Italia rinnovò tutte le banconote in circolazione: 1.000, 5.000, 10.000, 50.000 e 100.000 lire."),
    dict(kind="list", heading="100.000 lire, a prezzi di oggi", year=2001,
         items=[("1985: 155,51 €", "1985"), ("1990: 118,01 €", "1990"), ("1995: 92,19 €", "1995"), ("2001: 80,10 €", "2001")],
         src="Esempio calcolato con i coefficienti Istat",
         text="Ma la stessa banconota perdeva valore anno dopo anno. Nel 1990 valeva 118 euro di oggi. Nel 1995, 92. E nel 2001, l'ultimo anno della lira, 80 euro."),
    dict(kind="end", big="Cosa compravi?", sub1="Con 100.000 lire nel 1985", sub2="Scrivilo nei commenti · iscriviti",
         text="E tu, con 100.000 lire nel 1985, cosa compravi? Scrivilo nei commenti. E iscriviti per il prossimo anno."),
]
PUBLISH = dict(
    title="100.000 lire del 1985 oggi valgono 155 euro, non 51: il calcolo Istat",
    paragraphs=[
        "100.000 lire del 1985 valgono oggi circa 155,51 euro, secondo i coefficienti di rivalutazione Istat. Al cambio fisso dell'euro (1.936,27 lire) erano invece 51,65 euro (esempio calcolato).",
        "Tra il 1982 e il 1985 la Banca d'Italia rinnovò tutta la serie delle banconote: 1.000, 5.000, 10.000, 50.000 e 100.000 lire. Ma la stessa banconota perdeva valore con l'inflazione: 118,01 euro di oggi nel 1990, 92,19 nel 1995, 80,10 nel 2001.",
        "Con 100.000 lire nel 1985 cosa compravi? Scrivilo nei commenti.",
        "Fonti: Istat, «Il valore della moneta in Italia dal 1861 al 2025», coefficienti 1985 = 3,011, 1990 = 2,285, 1995 = 1,785, 2001 = 1,551; Banca d'Italia, Museo della banconota, «Emissioni». Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#lira #inflazione #banconote #storiadeisoldi",
    ],
)
