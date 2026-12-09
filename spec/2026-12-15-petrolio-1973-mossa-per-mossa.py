# Mossa per mossa 02: lo shock del petrolio del 1973. Uscita martedì 15/12/2026 alle 18:00.
# Fonti principali (due concordi per ogni cifra):
# - Federal Reserve History, "Oil Shock of 1973-74" (2,90 -> 11,65 $); US State Dept, Office of the Historian (embargo, prezzo quadruplicato)
# - CSIS "Arab oil embargo 40 years later" e Larousse, Journal de l'année 1974 (rialzo del 70% del 16/10/1973)
# - Comunicato OPEC di Teheran 23/12/1973 (MOFA Giappone, Bluebook 1974): 11,651 $ dal 1/1/1974
# - D.L. 23 novembre 1973 n. 741 (G.U. n. 304 del 26/11/1973), convertito L. 842/1973; bollettino Camera 6/12/1973
# - Il Post (17/3/2022), Sky TG24 (4/9/2022), ACI L'Automobile, SicurAuto: misure di austerità, limiti, orari, prima domenica a piedi 2/12/1973
# - Super a 200 lire: Il Post; l'Unità 21/2/1974
# - Inflazione Italia 1973 10,8%, 1974 19,2%: indice NIC (rivaluta.it) e Banca Mondiale (FRED)
# - Deposito previo del 50% sulle importazioni (maggio 1974): BRI Relazione annuale 1974; Federal Reserve, memo FOMC 17/6/1974
# Esempio calcolato
assert round(11.65 / 2.90, 2) == 4.02          # prezzo quadruplicato
assert round(19.2 / 10.8, 2) == 1.78           # inflazione quasi raddoppiata
assert 1_000_000 // 100_000 == 10              # multa massima dieci volte la minima
RATE = "-4%"
VOICE = "it-IT-ElsaNeural"
TIMELINE = (1960, 2026)
EVAL = ("ITALIA", "OPEC")
TITLE = "Lo shock del petrolio del 1973, mossa per mossa"
CHAPTERS = {0: "", 1: "Mossa 1 · Il prezzo +70%", 2: "Mossa 2 · Il taglio e l'embargo",
            3: "Mossa 3 · L'austerità", 4: "Mossa 4 · Le domeniche a piedi",
            5: "Mossa 5 · Teheran: 11,65 dollari", 6: "Mossa 6 · La fine dell'embargo",
            7: "Mossa 7 · Il deposito sulle importazioni", 8: "Il risultato", 9: "La pagella"}
COVER = dict(line1="Petrolio 1973", big="DA 3 A 11,65 $", pill="Mossa per mossa",
             sub="L'Italia contro l'OPEC: chi ha vinto la partita?", icon="car")
