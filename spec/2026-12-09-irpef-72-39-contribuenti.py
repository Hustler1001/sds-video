# Short tratto dal documentario 03 «Tasse al 72%» (in uscita il 1/12/2026; questo short esce il 9/12, a documentario pubblico).
# Fonti: UPB, Audizione sulla riforma Irpef (2/2/2021), p. 6: "L'Irpef prevedeva inizialmente 32 scaglioni con aliquote legali crescenti
# dal 10 al 72 per cento"; tabella "1983-1988 9 18,0 65,0". Il dato dei 39 contribuenti nel 1979 al 72%: "Secondo i dati del Dipartimento
# delle Finanze ... nel 1979 in quello piu' alto con aliquota 72 per cento c'erano solo 39 contribuenti, lo 0,00016 per cento del totale"
# (M. Baldini, Il Foglio 6/5/2023). Usato anche nel Doc 03. Oggi aliquota massima 43%.
# Calcolo: 39 / 0,0000016 = circa 24,4 milioni di contribuenti (coerente con l'ordine di grandezza dell'epoca, non mostrato).
assert round(39 / 0.0000016 / 1e6, 1) == 24.4
TITLE = "Tasse al 72%: chi le pagava?"
UNDER = "72%"
YEAR = 1979
TIMELINE = (1900, 2026)
VOICE = "it-IT-ElsaNeural"
RATE = "+4%"
SCENES = [
    dict(kind="hero", icon="people", big="39", sub1="Gli italiani nello scaglione al 72%",
         sub2="Nel 1979, in tutta Italia", src="Fonte: dati del Dipartimento delle Finanze (citati da M. Baldini)", year=1979,
         text="39. Tanti erano, nel 1979, gli italiani che pagavano l'Irpef con l'aliquota più alta: il 72 per cento. Trentanove persone in tutto il Paese."),
    dict(kind="list", heading="L'Irpef, allora e dopo", year=1983,
         items=[("1974: 32 scaglioni", "1974"), ("Dal 10% al 72%", "dieci"),
                ("1983: 9 scaglioni, dal 18% al 65%", "1983"), ("Oggi il massimo è il 43%", "oggi")],
         src="Fonte: Ufficio parlamentare di bilancio, audizione del 2/2/2021",
         text="L'Irpef nasce nel 1974 con 32 scaglioni, dal dieci al 72 per cento. Nel 1983 diventano 9, dal 18 al 65 per cento. Oggi il massimo è il 43 per cento."),
    dict(kind="hero", icon="steps", big="0,00016%", sub1="La quota dei contribuenti al 72%",
         sub2="Il peso vero cadeva su redditi medi e bassi", src="Fonte: Dipartimento delle Finanze (citato da M. Baldini)", year=1979,
         text="Quei 39 erano lo 0,00016 per cento dei contribuenti. L'aliquota record faceva paura, ma il peso vero cadeva sui redditi medi, sui dipendenti e sui pensionati."),
    dict(kind="end", big="Il documentario completo", sub1="è sul canale", sub2="«Tasse al 72%» · dal 1864 a oggi",
         text="Dalla tassa sul macinato all'Irpef di oggi, tutta la storia è nel documentario completo: è sul canale. E tu, ti ricordi la tua prima dichiarazione dei redditi? Di che anno era? Scrivilo nei commenti."),
]
PUBLISH = dict(
    title="Tasse al 72%: nel 1979 erano solo 39 italiani. La storia dell'Irpef",
    paragraphs=[
        "Nel 1979 nello scaglione più alto dell'Irpef, quello con l'aliquota al 72%, c'erano solo 39 contribuenti in tutta Italia: lo 0,00016% del totale, secondo i dati del Dipartimento delle Finanze citati dall'economista Massimo Baldini.",
        "L'Irpef nasce nel 1974 con 32 scaglioni, dal 10% al 72%. Nel 1983 gli scaglioni diventano 9, dal 18% al 65%. Oggi l'aliquota massima è il 43%.",
        "La storia completa, dalla tassa sul macinato all'Iva e all'Irpef di oggi, è nel documentario «Tasse al 72%: la storia delle tasse in Italia dal 1864 al 2026», sul canale.",
        "Ti ricordi la tua prima dichiarazione dei redditi? Di che anno era? Scrivilo nei commenti.",
        "Fonti: Ufficio parlamentare di bilancio, audizione sulla riforma dell'Irpef del 2 febbraio 2021; dati del Dipartimento delle Finanze riportati da M. Baldini (Il Foglio, 6 maggio 2023). Video a scopo informativo ed educativo.",
        "Voce e grafiche realizzate con strumenti di intelligenza artificiale.",
        "#irpef #tasse #storiadeisoldi",
    ],
)
