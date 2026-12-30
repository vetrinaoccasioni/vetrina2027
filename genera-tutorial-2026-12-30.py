# -*- coding: utf-8 -*-
import json, html, os, re
BASE = os.path.expanduser("~/workspace/sito-vetrina2027")
REG = os.path.expanduser("~/workspace/goals/promozione-sito-vetrina-e-social-a-termini-imerese/hidden_files/tutorial-pubblicati.json")
DATA = "2026-12-30"
SITO = "vetrina2027.it"

# biglietto: solo il box visivo (stili/script inclusi una volta, alla prima occorrenza)
snip = open(os.path.expanduser("~/workspace/blocco-biglietto/blocco-biglietto-completo.html"), encoding="utf-8").read()
box_start = snip.index('<div class="gbv-box">')
box_end = snip.index('<!-- BANNER BANCHE')
BIGLIETTO_FULL = snip[:box_end]  # style + box + script galleria/popup
BIGLIETTO_BOX = snip[box_start:box_end]  # solo box, per la seconda occorrenza

def fig(kw, lock, alt, cap):
    return (f'<figure style="margin:22px auto;text-align:center"><img src="https://loremflickr.com/900/500/{kw}?lock={lock}" '
            f'alt="{html.escape(alt)}" loading="lazy" style="max-width:100%;border-radius:14px;box-shadow:0 6px 22px rgba(59,42,109,.12)">'
            f'<figcaption style="font-size:.9rem;color:#6a6478;margin-top:8px">{html.escape(cap)}</figcaption></figure>')

