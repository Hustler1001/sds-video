# Libretti di risparmio al portatore.
#   - Dal 6/12/2011 saldo inferiore a 1.000 euro; libretti esistenti da regolarizzare entro il 31/3/2012;
#     sanzione non inferiore a 3.000 euro per saldi pari o superiori (Poste Italiane, "Normativa antiriciclaggio").
#   - Dal 4/7/2017 (D.Lgs. 90/2017, art. 49 D.Lgs. 231/2007) solo libretti nominativi; quelli al portatore vanno estinti
#     entro il 31/12/2018; dopo, sanzione amministrativa da 250 a 500 euro (MEF, comunicato stampa n. 187 del 22/11/2018).
# Lire (esempio calcolato), cambio 1.936,27.
C = 1936.27
assert round(1000 * C) == 1_936_270
assert round(500 * C) == 968_135
TITLE = "Il libretto senza nome"
UNDER = "senza nome"
YEAR = 2018
TIMELINE = (1990, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="piggy", big="500 €", sub1="La multa massima",
         sub2="Libretto al portatore non chiuso entro il 2018", src="Fonte: MEF, comunicato n. 187 del 2018", year=2018,
         text="Fino a 500 euro di multa. È quanto rischia chi non ha chiuso in tempo un libretto di risparmio al portatore, "
              "quello senza nome, che bastava avere in mano."),
    dict(kind="list", heading="Come è finito il libretto al portatore", year=2017,
         items=[("2011: saldo sotto 1.000 euro", "2011"), ("31/3/2012: saldi da ridurre", "ridurre"),
                ("4/7/2017: solo libretti col nome", "nome"), ("31/12/2018: da chiudere tutti", "chiudere")],
         src="Fonti: Poste Italiane; MEF; decreto 231 del 2007, art. 49",
         text="Dal 2011 il saldo doveva restare sotto i 1.000 euro, cioè meno di 1.936.270 lire. "
              "I libretti più ricchi andavano ridotti entro marzo 2012. Dal 4 luglio 2017 si aprono solo libretti col nome. "
              "E quelli vecchi andavano chiusi tutti entro il 31 dicembre 2018."),
    dict(kind="end", big="Ce l'avevi?", sub1="Il libretto al portatore in famiglia", sub2="Scrivi: in Posta o in banca?",
         text="In famiglia c'era un libretto al portatore? Era della Posta o della banca? Scrivilo nei commenti."),
]
PUBLISH = dict(
    title="Libretto al portatore: fino a 500 euro di multa se non è stato chiuso entro il 2018",
    paragraphs=[
        "Il libretto di risparmio al portatore, quello senza nome, apparteneva a chi lo aveva in mano. Dal 4 luglio 2017 banche e Poste possono emettere solo libretti nominativi, e quelli al portatore andavano estinti entro il 31 dicembre 2018: per chi non lo ha fatto è prevista una sanzione amministrativa da 250 a 500 euro (MEF).",
        "Già dal 6 dicembre 2011 il saldo di un libretto al portatore doveva restare sotto i 1.000 euro (circa 1.936.270 lire, esempio calcolato), e i libretti con saldi più alti andavano regolarizzati entro il 31 marzo 2012 (Poste Italiane).",
        "In famiglia c'era un libretto al portatore? Era della Posta o della banca? Scrivilo nei commenti.",
        "Fonti: Ministero dell'Economia e delle Finanze, comunicato stampa n. 187 del 22/11/2018; Poste Italiane, Normativa antiriciclaggio; decreto legislativo 21 novembre 2007, n. 231, art. 49, come modificato dal decreto legislativo 25 maggio 2017, n. 90. Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#libretto #risparmio #lira #storiadeisoldi",
    ],
)
