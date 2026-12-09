# Mossa per mossa 01: la lira contro i mercati nel 1992. Uscita venerdì 11/12/2026 alle 20:30.
# Fonti principali (due concordi per ogni cifra):
# - Banca d'Italia, Bollettino economico n. 19 (ottobre 1992) e n. 20 (febbraio 1993); n. 28 (febbraio 1997)
# - Gazzetta Ufficiale: D.L. 11 luglio 1992 n. 333 (L. 359/1992); Corte costituzionale sent. 73/1996
# - Protocollo Governo-parti sociali 31/7/1992 (testo su uniba.it e cisl.it)
# - Camera dei deputati, seduta del 15/9/1992; archivio l'Unità 17/7/1992, 8/9/1992, 25/11/1996
# - Moneta e Credito (sterlina fuori il 16/9, lira il 17/9); Banca d'Italia, "Storia - Europa" (lira -20% circa)
# Esempio calcolato
assert round((990 / 765.4 - 1) * 100) == 29          # quasi il 30% di lire in più per un marco
assert round(5300 / 93000 * 100, 1) == 5.7           # il prelievo vale meno del 6% della manovra da 93.000 miliardi
assert 10_000_000 * 6 // 1000 == 60_000
assert round(15 - 13.75, 2) == 1.25 and round(15 - 13.25, 2) == 1.75
RATE = "-4%"
VOICE = "it-IT-ElsaNeural"
TIMELINE = (1985, 2026)
EVAL = ("ITALIA", "MERCATI")
TITLE = "La lira contro i mercati nel 1992, mossa per mossa"
CHAPTERS = {0: "", 1: "Mossa 1 · Il tasso al 13,75%", 2: "Mossa 2 · Il prelievo sui conti",
            3: "Mossa 3 · L'addio alla scala mobile", 4: "Mossa 4 · La lira sul fondo",
            5: "Mossa 5 · Il tasso al 15%", 6: "Mossa 6 · La svalutazione del 7%",
            7: "Mossa 7 · Il mercoledì nero", 8: "Mossa 8 · La manovra da 93.000 miliardi",
            9: "Il risultato", 10: "La pagella"}
COVER = dict(line1="Lira 1992", big="DA 765 A 990", pill="Mossa per mossa",
             sub="L'Italia contro i mercati: chi ha vinto la partita?", icon="coin:765")