T = []
# (titolo, file, chip, desc, kw, intro, serve[], steps[(h,p,[li])], errori[], faq[(q,a)], galleria[(kw,cap)])
T.append((
"Come faccio per presentare i miei prodotti online",
"tutorial-presentare-prodotti-online.html","Vetrina",
"Tutorial passo passo: come presentare i tuoi prodotti online con foto chiare, descrizioni complete e prezzi visibili, per trasformare le visite in richieste e ordini.",
"shop,products",
"Presentare bene i prodotti online significa far capire in pochi secondi cosa vendi, quanto costa e perché conviene sceglierlo. Alla fine di questo tutorial avrai una scheda prodotto completa e ordinata, pronta da pubblicare sulla tua vetrina e da condividere sui social.",
["I prodotti o i servizi da presentare, uno alla volta","Foto nitide di ogni prodotto (le fai con il telefono, vedi il tutorial dedicato)","Prezzi aggiornati e, se ci sono, varianti come taglie, colori o formati","Un quaderno o un foglio dove segnare le caratteristiche di ogni prodotto"],
[("Scegli un prodotto alla volta e raccogli le informazioni","Non partire da tutto il magazzino: prendi un solo prodotto e scrivi su un foglio nome, prezzo, misure o taglie, materiali, colori disponibili e tempi di consegna o preparazione. Questo foglio è la base della scheda: se manca un'informazione qui, mancherà anche online.",["Nome breve e chiaro, uguale a quello che usi in negozio","Prezzo finale, con eventuali spese di spedizione indicate a parte","Disponibilità reale: se è su ordinazione, scrivilo"]),
("Prepara le foto prima del testo","Le foto sono la prima cosa che il cliente guarda. Scattane almeno tre: il prodotto intero, un dettaglio ravvicinato e il prodotto «in uso» o indossato. Luce naturale, sfondo pulito, niente flash diretto.",[]),
("Scrivi il titolo della scheda","Il titolo deve dire cos'è il prodotto e per chi è: «Maglione in lana merino — taglie S-XXL» funziona meglio di un generico «Maglione bello». Evita titoli tutti in maiuscolo e pieni di punti esclamativi.",[]),
("Compila la descrizione con le risposte alle domande dei clienti","Scrivi prima i vantaggi pratici (a cosa serve, che problema risolve), poi le caratteristiche tecniche in elenco. Chiudi con disponibilità e come ordinare. Nel tutorial «Come scrivere la descrizione di un prodotto che vende» trovi la struttura completa.",[]),
("Pubblica e controlla la scheda dal telefono","Pubblica la scheda e aprila dal tuo telefono come farebbe un cliente: foto si vedono bene? Il prezzo si trova subito? Il pulsante per contattarti funziona? Correggi subito ciò che non torna, poi condividi il link sui tuoi canali.",[])],
["Presentare dieci prodotti in una sola foto di gruppo: nessuno capisce cosa vendi né quanto costa il singolo articolo.","Nascondere il prezzo «per non spaventare»: chi non vede il prezzo, di solito, non chiede e passa oltre.","Usare foto prese da internet di prodotti simili ma non identici: il cliente si sente ingannato quando riceve altro.","Dimenticare taglie, misure e materiali: sono le prime domande che arrivano e rallentano ogni vendita."],
[("Devo presentare tutti i prodotti che ho?","No: parti dai 10-20 prodotti che vendi di più o che hanno il margine migliore. Una vetrina ordinata con pochi prodotti curati vende più di un elenco infinito e confuso."),
("Quanto tempo serve per una scheda fatta bene?","La prima richiede circa 20 minuti; quando hai il tuo schema (foto, titolo, descrizione, prezzo) le successive si fanno in 5-10 minuti ciascuna."),
("Posso aggiornare prezzo e disponibilità dopo?","Sì, ed è importante farlo: una scheda con prezzo vecchio o prodotto esaurito fa perdere fiducia. Dedica mezz'ora a settimana alla revisione delle schede.")],
[("shop,shelf","I prodotti in ordine sugli scaffali: parti dai più venduti."),("smartphone,product","La scheda vista dal telefono del cliente: foto e prezzo subito visibili."),("packaging,box","Anche la confezione fa parte della presentazione del prodotto.")]))
T.append((
"Come si fotografa un prodotto con il telefono",
"tutorial-fotografare-prodotto-telefono.html","Foto",
"Tutorial passo passo: come fotografare un prodotto con il telefono e ottenere foto chiare e luminose da vetrina, senza attrezzatura costosa.",
"product,photography,smartphone",
"Non serve una macchina fotografica professionale per presentare bene i tuoi prodotti: con il telefono che hai in tasca, la luce giusta e qualche accorgimento ottieni foto chiare che fanno vendere. Alla fine del tutorial avrai il tuo piccolo metodo ripetibile per ogni prodotto.",
["Il telefono con la fotocamera pulita e la batteria carica","Un tavolo vicino a una finestra o un balcone per la luce naturale","Un cartoncino bianco o un lenzuolo chiaro per lo sfondo","Un panno in microfibra per pulire la lente"],
[("Pulisci la lente e prepara lo sfondo","La lente del telefono è quasi sempre sporca di impronte: puliscila con il panno prima di iniziare, la differenza è enorme. Appoggia il prodotto su un fondo uniforme (cartoncino bianco, legno chiaro, un lenzuolo stirato) lontano da oggetti che distraggono.",[]),
("Usa la luce naturale, mai il flash","Metti il tavolo di lato rispetto alla finestra, così la luce arriva morbida e laterale. Fotografa nelle ore centrali della mattina o nel pomeriggio. Il flash del telefono appiattisce i colori e crea riflessi: tienilo spento.",["Se la luce è troppo forte, interponi una tenda leggera o un foglio di carta forno sulla finestra","Evita le lampade gialle di casa: alterano i colori del prodotto"]),
("Inquadra dritto e riempi la foto","Tieni il telefono parallelo al prodotto, attiva la griglia nelle impostazioni della fotocamera e metti il prodotto al centro occupando quasi tutta l'inquadratura. Lascia solo un piccolo margine intorno: il cliente deve vedere il prodotto grande, non la stanza.",[]),
("Scatta le tre foto che servono sempre","Per ogni prodotto scatta: 1) la foto intera, 2) un dettaglio ravvicinato (materiale, cucitura, etichetta, finitura), 3) il prodotto in mano o in uso, per far capire le dimensioni reali. Scatta più prove e tieni le migliori.",[]),
("Ritocca poco e pubblica","Con l'editor del telefono alza leggermente luminosità e contrasto e raddrizza l'orizzonte. Niente filtri pesanti: i colori devono restare quelli veri del prodotto. Salva le foto in una cartella dedicata, con il nome del prodotto.",[])],
["Fotografare con il flash in un ambiente buio: foto gialle, riflessi e colori falsati.","Usare lo zoom digitale: sgrana l'immagine. Avvicinati tu con i piedi, non con lo zoom.","Sfondo pieno di oggetti, prese elettriche e ombre di persone: distrae e sembra trascurato.","Applicare filtri «artistici»: il cliente compra il colore che vede, se è diverso chiede il reso."],
[("Il mio telefono è vecchio: le foto verranno male?","No, se c'è buona luce. La luce naturale e la lente pulita contano molto più del modello del telefono."),
("Serve un cavalletto?","Non è obbligatorio, ma un piccolo cavalletto da tavolo (pochi euro) aiuta a tenere le foto dritte e uguali per tutti i prodotti."),
("Quante foto servono per ogni prodotto?","Tre sono il minimo utile: intero, dettaglio e dimensioni/in uso. Per i prodotti più importanti puoi arrivare a cinque.")],
[("window,light","La luce laterale della finestra è la migliore alleata delle foto prodotto."),("camera,detail","Il dettaglio ravvicinato mostra materiali e finiture che fanno la differenza."),("handmade,craft","Il prodotto in mano fa capire subito le dimensioni reali.")]))
T.append((
"Come faccio per scrivere la descrizione di un prodotto che vende",
"tutorial-descrizione-prodotto-che-vende.html","Vetrina",
"Tutorial passo passo: come scrivere la descrizione di un prodotto che vende, con struttura semplice, vantaggi chiari e le risposte alle domande dei clienti.",
"writing,notebook,pen",
"Una buona descrizione non è un testo poetico: è la risposta anticipata a tutte le domande che il cliente ti farebbe in negozio. Con la struttura di questo tutorial scriverai descrizioni chiare in pochi minuti, uguali per stile e complete per ogni prodotto.",
["Le informazioni del prodotto: misure, materiali, colori, prezzo","L'elenco delle domande che i clienti ti fanno più spesso su quel prodotto","Una foto del prodotto davanti a te mentre scrivi: aiuta a non dimenticare nulla"],
[("Parti dal vantaggio principale","La prima riga deve dire a cosa serve e per chi è: «Borsa in vera pelle che contiene PC da 14 pollici e documenti A4: per chi lavora e si sposta tutto il giorno». Prima il beneficio, dopo le caratteristiche.",[]),
("Rispondi alle cinque domande fondamentali","In ordine: cos'è, di che materiale è fatto, quanto misura (o che taglie ci sono), come si usa o si mantiene, quanto tempo serve per averlo. Se una risposta manca, il cliente o chiede (e aspetti) o rinuncia.",["Cos'è e a cosa serve","Materiali e colori disponibili","Misure, taglie o capacità","Cura e manutenzione","Tempi e modo di consegna o ritiro"]),
("Usa frasi corte e parole dei clienti","Scrivi come parli in negozio: frasi brevi, niente paroloni. Se i clienti dicono «non si stropiccia», scrivi «non si stropiccia» invece di «tessuto antipiega ad alte prestazioni».",["Una idea per frase","Elenchi puntati per le caratteristiche tecniche","Niente maiuscole intere né punti esclamativi a raffica"]),
("Chiudi con prezzo e azione chiara","La descrizione finisce con prezzo (o fascia di prezzo), disponibilità e cosa deve fare il cliente: «Scrivici su WhatsApp con la taglia che ti serve». Senza invito all'azione, molti leggono e passano oltre.",[]),
("Rileggi a voce alta e taglia","Leggi la descrizione a voce alta: dove inciampi, il testo è contorto. Taglia gli aggettivi vuoti («bellissimo», «fantastico») e lascia fatti e numeri, che convincono di più.",[])],
["Copiare la descrizione del fornitore: è uguale a quella di tutti i concorrenti e spesso piena di termini tecnici incomprensibili.","Scrivere solo le caratteristiche senza dire a cosa servono: al cliente interessa il risultato, non la scheda tecnica.","Dimenticare misure e materiali: sono la prima causa di messaggi di richiesta e di resi.","Promettere più del vero («indistruttibile», «per sempre»): crea aspettative che tornano indietro come recensioni negative."],
[("Quanto deve essere lunga una descrizione?","Tra 80 e 150 parole per i prodotti comuni: abbastanza per rispondere alle domande, corta da leggere tutta sul telefono."),
("Devo scrivere una descrizione diversa per ogni prodotto?","Sì, ma con lo stesso schema: vantaggio, cinque risposte, prezzo e azione. Lo schema è fisso, il contenuto cambia."),
("Posso usare le descrizioni anche sui social?","Sì: la stessa descrizione, accorciata, diventa il testo del post. Parti dalla riga del vantaggio e dal prezzo, il resto va nel primo commento o nella scheda collegata.")],
[("notebook,writing","Appunta le domande dei clienti: sono la scaletta della descrizione."),("leather,bag","Prima il vantaggio pratico, poi materiali e misure."),("smartphone,shopping","La descrizione si legge soprattutto dal telefono: frasi corte e chiare.")]))
T.append((
"Come si crea un catalogo semplice da condividere",
"tutorial-catalogo-semplice-da-condividere.html","Strumenti",
"Tutorial passo passo: come creare un catalogo semplice dei tuoi prodotti in PDF o in una pagina online, da condividere su WhatsApp e sui social in un tocco.",
"catalog,brochure,documents",
"Un catalogo semplice è un unico documento (o una pagina) con foto, nome e prezzo dei tuoi prodotti, da inviare in chat quando un cliente chiede «cosa avete?». In questo tutorial lo costruisci con strumenti gratuiti e lo tieni aggiornato senza rifarlo ogni volta.",
["Le foto dei prodotti già pronte (tre per prodotto bastano, anche una sola per il catalogo)","L'elenco con nomi e prezzi aggiornati","Un computer o anche solo il telefono: il catalogo si può fare con Canva gratuito o con un documento di testo"],
[("Decidi cosa entra nel catalogo","Un catalogo non è il magazzino intero: scegli i prodotti disponibili e più richiesti, raggruppati per tipo (per esempio «borse», «portafogli», «cinture»). Se un prodotto finisce spesso, segnalalo come «su ordinazione».",["Massimo 20-30 prodotti per un catalogo leggero da inviare in chat","Ordine: prima i più venduti, non l'ordine alfabetico"]),
("Crea il documento con una pagina per gruppo","Con Canva (gratuito) scegli un modello «catalogo» o «brochure»; in alternativa usa un documento Google o Word. Per ogni prodotto: foto grande, nome, due righe di descrizione e prezzo in evidenza. Una sola grafica per tutto il documento: stessi colori e stesso carattere.",[]),
("Aggiungi prima pagina e ultima pagina utili","La prima pagina porta nome dell'attività, cosa vendi e periodo di validità («Prezzi aggiornati a dicembre 2026»). L'ultima pagina spiega come ordinare: pulsante o indicazione per contattarti, tempi e modi di consegna. Nessun contatto scritto in chiaro se lo pubblichi sui tuoi siti: usa i pulsanti e i moduli delle pagine.",[]),
("Esporta in PDF leggero e provalo","Esporta in PDF e controlla il peso: sotto i 5 MB si invia bene su WhatsApp. Aprirlo dal telefono per verificare che foto e prezzi si leggano senza ingrandire troppo. Se è pesante, riduci la risoluzione delle foto e riesporta.",[]),
("Condividi e aggiorna con metodo","Salva il file con nome e data («catalogo-2026-12.pdf») e tieni sempre il file modificabile: quando cambia un prezzo, correggi il documento e riesporta con la nuova data. Invia sempre l'ultima versione e cancella le vecchie dalle chat fissate.",[])],
["Catalogo da 80 pagine pesantissimo: nessuno lo scarica e nessuno lo legge fino in fondo.","Prezzi senza data di aggiornamento: il cliente pretende il prezzo vecchio di mesi.","Foto piccole e prezzi nascosti nel testo: il catalogo deve farsi sfogliare in un minuto.","Creare il PDF e buttare il file modificabile: al primo cambio prezzo devi rifare tutto da zero."],
[("Meglio il PDF o la pagina online?","Il PDF è perfetto da inviare in chat; la pagina online si aggiorna da sola ed è meglio da condividere sui social. Molti fanno entrambi: stessa grafica, due formati."),
("Ogni quanto va aggiornato il catalogo?","A ogni cambio di prezzo o disponibilità dei prodotti principali, e comunque con una revisione completa ogni 2-3 mesi."),
("Posso mettere anche servizi invece di prodotti?","Sì: per i servizi sostituisci la foto del prodotto con la foto del lavoro finito e il prezzo con «a partire da» più cosa è incluso.")],
[("brochure,design","Una grafica sola per tutto il catalogo: colori e carattere costanti."),("pdf,tablet","Il PDF leggero si sfoglia bene anche dal telefono."),("share,smartphone","Il catalogo pronto da inviare in chat con un tocco.")]))
T.append((
"Come faccio per ricevere ordini su WhatsApp",
"tutorial-ricevere-ordini-whatsapp.html","Ordini",
"Tutorial passo passo: come ricevere ordini su WhatsApp in modo ordinato, con catalogo, risposte rapide e conferme chiare, senza perdere nessuna richiesta.",
"whatsapp,chat,smartphone",
"WhatsApp è il bancone digitale di molte piccole attività: i clienti scrivono lì. Il problema non è ricevere i messaggi, è non perderli. In questo tutorial imposti un metodo semplice: catalogo, risposte pronte e conferma d'ordine sempre uguale.",
["WhatsApp Business (gratuito) installato sul numero dell'attività","Le foto e i prezzi dei prodotti, anche nel catalogo dell'app","Un foglio o una nota con le risposte alle domande più frequenti"],
[("Passa a WhatsApp Business e completa il profilo","Scarica WhatsApp Business e registra il numero dell'attività. Completa il profilo: nome, foto, orari, indirizzo e descrizione breve di cosa vendi. È la vetrina che il cliente vede prima di scriverti.",[]),
("Carica il catalogo dentro WhatsApp Business","In WhatsApp Business apri Strumenti per l'attività → Catalogo e aggiungi i prodotti principali con foto, nome, prezzo e breve descrizione. Quando il cliente chiede, gli invii la scheda del prodotto invece di dieci foto sparse.",["Foto principale chiara e prezzo sempre aggiornato","Al massimo i 20-30 prodotti più richiesti"]),
("Prepara le risposte rapide","In Strumenti → Risposte rapide crea i testi che usi sempre: saluto e richiesta informazioni, conferma d'ordine, tempi di consegna, modalità di pagamento. Si richiamano con una parola chiave e ti fanno risparmiare minuti a ogni chat.",[]),
("Usa sempre la stessa conferma d'ordine","Quando l'ordine è deciso, invia un messaggio riepilogo con: prodotti e quantità, prezzo totale, tempi, indirizzo o ritiro, e chiedi «Confermi?». L'ordine è valido solo dopo il sì del cliente: così eviti equivoci e ripensamenti.",["Riepilogo numerato, una riga per prodotto","Totale scritto in cifre, senza abbreviazioni ambigue"]),
("Segna gli ordini fuori dalla chat","La chat scorre e gli ordini si perdono: riporta ogni ordine confermato su un quaderno, un foglio di calcolo o un'app di gestione, con nome cliente, data e stato (da preparare, pronto, consegnato). Dieci secondi adesso salvano telefonate dopo.",[])],
["Gestire gli ordini dalla chat personale mescolata a famiglia e amici: le richieste spariscono tra le notifiche.","Accettare ordini «a voce» senza riepilogo scritto: alla consegna ognuno ricorda una versione diversa.","Rispondere dopo ore senza nemmeno un saluto automatico: imposta il messaggio di benvenuto e, fuori orario, quello di assenza con i tempi di risposta.","Prezzi diversi tra catalogo e chat: aggiorna il catalogo a ogni cambio, è il tuo listino pubblico."],
[("WhatsApp Business è gratuito?","Sì, app e catalogo sono gratuiti. Esistono servizi a pagamento per grandi aziende, ma per una piccola attività la versione gratuita basta e avanza."),
("Posso usare lo stesso numero personale?","Meglio un numero dedicato all'attività: separa lavoro e vita privata e, se un domani cambia chi risponde, l'account resta all'attività."),
("Come evito di rispondere di notte?","Imposta orari di apertura nel profilo e messaggio di assenza fuori orario: il cliente sa quando riceverà risposta e tu non vivi con il telefono in mano.")],
[("chat,smartphone","La chat è il bancone: risposte rapide e tono sempre cordiale."),("checklist,order","Il riepilogo d'ordine con la conferma del cliente evita equivoci."),("delivery,package","Ordine segnato e pronto: dalla chat alla consegna senza intoppi.")]))
T.append((
"Come si fa un preventivo chiaro da mandare al cliente",
"tutorial-preventivo-chiaro-cliente.html","Strumenti",
"Tutorial passo passo: come fare un preventivo chiaro da mandare al cliente, con voci separate, totale, tempi e validità, per evitare discussioni dopo.",
"calculator,paperwork,desk",
"Un preventivo chiaro protegge te e il cliente: dice cosa è incluso, quanto costa in totale e per quanto tempo l'offerta è valida. In questo tutorial costruisci un modello di preventivo riutilizzabile, da compilare in pochi minuti per ogni richiesta.",
["I tuoi prezzi e le voci di costo più comuni del tuo lavoro","Un documento di testo o un foglio di calcolo per creare il modello","I dati della tua attività da mettere in testata"],
[("Metti in testata chi sei e per chi è il preventivo","In alto: nome dell'attività, tuoi riferimenti (tramite i tuoi canali ufficiali), data, numero progressivo del preventivo e nome del cliente. Un preventivo senza data e senza destinatario sembra una bozza e viene trattato come tale.",[]),
("Descrivi il lavoro a voci separate","Una riga per ogni voce: cosa fai, in che quantità, a che prezzo. «Realizzazione sito vetrina — 1 — 99€» è chiaro; «Lavori vari — 300€» no. Le voci separate fanno capire il valore e permettono al cliente di togliere o aggiungere una voce senza rifare tutto.",["Una riga per voce, con quantità e prezzo unitario quando serve","Separa materiali, manodopera e servizi extra"]),
("Scrivi cosa NON è incluso","La riga più importante: «Non inclusi: …». Trasporti, materiali speciali, interventi fuori orario: se non è scritto, il cliente lo dà per incluso. Meglio una riga scomoda prima che una discussione dopo.",[]),
("Aggiungi totale, tempi e validità","Totale in evidenza (specifica se IVA inclusa), tempi di realizzazione o consegna, modalità di pagamento (acconto e saldo) e validità dell'offerta, di solito 15-30 giorni. I prezzi dei materiali cambiano: un preventivo senza scadenza ti lega a prezzi vecchi.",[]),
("Invia in PDF e conserva la copia","Esporta o stampa il preventivo in PDF (dal telefono: Condividi → Stampa → Salva come PDF) e invialo così: il PDF non si modifica per sbaglio. Conserva ogni preventivo inviato in una cartella con nome cliente e data.",[])],
["Preventivo a voce o in un messaggio di chat senza riepilogo: dopo una settimana nessuno ricorda le stesse cifre.","Totale unico senza voci: il cliente non capisce cosa paga e confronta solo il prezzo con i concorrenti.","Dimenticare la validità: materiali e listini cambiano, e il cliente torna dopo sei mesi pretendendo il prezzo vecchio.","Non scrivere cosa non è incluso: è la causa numero uno delle discussioni a lavoro finito."],
[("Il preventivo deve essere gratuito?","Di solito sì per i lavori comuni; per progetti complessi che richiedono sopralluoghi e ore di studio, puoi prevedere un costo di redazione da scalare dal totale se il lavoro si fa."),
("Quanto deve essere valido un preventivo?","15-30 giorni è la prassi per le piccole attività: abbastanza per decidere, non così tanto da restare legato a prezzi superati."),
("Preventivo accettato: serve una conferma scritta?","Sì: basta un «accetto» in risposta all'email o al messaggio con il PDF allegato. Da quel momento il preventivo è il vostro accordo di riferimento.")],
[("paperwork,pen","Voci separate e leggibili: il cliente capisce cosa sta pagando."),("calculator,numbers","Totale in evidenza, con IVA e validità scritte chiaramente."),("folder,archive","Ogni preventivo inviato va conservato in cartella, con nome e data.")]))
T.append((
"Come faccio per tenere in ordine clienti e richieste",
"tutorial-ordine-clienti-richieste.html","Strumenti",
"Tutorial passo passo: come tenere in ordine clienti e richieste con un sistema semplice — rubrica, stati e promemoria — per non perdere nessuna occasione di lavoro.",
"organize,desk,notes",
"Le richieste arrivano da telefono, WhatsApp, email e di persona: senza un sistema, qualcuna si perde e con lei un cliente. In questo tutorial costruisci un metodo leggero — un unico elenco con stati semplici — che richiede pochi minuti al giorno.",
["Un foglio di calcolo gratuito (Google Fogli o Excel) oppure un quaderno dedicato","La rubrica del telefono aggiornata con i clienti","Dieci minuti al giorno fissi per aggiornare l'elenco"],
[("Crea un unico elenco con poche colonne","Le colonne che servono davvero: nome cliente, come ti ha contattato, cosa chiede, data della richiesta, stato, prossima azione e data del promemoria. Se l'elenco ha troppe colonne non lo aggiornerai mai: la semplicità è la regola.",["Nome e recapito (nel rispetto della privacy: solo dati che il cliente ti ha dato per essere ricontattato)","Richiesta in una riga: «preventivo tettoia», «ordine 2 borse nere»","Stato scelto tra pochi: nuovo, in lavorazione, in attesa, concluso"]),
("Aggiorna l'elenco ogni giorno, alla stessa ora","Scegli un momento fisso (fine giornata o prima di aprire) e sposta ogni richiesta allo stato giusto. Le richieste nuove del giorno vanno inserite subito, anche con una riga sola: il dettaglio si aggiunge dopo.",[]),
("Usa i promemoria per le attese","Quando aspetti una risposta, un materiale o un pagamento, scrivi la prossima azione e la sua data: «richiamare venerdì». Il giorno giusto, l'elenco ti dice chi seguire: niente più «mi sono dimenticato di richiamarlo».",["Un promemoria per ogni richiesta aperta, mai due azioni vaghe","Chi non risponde dopo due solleciti gentili passa a «concluso»"]),
("Tieni la rubrica allineata","Ogni cliente nuovo va salvato in rubrica con nome, cognome o attività e una nota («cliente ordini WhatsApp, preferisce il ritiro»). Quando chiama, sai già chi è e cosa aveva chiesto.",[]),
("Fai pulizia una volta al mese","A fine mese archivia le richieste concluse in un foglio separato e guarda i numeri: quante richieste, quante diventate lavori, da dove arrivano. Sono i dati che ti dicono dove conviene farti pubblicità.",[])],
["Tenere tutto «a mente» o in chat sparse: la prima richiesta persa costa più di tutto il sistema.","Un gestionale complicato abbandonato dopo una settimana: meglio un foglio semplice aggiornato che un software perfetto vuoto.","Mescolare dati di clienti con appunti personali senza ordine né backup: fai una copia del foglio ogni mese.","Scrivere dati dei clienti ovunque (post-it, chat a terzi): i dati personali vanno trattati con cura e conservati in un unico posto."],
[("Serve un programma a pagamento?","No: un foglio di calcolo gratuito basta fino a centinaia di clienti. Passa a un gestionale solo quando l'elenco diventa davvero difficile da seguire."),
("Quanto tempo richiede al giorno?","Dieci minuti, se lo fai ogni giorno. Se salti una settimana, il recupero richiede un'ora e qualcosa si perde comunque."),
("Posso farlo dal telefono?","Sì: Google Fogli e le note del telefono funzionano bene. L'importante è che l'elenco sia uno solo e sincronizzato, non tre versioni diverse.")],
[("spreadsheet,laptop","Un unico elenco con stati semplici: nuovo, in lavorazione, concluso."),("calendar,reminder","Il promemoria con data dice chi richiamare e quando."),("phonebook,contacts","Rubrica allineata: quando il cliente chiama, sai già chi è.")]))
T.append((
"Come si fa una fattura corretta passo passo",
"tutorial-fattura-corretta-passo-passo.html","Strumenti",
"Tutorial passo passo: come si fa una fattura corretta, con i dati obbligatori, la numerazione giusta e i controlli prima dell'invio, spiegati in modo semplice.",
"invoice,calculator,documents",
"Una fattura corretta non è solo un obbligo fiscale: è il documento che ti fa pagare senza discussioni. In questo tutorial vedi, in ordine, tutti gli elementi che una fattura deve contenere e i controlli da fare prima di inviarla. Per i casi particolari resta sempre il tuo commercialista il riferimento giusto.",
["I dati fiscali completi del cliente (ragione sociale o nome, indirizzo, partita IVA o codice fiscale)","I dati della tua attività e il tuo regime fiscale, come risultano dai documenti ufficiali","Il riepilogo del lavoro o dei prodotti venduti, con prezzi concordati"],
[("Prepara i dati di testata","La fattura riporta: tuoi dati completi (nome o ragione sociale, indirizzo, partita IVA), dati del cliente, numero progressivo e data. La numerazione è unica e continua per anno: mai riutilizzare un numero, mai saltare indietro.",["Numero e data subito sotto la testata","Per la fattura elettronica: codice destinatario (7 caratteri) o PEC del cliente"]),
("Descrivi beni e servizi in modo chiaro","Una riga per ogni voce: descrizione comprensibile, quantità, prezzo unitario e importo. «Consulenza» da solo non basta: scrivi cosa hai fatto e per quale periodo, come nel preventivo che il cliente ha accettato.",[]),
("Calcola imponibile, IVA e totale","Somma le voci (imponibile), applica l'aliquota IVA corretta per ogni voce se sono diverse, e scrivi il totale in evidenza. Se sei in regime forfettario, la fattura non espone IVA e riporta la dicitura prevista per il regime: verifica con il commercialista la formula esatta da usare.",["Controlla le somme due volte: un errore di calcolo si nota e fa brutta impressione","Indica eventuali ritenute o contributi solo se previsti dal tuo regime"]),
("Aggiungi le note di pagamento","Scrivi come e quando pagare: mezzo di pagamento, scadenza (per esempio «30 giorni data fattura») ed eventuali riferimenti all'ordine o al preventivo. Una fattura senza scadenza viene pagata «quando capita».",[]),
("Invia e archivia con ordine","Per la fattura elettronica l'invio passa dal Sistema di Interscambio (tramite il tuo software o il portale dell'Agenzia delle Entrate); conserva fatture emesse e ricevute in ordine per anno, in digitale, con una copia di sicurezza. La conservazione digitale ha regole e tempi precisi: fatti indicare la procedura dal commercialista.",[])],
["Riutilizzare o correggere a mano un numero di fattura: la numerazione deve essere progressiva e senza salti ingiustificati.","Descrizioni generiche («lavori vari»): in caso di controllo o di discussione col cliente non dimostrano nulla.","Dimenticare la scadenza di pagamento: senza data, il pagamento slitta quasi sempre.","Pensare che basti il PDF in una cartella: per le fatture elettroniche valgono le regole di conservazione sostitutiva; verifica la tua posizione con il commercialista."],
[("Posso fare la fattura con un foglio di calcolo?","Per le fatture cartacee verso privati senza partita IVA in alcuni casi è possibile, ma la fattura elettronica richiede file XML e invio allo SdI: un software di fatturazione, anche gratuito, è fortemente consigliato."),
("Ho sbagliato una fattura già inviata: cosa faccio?","Non si modifica: si emette una nota di credito che la annulla (in tutto o in parte) e, se serve, una nuova fattura corretta. Il tuo commercialista ti indica i passaggi per il tuo caso."),
("Entro quando va emessa la fattura?","In generale entro 12 giorni dall'operazione per la fattura immediata, o entro il 15 del mese successivo per quella differita con documenti di trasporto. Le scadenze fiscali cambiano: conferma sempre le date con il commercialista.")],
[("documents,office","Dati di testata completi e numerazione progressiva senza salti."),("calculator,tax","Imponibile, IVA e totale: le somme si controllano due volte."),("archive,folders","Fatture emesse e ricevute archiviate per anno, con copia di sicurezza.")]))
T.append((
"Come faccio per conservare i documenti importanti in digitale",
"tutorial-documenti-importanti-digitale.html","Strumenti",
"Tutorial passo passo: come conservare i documenti importanti in digitale — scansioni leggibili, cartelle ordinate e copie di sicurezza — per ritrovarli in un minuto.",
"documents,scan,folder",
"Fatture, contratti, garanzie, documenti di identità: quando servono, servono subito. In questo tutorial digitalizzi i documenti importanti con il telefono, li ordini in cartelle semplici e crei le copie di sicurezza per non perderli mai.",
["Il telefono per scannerizzare (app Fotocamera con funzione documenti, Google Drive o Note di iPhone)","Un elenco breve dei documenti da digitalizzare per primi","Un servizio cloud gratuito o un disco esterno per la copia di sicurezza"],
[("Fai l'elenco delle priorità","Non scannerizzare tutto in un giorno: parti dai documenti che servono più spesso o che sarebbe grave perdere — documenti di identità, contratti, atti dell'attività, garanzie degli acquisti importanti, certificati. Dieci documenti alla volta, senza maratone.",[]),
("Scannerizza bene con il telefono","Appoggia il documento su un fondo contrastante, luce naturale laterale, telefono parallelo alla pagina. Usa la funzione «scansione documenti» che raddrizza e ritaglia da sola, salva in PDF (non in foto singole) e controlla che ogni riga si legga ingrandendo.",["Un PDF per documento, tutte le pagine nello stesso file","Niente dita nell'inquadratura e niente ombre sulle scritte"]),
("Nomina i file in modo che si ritrovino","Usa sempre lo stesso schema: «anno-mese-giorno - nome documento» (per esempio «2026-12-30 - contratto fornitore.pdf»). I nomi tipo «IMG_2043» non dicono nulla e rendono l'archivio inutile.",[]),
("Ordina in poche cartelle","Crea cartelle ampie: Personale, Attività, Casa, Auto, Garanzie. Dentro, al massimo una sotto-cartella per anno. Se le cartelle sono troppe, ogni documento diventa un dubbio: poche e chiare vincono.",[]),
("Fai due copie in posti diversi","La regola semplice: una copia sul computer (o sul telefono) e una copia altrove (cloud o disco esterno). Se tieni tutto su un solo dispositivo, un guasto o un furto cancella l'archivio intero. Verifica una volta al mese che la copia si apra.",[])],
["Fotografare i documenti al volo senza controllo: foto storte e illeggibili proprio quando servono per una pratica.","Conservare documenti con dati sensibili in cartelle condivise con chiunque: identità e contratti vanno in spazi protetti da password e verifica in due passaggi.","Tenere una sola copia sul telefono: telefono perso, archivio perso.","Nominare i file a caso: un archivio che non si riesce a cercare è come non averlo."],
[("La scansione dal telefono vale come l'originale?","Per l'uso quotidiano (ritrovare dati, inviare copie) sì; per alcuni atti ufficiali può servire l'originale o una copia conforme. In caso di dubbi su un documento specifico, chiedi all'ente o al professionista che lo richiede."),
("Meglio il cloud o il disco esterno?","L'ideale è usarli entrambi: il cloud è comodo e raggiungibile ovunque, il disco esterno è una copia indipendente. Almeno due copie in posti diversi è la regola."),
("Ogni quanto aggiorno l'archivio?","A ogni documento nuovo importante: due minuti subito evitano le maratone. Più una verifica delle copie una volta al mese.")],
[("scan,smartphone","La scansione con il telefono: documento dritto, luce laterale, testo leggibile."),("folders,organize","Poche cartelle chiare e nomi file con data: si ritrova tutto in un minuto."),("cloud,backup","Due copie in posti diversi: cloud e disco esterno.")]))
T.append((
"Come si protegge l'account con la verifica in due passaggi",
"tutorial-verifica-due-passaggi-account.html","Sicurezza",
"Tutorial passo passo: come proteggere i tuoi account con la verifica in due passaggi, su email, social e WhatsApp, con codici di recupero conservati al sicuro.",
"security,lock,smartphone",
"La password da sola non basta più: se viene rubata o indovinata, chiunque entra nei tuoi account. La verifica in due passaggi aggiunge un codice che arriva solo a te. In questo tutorial la attivi sugli account importanti, uno alla volta, nel modo giusto.",
["Il telefono con le app degli account da proteggere","Carta e penna per i codici di recupero (da conservare in un posto sicuro, non in foto sul telefono)","Dieci minuti per account, senza fretta"],
[("Capisci cosa stai attivando","Con la verifica in due passaggi, per entrare servono due cose: la password e un codice temporaneo (via app di autenticazione, SMS o notifica sul telefono). Anche con la password rubata, senza il tuo telefono non si entra.",[]),
("Parti dall'email principale","L'email è la chiave di tutti gli altri account (da lì si reimpostano le password): proteggila per prima. Nelle impostazioni di sicurezza del tuo provider attiva la verifica in due passaggi e segui la procedura guidata fino alla conferma.",["Google: myaccount.google.com → Sicurezza → Verifica in due passaggi","Microsoft e altri provider: cerca «verifica in due passaggi» nelle impostazioni di sicurezza"]),
("Preferisci l'app di autenticazione","Quando puoi scegliere, usa un'app di autenticazione (Google Authenticator, Microsoft Authenticator) invece degli SMS: è più sicura perché i codici non viaggiano sulla linea telefonica. Collega l'account inquadrando il QR mostrato a schermo.",[]),
("Salva i codici di recupero nel modo giusto","A fine attivazione il servizio mostra codici di recupero monouso: servono se perdi il telefono. Scrivili su carta e conservali in un posto sicuro in casa, oppure nel tuo gestore di password. Mai in una foto nella galleria del telefono.",[]),
("Ripeti per social, WhatsApp e banca","Attiva la verifica anche su Facebook, Instagram, WhatsApp (si chiama «verifica in due passaggi» nelle impostazioni di WhatsApp) e verifica le protezioni dell'app della banca. Un account alla volta, provando subito l'uscita e il rientro per essere sicuro che tutto funzioni.",[])],
["Attivare la verifica e buttare i codici di recupero: al primo cambio telefono resti fuori dai tuoi account.","Usare solo gli SMS se il servizio offre l'app di autenticazione: gli SMS sono il metodo più debole.","Attivare tutto in una sera senza provare i rientri: meglio un account al giorno, verificato.","Condividere i codici con chi te li chiede per telefono o messaggio: nessun ente serio chiede i codici di accesso."],
[("Se perdo il telefono perdo gli account?","No, se hai conservato i codici di recupero: con quelli rientri e colleghi il nuovo telefono. Senza codici, il recupero è possibile ma molto più lento."),
("La verifica in due passaggi è scomoda?","Il codice si inserisce solo ai nuovi accessi o ogni tanto, non a ogni apertura dell'app. Pochi secondi in cambio di una protezione enorme."),
("Quali account vanno protetti per primi?","Nell'ordine: email principale, banca e pagamenti, social dell'attività, WhatsApp. Sono le chiavi di tutto il resto.")],
[("lock,security","Il secondo passaggio è la serratura in più sui tuoi account."),("smartphone,code","Il codice temporaneo arriva solo sul tuo telefono."),("key,safe","I codici di recupero si conservano su carta, in un posto sicuro.")]))