SCENES = [
# --- gancio
dict(chunk=0, year=1973, icon="chart", barra=0, big="DA 3 A 11,65 $", sub1="Il prezzo di un barile di petrolio",
     sub2="Ottobre 1973 contro gennaio 1974", src="Fonte: Federal Reserve History; comunicato OPEC del 23 dicembre 1973",
     text="Ottobre millenovecentosettantatré. Un barile di petrolio costa circa tre dollari. "
          "A gennaio del settantaquattro ne costa undici e sessantacinque. Quattro volte tanto, in meno di tre mesi. "
          "In Italia si va a piedi la domenica, i negozi chiudono presto e la televisione si spegne prima. Chi ha vinto questa partita, i paesi del petrolio o l'Italia?"),
dict(chunk=0, year=1973, icon="scale", barra=0, big="La partita", sub1="Sette mosse, un voto per ciascuna",
     sub2="Il voto è un giudizio del canale", src="",
     text="La rivediamo mossa per mossa, come una partita a scacchi. Per ogni decisione diamo un voto. "
          "È il nostro voto, e lo giustifichiamo sempre con una cifra. "
          "A destra c'è la barra: in basso l'Italia, in alto l'OPEC, i paesi che esportano petrolio. Si parte da zero."),
dict(chunk=0, year=1973, icon="factory", barra=0, big="I due lati", sub1="Chi vende petrolio e chi non può farne a meno",
     sub2="L'Italia lo compra quasi tutto all'estero", src="",
     text="Da una parte ci sono i paesi produttori, che per anni hanno venduto il greggio a prezzi decisi in gran parte dalle grandi compagnie. "
          "Dall'altra c'è l'Italia del dopo boom: fabbriche, autostrade, milioni di automobili. "
          "E quasi tutto il petrolio arriva dall'estero, via nave. A inizio ottobre scoppia una guerra in Medio Oriente. "
          "I produttori arabi capiscono che il petrolio è un'arma."),
# --- mossa 1
dict(chunk=1, year=1973, card=True, barra=0, big="Mossa 1", sub1="Il prezzo +70%", sub2="16 ottobre 1973",
     text="Mossa uno. Il prezzo lo decidiamo noi."),
dict(chunk=1, year=1973, barra=-2, mossa=dict(n=1, chi="OPEC", voto="OTTIMA"),
     big="+70%", sub1="Il prezzo del greggio, deciso in un giorno", sub2="Riunione dei paesi del Golfo in Kuwait",
     src="Fonte: CSIS; Larousse, Journal de l'année 1974",
     text="Il sedici ottobre i paesi del Golfo si riuniscono in Kuwait. Senza trattare con le compagnie, alzano il prezzo del greggio del settanta per cento. "
          "Il barile passa oltre i cinque dollari. È la prima volta che i produttori fissano il prezzo da soli. "
          "Fino a quel giorno il listino si trattava con le grandi compagnie petrolifere, e i produttori incassavano la loro parte. "
          "Da quel giorno il listino lo scrivono loro. "
          "Voto: ottima. Più settanta per cento con una riunione."),
# --- mossa 2
dict(chunk=2, year=1973, card=True, barra=-2, big="Mossa 2", sub1="Il taglio e l'embargo", sub2="Ottobre 1973",
     text="Mossa due. Chiudere il rubinetto."),
dict(chunk=2, year=1973, barra=-4, mossa=dict(n=2, chi="Paesi arabi", voto="OTTIMA"),
     big="−5%", sub1="Il taglio della produzione deciso il 17 ottobre", sub2="Poi l'embargo contro Stati Uniti e Paesi Bassi",
     src="Fonte: CSIS; Federal Reserve History; US State Department",
     text="Il giorno dopo i paesi arabi produttori fanno la seconda mossa. Tagliano l'estrazione del cinque per cento, "
          "e poi bloccano le vendite agli Stati Uniti e ai Paesi Bassi. "
          "Il messaggio arriva a tutta l'Europa: chi non si allinea può restare a secco. "
          "Voto: ottima. Un taglio piccolo, solo il cinque per cento, ma basta la paura a far salire i prezzi."),
# --- mossa 3
dict(chunk=3, year=1973, card=True, barra=-4, big="Mossa 3", sub1="L'austerità", sub2="Notte tra il 22 e il 23 novembre 1973",
     text="Mossa tre. L'austerità."),
dict(chunk=3, year=1973, barra=-3, mossa=dict(n=3, chi="Governo italiano", voto="BUONA"),
     big="50 · 100 · 120", sub1="I nuovi limiti di velocità in km/h", sub2="Città, strade, autostrade",
     src="Fonte: Il Post; SicurAuto; Sky TG24",
     text="In Italia il governo si riunisce nella notte tra il ventidue e il ventitré novembre. Escono misure mai viste. "
          "Limiti di velocità: cinquanta all'ora in città, cento sulle strade, centoventi in autostrada. "
          "Meno velocità, meno benzina bruciata."),
dict(chunk=3, year=1973, barra=-3, icon="tv", big="22:45", sub1="La televisione chiude prima",
     sub2="Negozi entro le 19, uffici pubblici alle 17:30, insegne spente", src="Fonte: Il Post; Sky TG24",
     text="I negozi chiudono entro le diciannove, gli uffici pubblici alle diciassette e trenta. "
          "La televisione finisce le trasmissioni alle ventidue e quarantacinque, e il telegiornale va in onda alle venti. "
          "La super arriva a duecento lire al litro. Voto: buona. È una risposta rapida e visibile, "
          "ma tocca i consumi, non la dipendenza dal petrolio."),
# --- mossa 4
dict(chunk=4, year=1973, card=True, barra=-3, big="Mossa 4", sub1="Le domeniche a piedi", sub2="2 dicembre 1973",
     text="Mossa quattro. Le domeniche a piedi."),
dict(chunk=4, year=1973, barra=-2.5, mossa=dict(n=4, chi="Governo italiano", voto="BUONA"),
     big="1.000.000 LIRE", sub1="La multa massima per chi guida di domenica", sub2="Da 100.000 lire in su · decreto-legge n. 741/1973",
     src="Fonte: decreto-legge 23 novembre 1973, n. 741 (G.U. n. 304); Il Post",
     text="Il decreto-legge numero settecentoquarantuno fissa le multe per chi circola nei giorni festivi: "
          "da centomila lire a un milione. Domenica due dicembre è la prima domenica a piedi. "
          "Le strade si riempiono di biciclette. Voto: buona. "
          "Con una multa fino a un milione di lire, quasi nessuno rischia."),
dict(chunk=4, year=1973, barra=-2.5, icon="car", big="AUTO FERME", sub1="Strade vuote, biciclette al posto delle auto",
     sub2="Un ricordo per chi c'era", src="",
     text="Per chi c'era, è un ricordo che non si dimentica: le strade vuote, le famiglie in bicicletta, il silenzio in città. "
          "Ma attenzione. Risparmiare benzina la domenica non cambia il prezzo del petrolio. "
          "E il prezzo lo decide ancora l'altra parte della scacchiera."),
# --- mossa 5
dict(chunk=5, year=1973, card=True, barra=-2.5, big="Mossa 5", sub1="Teheran: 11,65 dollari", sub2="23 dicembre 1973",
     text="Mossa cinque. Il colpo di Teheran."),
dict(chunk=5, year=1974, barra=-7, mossa=dict(n=5, chi="OPEC", voto="GENIALE"),
     big="11,65 $", sub1="Il nuovo prezzo di riferimento del barile", sub2="In vigore dal 1° gennaio 1974",
     src="Fonte: comunicato OPEC di Teheran; Federal Reserve History",
     text="Il ventitré dicembre, a Teheran, l'OPEC fissa il nuovo prezzo di riferimento: undici dollari e sessantacinque al barile, "
          "dal primo gennaio millenovecentosettantaquattro. A inizio ottobre era circa tre dollari. "
          "Voto: geniale. In meno di tre mesi il prezzo è quattro volte tanto."),
dict(chunk=5, year=1974, barra=-7, icon="chart", big="×4", sub1="Il prezzo del petrolio in meno di tre mesi",
     sub2="Da 2,90 a 11,65 dollari · Esempio calcolato", src="Fonte: Federal Reserve History",
     text="Per un paese come l'Italia vuol dire una cosa sola: ogni nave di greggio costa quattro volte tanto. "
          "E il conto si paga in dollari, che bisogna comprare vendendo lire. "
          "Più lire escono dal paese, più la lira si indebolisce, e più costa il dollaro con cui si paga il petrolio. "
          "È un circolo vizioso, e la barra scende verso l'OPEC come non era mai successo."),
# --- mossa 6
dict(chunk=6, year=1974, card=True, barra=-7, big="Mossa 6", sub1="La fine dell'embargo", sub2="Marzo 1974",
     text="Mossa sei. Togliere l'embargo, tenere il prezzo."),
dict(chunk=6, year=1974, barra=-7.5, mossa=dict(n=6, chi="Paesi arabi", voto="OTTIMA"),
     big="MARZO 1974", sub1="Finisce l'embargo, il prezzo resta alto", sub2="Il petrolio non torna a 3 dollari",
     src="Fonte: Federal Reserve History; US State Department",
     text="A marzo del settantaquattro i paesi arabi tolgono l'embargo. Sembra una concessione. "
          "Ma il prezzo non torna indietro: resta intorno agli undici dollari. "
          "Voto: ottima. Rinunciano all'arma che fa notizia e tengono quella che fa cassa."),
# --- mossa 7
dict(chunk=7, year=1974, card=True, barra=-7.5, big="Mossa 7", sub1="Il deposito sulle importazioni", sub2="Maggio 1974",
     text="Mossa sette. Il freno alle importazioni."),
dict(chunk=7, year=1974, barra=-7, mossa=dict(n=7, chi="Governo italiano", voto="IMPRECISIONE"),
     big="50%", sub1="Il deposito obbligatorio per chi importa", sub2="Per sei mesi, senza interessi",
     src="Fonte: BRI, Relazione annuale 1974; Federal Reserve, memo FOMC giugno 1974",
     text="Con i conti con l'estero in rosso, a inizio maggio l'Italia prova a frenare gli acquisti all'estero. "
          "Chi importa deve lasciare in deposito il cinquanta per cento del valore della merce, per sei mesi e senza interessi. "
          "Frena le importazioni, ma toglie soldi alle imprese. Voto: imprecisione. "
          "I prezzi intanto continuano a correre."),
# --- risultato
dict(chunk=8, year=1974, card=True, barra=-7, big="Il risultato", sub1="Chi ha vinto la partita?", sub2="1973 - 1974",
     text="E allora, chi ha vinto?"),
dict(chunk=8, year=1974, barra=-7, icon="percent", big="DA 10,8% A 19%", sub1="L'inflazione in Italia",
     sub2="1973 contro 1974", src="Fonte: Istat, indice NIC; Banca Mondiale",
     text="La partita la vince l'OPEC, e con largo margine. In Italia l'inflazione passa dal dieci virgola otto per cento del settantatré "
          "a circa il diciannove per cento del settantaquattro. Quasi il doppio. "
          "Vuol dire che in un anno i prezzi salgono di quasi un quinto: lo stipendio vale meno ogni mese che passa."),
dict(chunk=8, year=1974, barra=-7, icon="house", big="LA LEZIONE", sub1="Chi dipende dal petrolio altrui gioca in svantaggio",
     sub2="Gli anni Settanta saranno anni di prezzi alti", src="",
     text="Le domeniche a piedi hanno insegnato a risparmiare. Ma non potevano vincere una partita in cui l'avversario "
          "decide il prezzo della cosa che non puoi fare a meno di comprare. "
          "Da allora l'Italia comincia a pensare al risparmio energetico, al metano, a dipendere meno da una sola fonte."),
# --- pagella
dict(chunk=9, year=1974, card=True, barra=-7, big="La pagella", sub1="Sette mosse, sette voti", sub2="Il nostro giudizio",
     text="La pagella."),
dict(chunk=9, year=1974, barra=-7, icon="doc:PAGELLA", big="4 A 0", sub1="Le mosse dell'OPEC: nessuna sbagliata",
     sub2="Ottima, ottima, geniale, ottima", src="",
     text="L'OPEC ha giocato quattro mosse: ottima, ottima, geniale, ottima. Nessun errore. "
          "L'Italia ne ha giocate tre: buona l'austerità, buona la domenica a piedi, imprecisione il deposito sulle importazioni. "
          "Ha difeso bene, ma non ha mai attaccato."),
dict(chunk=9, year=1974, barra=-7, icon="people", big="E tu?", sub1="Dove eri la prima domenica a piedi?",
     sub2="Scrivilo nei commenti", src="",
     text="Ora tocca a te. Che voto daresti alla mossa quattro, le domeniche a piedi? "
          "E se c'eri, il due dicembre millenovecentosettantatré, dove sei andato a piedi o in bicicletta? Scrivilo nei commenti."),
]