SCENES = [
# --- gancio
dict(chunk=0, year=1992, icon="coin:765", barra=0, big="DA 765 A 990", sub1="Lire per un marco tedesco",
     sub2="Settembre 1992 contro novembre 1996", src="Fonte: Banca d'Italia, Bollettini economici 19 e 28",
     text="Settembre millenovecentonovantadue. Per comprare un marco tedesco servono settecentosessantacinque lire. "
          "Quattro anni dopo ne servono novecentonovanta. Quasi il trenta per cento in più. "
          "In mezzo c'è una partita durissima: l'Italia contro i mercati. Chi l'ha vinta?"),
dict(chunk=0, year=1992, icon="scale", barra=0, big="La partita", sub1="Otto mosse, un voto per ciascuna",
     sub2="Il voto è un giudizio del canale", src="",
     text="Oggi la rivediamo mossa per mossa, come una partita a scacchi. "
          "Per ogni decisione diamo un voto: è il nostro voto, e lo giustifichiamo sempre con una cifra. "
          "A destra c'è la barra: in basso l'Italia, in alto i mercati. Si parte da zero."),
dict(chunk=0, year=1992, icon="bank", barra=0, big="SME", sub1="La lira legata alle altre monete europee",
     sub2="Una banda stretta intorno al marco", src="Fonte: Banca d'Italia",
     text="La scacchiera è lo SME, il sistema monetario europeo. La lira è legata al marco e alle altre monete. "
          "Può oscillare solo dentro una banda stretta. Se scende troppo, la Banca d'Italia deve difenderla, "
          "comprando lire e vendendo riserve. Chi scommette contro la lira lo sa, e aspetta."),
dict(chunk=0, year=1992, icon="magnifier", barra=0, big="Perché la lira?", sub1="Conti pubblici fragili, prezzi che corrono",
     sub2="Il punto debole della squadra italiana", src="",
     text="Perché proprio la lira? Perché l'Italia ha conti pubblici fragili e prezzi che salgono più in fretta che in Germania. "
          "Chi tiene lire teme che domani valgano meno. E chi scommette contro una moneta guadagna proprio quando quella moneta cade. "
          "È qui che comincia la partita."),
# --- mossa 1
dict(chunk=1, year=1992, card=True, barra=0, big="Mossa 1", sub1="Il tasso al 13,75%", sub2="Luglio 1992",
     text="Mossa uno. Il costo del denaro."),
dict(chunk=1, year=1992, barra=1, mossa=dict(n=1, chi="Banca d'Italia", voto="BUONA"),
     big="13,75%", sub1="Il tasso di sconto il 16 luglio", sub2="Dal 12% al 13% a inizio luglio, poi su ancora",
     src="Fonte: Banca d'Italia, Bollettino economico n. 19",
     text="A inizio luglio la Banca d'Italia porta il tasso di sconto dal dodici al tredici per cento. "
          "A metà luglio, con i tassi tedeschi in salita, Roma risponde subito: il sedici luglio, tredici virgola settantacinque. "
          "È la difesa da manuale: rendere la lira più conveniente da tenere. Voto: buona. "
          "Tre quarti di punto in un giorno, senza esitare. La barra si sposta di poco verso l'Italia."),
# --- mossa 2
dict(chunk=2, year=1992, card=True, barra=1, big="Mossa 2", sub1="Il prelievo sui conti", sub2="La notte del 9 luglio 1992",
     text="Mossa due. Il prelievo sui conti."),
dict(chunk=2, year=1992, barra=-1, mossa=dict(n=2, chi="Governo", voto="IMPRECISIONE"),
     big="6 PER MILLE", sub1="Su tutti i depositi bancari e postali", sub2="Saldi al 9 luglio 1992, decreto-legge n. 333",
     src="Fonte: Gazzetta Ufficiale; Corte costituzionale, sentenza 73/1996",
     text="L'undici luglio esce il decreto-legge numero trecentotrentatré. Dentro c'è una misura che gli italiani ricordano ancora: "
          "un prelievo del sei per mille su tutti i depositi in banca e alla posta, calcolato sui saldi del nove luglio. "
          "Su dieci milioni di lire, sono sessantamila lire."),
dict(chunk=2, year=1992, barra=-1, icon="piggy", big="5.300 MILIARDI", sub1="Quanto ha reso il prelievo",
     sub2="Meno del 6% della manovra di settembre", src="Fonte: Banca d'Italia, Bollettini 19 e 20 · Esempio calcolato",
     text="Rende circa cinquemilatrecento miliardi di lire. Sembrano tanti, ma sono meno del sei per cento "
          "della manovra che arriverà a settembre. In cambio, i risparmiatori si sentono traditi. "
          "Voto: imprecisione. Pochi soldi, tanta fiducia persa. La barra torna verso i mercati."),
# --- mossa 3
dict(chunk=3, year=1992, card=True, barra=-1, big="Mossa 3", sub1="L'addio alla scala mobile", sub2="31 luglio 1992",
     text="Mossa tre. L'addio alla scala mobile."),
dict(chunk=3, year=1992, barra=2, mossa=dict(n=3, chi="Governo e sindacati", voto="OTTIMA"),
     big="20.000 LIRE", sub1="Al mese, per 13 mensilità, dal gennaio 1993", sub2="Al posto dell'aumento automatico dei salari",
     src="Fonte: Protocollo del 31 luglio 1992; Banca d'Italia, Bollettino n. 19",
     text="Il trentuno luglio governo, sindacati e imprese firmano un protocollo. Prende atto che la scala mobile, "
          "l'aumento automatico dei salari con i prezzi, è finita. Al suo posto, ventimila lire al mese per tredici mensilità, "
          "dal gennaio novantatré. È una mossa che toglie benzina all'inflazione. Voto: ottima. "
          "Per la prima volta l'Italia gioca d'anticipo."),
# --- mossa 4
dict(chunk=4, year=1992, card=True, barra=2, big="Mossa 4", sub1="La lira sul fondo", sub2="Agosto - settembre 1992",
     text="Mossa quattro. La lira sul fondo."),
dict(chunk=4, year=1992, barra=-3, mossa=dict(n=4, chi="Speculatori", voto="OTTIMA"),
     big="765 LIRE", sub1="Per un marco: il limite più basso della banda", sub2="L'8 settembre la lira scende sotto la soglia",
     src="Fonte: Banca d'Italia, Bollettino n. 19; l'Unità, 8 settembre 1992",
     text="Ad agosto chi scommette contro la lira non molla. La moneta resta schiacciata sul fondo della banda, "
          "a circa settecentosessantacinque lire per un marco. L'otto settembre scivola persino sotto la soglia. "
          "Ogni giorno la Banca d'Italia brucia riserve per tenerla su. Voto: ottima, per i mercati. "
          "Hanno trovato il punto debole e ci premono sopra."),
dict(chunk=4, year=1992, barra=-3, icon="bank", big="RISERVE", sub1="Decine di migliaia di miliardi spesi per difendere la lira",
     sub2="Tra giugno e settembre 1992", src="Fonte: Banca d'Italia, Bollettini economici 19 e 20",
     text="Quante? Decine di migliaia di miliardi di lire tra giugno e settembre. "
          "Il gioco è semplice e crudele: gli speculatori vendono lire, la Banca d'Italia le compra con i suoi marchi e i suoi dollari. "
          "Ma le riserve di una banca centrale finiscono. La voglia di vendere dei mercati, no."),
# --- mossa 5
dict(chunk=5, year=1992, card=True, barra=-3, big="Mossa 5", sub1="Il tasso al 15%", sub2="4 settembre 1992",
     text="Mossa cinque. Il tasso al quindici per cento."),
dict(chunk=5, year=1992, barra=-5, mossa=dict(n=5, chi="Banca d'Italia", voto="ERRORE"),
     big="15%", sub1="Il tasso di sconto: un punto e tre quarti in più", sub2="I tassi tra le banche oltre il 20%",
     src="Fonte: Banca d'Italia, Bollettino n. 19; l'Unità, 8 settembre 1992",
     text="Il quattro settembre la Banca d'Italia alza il tasso di sconto al quindici per cento, un punto e tre quarti in un colpo. "
          "Tra le banche il denaro arriva a costare più del venti per cento. Per famiglie e imprese è un salasso. "
          "E non basta: nove giorni dopo la lira verrà svalutata lo stesso. Voto: errore. "
          "Una mossa costosa che compra solo una settimana."),
# --- mossa 6
dict(chunk=6, year=1992, card=True, barra=-5, big="Mossa 6", sub1="La svalutazione del 7%", sub2="13 settembre 1992",
     text="Mossa sei. La svalutazione."),
dict(chunk=6, year=1992, barra=-6, mossa=dict(n=6, chi="Governo e partner SME", voto="IMPRECISIONE"),
     big="−7%", sub1="La lira svalutata dentro lo SME", sub2="Decisa domenica 13, in vigore dal 14 settembre",
     src="Fonte: Banca d'Italia, Bollettino n. 19; Camera dei deputati, seduta del 15 settembre 1992",
     text="Domenica tredici settembre arriva l'accordo europeo: la lira viene svalutata del sette per cento rispetto alle altre monete. "
          "L'idea è sfogare la pressione e restare nella banda. Ma i mercati la leggono come una resa a metà. "
          "Voto: imprecisione. Troppo poco e troppo tardi: regge tre giorni."),
# --- mossa 7
dict(chunk=7, year=1992, card=True, barra=-6, big="Mossa 7", sub1="Il mercoledì nero", sub2="16 e 17 settembre 1992",
     text="Mossa sette. Il mercoledì nero."),
dict(chunk=7, year=1992, barra=-9, mossa=dict(n=7, chi="Speculatori", voto="GENIALE"),
     big="17 SETTEMBRE", sub1="La lira esce dagli accordi di cambio", sub2="Il giorno prima era caduta la sterlina",
     src="Fonte: Banca d'Italia, Bollettino n. 19; Moneta e Credito",
     text="Mercoledì sedici settembre l'attacco si sposta su Londra, e la sterlina esce dallo SME. "
          "Il giorno dopo tocca alla lira: l'Italia sospende la difesa del cambio e lascia fluttuare la moneta. "
          "Voto: geniale, per i mercati. Chi aveva scommesso contro la lira incassa. Il meccanismo è questo: ti fai prestare lire, le cambi subito in marchi. "
          "Quando la lira crolla, con gli stessi marchi ricompri più lire di quelle che devi restituire. La differenza è il guadagno."),
dict(chunk=7, year=1993, barra=-9, icon="chart", big="−20%", sub1="Quanto perde la lira nei mesi dopo",
     sub2="Circa un quinto del valore", src="Fonte: Banca d'Italia, Bollettino n. 20 e sito storico",
     text="Nei mesi successivi la lira perde circa il venti per cento del suo valore. "
          "Tutto quello che compriamo all'estero, dalla benzina alle auto tedesche, costa di più."),
# --- mossa 8
dict(chunk=8, year=1992, card=True, barra=-9, big="Mossa 8", sub1="La manovra da 93.000 miliardi", sub2="17 settembre 1992",
     text="Mossa otto. La contromossa."),
dict(chunk=8, year=1992, barra=-5, mossa=dict(n=8, chi="Governo", voto="OTTIMA"),
     big="93.000 MILIARDI", sub1="La manovra sui conti pubblici per il 1993", sub2="A luglio se ne prevedevano 83.000",
     src="Fonte: Banca d'Italia, Bollettino n. 20; Camera dei deputati, seduta del 15 settembre 1992",
     text="Lo stesso diciassette settembre il Consiglio dei ministri approva una manovra da novantatremila miliardi di lire per il millenovecentonovantatré. "
          "A luglio se ne prevedevano ottantatremila. È una correzione enorme dei conti pubblici. "
          "Voto: ottima. Fa male subito, ma è la mossa che riapre la partita."),
# --- risultato
dict(chunk=9, year=1996, card=True, barra=-5, big="Il risultato", sub1="Chi ha vinto la partita?", sub2="1992 - 1996",
     text="E allora, chi ha vinto?"),
dict(chunk=9, year=1996, barra=-4, icon="coin:990", big="990 LIRE", sub1="Per un marco: il rientro nello SME",
     sub2="25 novembre 1996", src="Fonte: Banca d'Italia, Bollettino n. 28; l'Unità, 25 novembre 1996",
     text="La partita del millenovecentonovantadue la vincono i mercati. La lira resta fuori dagli accordi di cambio per oltre quattro anni. "
          "Il venticinque novembre millenovecentonovantasei rientra nello SME, a novecentonovanta lire per un marco. "
          "Erano settecentosessantacinque. L'Italia si salva e prende la strada dell'euro, ma a un prezzo: "
          "quasi il trenta per cento di lire in più per ogni marco."),
# --- pagella
dict(chunk=10, year=1996, card=True, barra=-4, big="La pagella", sub1="Otto mosse, otto voti", sub2="Il nostro giudizio",
     text="La pagella."),
dict(chunk=10, year=1996, barra=-4, icon="doc:PAGELLA", big="3 su 6", sub1="Le mosse italiane promosse",
     sub2="Buona, ottima, ottima. Più un'imprecisione, un errore, un'altra imprecisione", src="",
     text="L'Italia ha giocato sei mosse. Tre promosse: il tasso a luglio, buona; l'addio alla scala mobile, ottima; la manovra di settembre, ottima. "
          "Tre bocciate: il prelievo sui conti e la svalutazione, imprecisioni; il tasso al quindici per cento, errore. "
          "I mercati hanno giocato due mosse sole, ottima e geniale. E sono bastate."),
dict(chunk=10, year=1996, barra=-4, icon="people", big="E tu?", sub1="Che voto daresti al prelievo del 6 per mille?",
     sub2="Scrivilo nei commenti", src="",
     text="Ora tocca a te. Che voto daresti alla mossa due, il prelievo del sei per mille sui conti? "
          "E se nel novantadue avevi un conto in banca, ti ricordi quanto ti hanno tolto? Scrivilo nei commenti."),
]