# ---------- rendering ----------
existing_files = set(os.listdir(BASE))
for t in T:
    assert t[1] not in existing_files, t[1]
reg = json.load(open(REG, encoding="utf-8"))
assert all(r["file"] not in [t[1] for t in T] for r in reg["tutorial"])

sample = open(os.path.join(BASE, "classroom-registro-elettronico-genitori.html"), encoding="utf-8").read()
head_tpl = sample.split('<section class="hero hero-piccolo">')[0]
tail = sample[sample.index('<section class="cf-sezione">'):]
assert "La nostra rete" not in head_tpl and "La nostra rete" not in tail

SERVIZI = ('<h2>Vuoi una mano? Lo facciamo noi per te</h2>\n'
'<p>Se preferisci dedicarti al tuo lavoro, ci pensiamo noi: creiamo il tuo <strong>sito vetrina a 99&euro; per sempre</strong>, '
'con 3 email personalizzate incluse. La <strong>gestione social costa 99&euro;/mese</strong> e il '
'<strong>pacchetto completo sito + social costa 150&euro;/mese</strong>, IVA inclusa. Abbiamo anche il servizio di '
'<strong>email marketing a 30&euro;/mese</strong> (5.000 invii al mese con gestione newsletter), prezzo valido solo fino al 31/12/2026: '
'dal 01/01/2027 coster&agrave; 29,99&euro;/mese. Preventivo sempre gratuito e senza impegno.</p>')

cards = []
lock = 7300
for i, t in enumerate(T):
    titolo, slug, chip, desc, kw, intro, serve, steps, errori, faq, gal = t
    head = head_tpl
    head = re.sub(r"<title>.*?</title>", f"<title>{html.escape(titolo)} | Tutorial Vetrina2027</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{html.escape(desc)}">', head, count=1)
    head = re.sub(r'<meta property="og:type" content=".*?">', '<meta property="og:type" content="article">', head, count=1)
    head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{html.escape(titolo)} | Tutorial Vetrina2027">', head, count=1)
    head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{html.escape(desc)}">', head, count=1)
    head = re.sub(r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="https://www.vetrina2027.it/{slug}">', head, count=1)
    head = head.replace('</head>', '<style>.guida-articolo{max-width:820px}.guida-articolo h2{margin-top:34px}.guida-articolo p,.guida-articolo li{line-height:1.65}.guida-articolo ol,.guida-articolo ul{margin:10px 0 10px 22px}.firma{margin-top:36px;color:#555;font-style:italic}</style>\n</head>')

    b = []
    b.append(f'<section class="hero hero-piccolo">\n  <div class="container">\n    <h1>{html.escape(titolo)}</h1>\n    <p class="hero-lead">{html.escape(desc)}</p>\n  </div>\n</section>\n')
    b.append('<section class="section">\n  <div class="container">\n    <article class="guida-articolo">')
    b.append(BIGLIETTO_FULL)
    b.append(f'<h2>Di cosa parliamo e cosa ottieni</h2>\n<p>{html.escape(intro)}</p>')
    b.append('<h3>Cosa ti serve</h3>\n<ul>' + "".join(f'<li>{html.escape(x)}</li>' for x in serve) + '</ul>')
    for j, (h, p, lis) in enumerate(steps):
        b.append(f'<h2>Passo {j+1} — {html.escape(h)}</h2>\n<p>{html.escape(p)}</p>')
        if lis:
            b.append('<ol>' + "".join(f'<li>{html.escape(x)}</li>' for x in lis) + '</ol>')
        if j == 0:
            b.append(fig(kw, lock + i*10, h, f"Il passaggio in pratica: {h.lower()}."))
        if j == 2:
            b.append(fig(kw + ",work", lock + i*10 + 1, steps[2][0], "Un controllo visivo prima di andare avanti: verifica sempre nomi, prezzi e quantità."))
            b.append('<p style="background:#fff8ec;border:1px solid #f0dcb4;border-radius:10px;padding:12px 14px"><em>Se hai difficoltà <a href="https://gianlucabisesisocialmediamanager.space/">contattaci</a> e lo facciamo noi per te.</em></p>')
    b.append('<h2>Gli errori da evitare</h2>\n<ul>' + "".join(f'<li>{html.escape(x)}</li>' for x in errori) + '</ul>')
    b.append('<h2>Galleria: esempi visivi</h2>')
    for k, (gkw, cap) in enumerate(gal):
        b.append(fig(gkw, lock + i*10 + 3 + k, cap, cap))
    b.append('<h2>Domande frequenti</h2>')
    for q, a in faq:
        b.append(f'<h3>{html.escape(q)}</h3>\n<p>{html.escape(a)}</p>')
    b.append(SERVIZI)
    b.append(BIGLIETTO_BOX)
    b.append('<p class="firma">Tutorial di Gianluca Bisesi</p>')
    b.append('    </article>\n  </div>\n</section>\n')
    page = head + "\n".join(b) + "\n" + tail.replace("guida Lezioni e compiti online: aiutare i figli con classroom e registri elettronici", "tutorial " + titolo)
    assert "Termini Imerese" not in "\n".join(b), titolo  # il footer/tail del sito e' standard e non fa parte dei testi nuovi
    assert "La nostra rete" not in page, titolo
    open(os.path.join(BASE, slug), "w", encoding="utf-8").write(page)
    cards.append(f'''      <article class="guide-card">
        <span class="chip">Tutorial</span>
        <h3>{html.escape(titolo)}</h3>
        <p>{html.escape(desc)}</p>
        <a class="card-link" href="{slug}">Leggi il tutorial &rarr;</a>
      </article>''')

gp = os.path.join(BASE, "guide.html"); gh = open(gp, encoding="utf-8").read()
marker = '<div class="guide-grid">'
assert marker in gh
gh = gh.replace(marker, marker + "\n" + "\n".join(cards), 1)
open(gp, "w", encoding="utf-8").write(gh)

sp = os.path.join(BASE, "sitemap.xml"); sm = open(sp, encoding="utf-8").read()
adds = "".join(f'  <url><loc>https://www.vetrina2027.it/{t[1]}</loc><lastmod>2026-12-30</lastmod><changefreq>weekly</changefreq><priority>0.7</priority></url>\n' for t in T)
sm = sm.replace("</urlset>", adds + "</urlset>")
open(sp, "w", encoding="utf-8").write(sm)

for t in T:
    reg["tutorial"].append({"sito": SITO, "titolo": t[0], "file": t[1], "data": DATA})
json.dump(reg, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

urls = os.path.expanduser("~/workspace/seo-indexnow/urls-vetrina2027-tutorial-2026-12-30.txt")
open(urls, "w", encoding="utf-8").write("\n".join(f"https://www.vetrina2027.it/{t[1]}" for t in T) + "\n")
print("OK tutorial creati:", len(T), "| totale registro:", len(reg["tutorial"]), "| vetrina2027:", sum(1 for r in reg["tutorial"] if r["sito"]==SITO))
for t in T: print(t[1])
print("URLS:", urls)
