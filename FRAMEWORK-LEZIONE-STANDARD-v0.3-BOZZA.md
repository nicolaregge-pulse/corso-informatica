# La LEZIONE STANDARD: un solo file con tutto quello da fare, da rileggere prima di ogni lezione

**Versione 0.3 BOZZA** — 02/12/2026 (v0.3: argomento PREVISTO e argomento EFFETTIVO, cascata dei cambi, LEZIONE STANDARD 2; v0.1 e v0.2 restano intatte in `FRAMEWORK-LEZIONE-STANDARD-v0.1-BOZZA.md` e `-v0.2-BOZZA.md`; v0.2 aggiunge il passo 0, presenze e recuperi, il CANCELLO prima di ogni invio e la bacheca, su richiesta del Gestore) — Area Docente, documento interno (non per i ragazzi). Nessun nome di allievo.

Richiesta di Nicola (02/12/2026): «un unico file in cui è spiegato tutto quello da fare, che tu devi rileggere e applicare prima di fare le cose». Questo è il primo framework di questo tipo. È una BOZZA: la scaletta l'ha data Nicola il 02/12/2026 in più messaggi; i passi 1-6 sono descritti con le sue parole, resta **da dettagliare con lui** il file integrativo e qui non si inventa niente (R7.6). Ciò che non l'ha detto Nicola è marcato **DA CONFERMARE** o **proposto da Claude, da confermare**.

Come si colloca: non sostituisce `FRAMEWORK-LEZIONE.md` (scheletro della giornata), `FRAMEWORK-QUIZ.md` (pagina con quiz) né `CHECKLIST-LEZIONE.md`. Raccoglie in un posto solo l'ORDINE dei passi della lezione e, per ogni passo, chi fa che cosa. Se questo file dice una cosa diversa da R1-R11 di `CLAUDE.md`, valgono R1-R11. I conflitti con gli altri framework sono nel capitolo 11 e NON sono risolti qui.

## 00 Da rileggere prima di ogni lezione (10 righe)

1. Una cosa per volta: si fa il passo in corso; il passo dopo parte solo quando Nicola lo dice. Niente anticipi per analogia con un'altra classe (#441).
2. Classroom: mai senza «PUBB n» di Nicola scritto in chat (R2). Pacchetto per il post a mano sempre pronto.
3. L'argomento prima della lezione è solo PREVISTO (provvisorio: mai sul registro, mai nei post); diventa EFFETTIVO dopo frontale e foto, e SOLO ALLORA si fissano titoli registro (max 65 caratteri, voce dell'Allegato A, 02bis.1, #434), kit, quiz o compito, dispensa. Ogni cambio di argomento aggiorna a cascata bacheca, `ARGOMENTI-SVOLTI-2026-27.md` e kit (capitolo 00ter). Allegato A: dopo il 30/10 solo togliere (R5.2); si rilegge `programmi-ufficiali/2026-27/ALLEGATO-A-REGOLE-SINTESI-v1.0.md`.
4. Passo 1: PDF «lavagna» con disegni semplici da ridisegnare a mano, A4, SENZA soluzioni dei calcoli. Se Nicola non lo vuole, lo salta e si va avanti (caso del 02/12).
5. Foto della lavagna: verificare che siano davvero della lavagna, metterle in serie, ricalcolare i numeri (conteggi, unità: 1 KB = 1000 byte).
6. Dispensa: da terza media, un solo PDF con foto e schemi, esercizi SENZA soluzioni; soluzioni in un file separato SOLO DOCENTE (REGOLE-NOSTRE 2.3).
7. Lingue per classe (R6): 1INF italiano, arabo e cinese; 2INF solo italiano; 3INF italiano più bangla solo per il PC 14; 4TI solo italiano. Nelle pagine per gli allievi il codice allievo è il COGNOME.
8. Quiz: sempre su Moduli Google, creato con `strumenti/crea_quiz_fabbrica.py` (mai «non posso creare il Moduli», #375). Regole di Nicola nel passo 5.
9. Messaggi a Nicola: prima riga la cosa bloccante; cornici e SendUserFile come in `GUIDA-MESSAGGI-AL-DOCENTE.md` 03nonies; turno pulito per i kit; ogni link con l'account scritto prima (R4 3quater).
10. Ogni «fatto», «pubblicato», conteggio con la prova (fonte e ora, R7); firme entro le 14:05 (R5.1); a ogni evento (scelta, foto, file, presenze) si aggiorna la bacheca (#444).

## 00bis Aggiunte v0.2 (richieste del Gestore, 02/12/2026): quattro blocchi con il loro controllo

Per ciascun blocco (nel passo 0 solo ciò che non dipende dall'argomento, vedi 00ter): che cosa si fa, quale controllo automatico ESISTE già (con il file) e quale VA COSTRUITO. Non ho costruito niente. «Esiste» = trovato nel repository; il funzionamento non è provato per questo uso. «Va costruito» = non trovato nei file cercati (`.claude/hooks/*.py`, `strumenti/controllo_regole.py`, `strumenti/`).

### Passo 0: prima della campanella

1. **Il passo 0 prepara SOLO ciò che NON dipende dall'argomento** (correzione di Nicola, 02/12/2026): cornici dei messaggi, controlli, elenco della classe, strumenti e script pronti, lingue della classe, bacheca con l'argomento «previsto». Titoli del registro, kit, quiz o compito e dispensa dipendono dall'argomento effettivo e NON si preparano qui (capitolo 00ter). Il PDF lavagna (passo 1) dipende dall'argomento previsto: resta provvisorio. Nello spirito di R10.5 (#438) ciò che si può preparare è pronto prima dell'ora; per il kit `INFO-PIU-USATE-v1.16.md:161` dice almeno 15 minuti prima (conflitto C8, ora anche C15).
   - Controllo: **va costruito** (il registro errori #438 punto 4 dice «nessun controllo sul ritardo del materiale rispetto alla campanella: da costruire»).
2. **Titoli del registro al massimo 65 caratteri**, voce dell'Allegato A (02bis.1, #434): si danno solo con l'argomento effettivo.
   - Controllo: **esiste**, tipo `TITOLO-REGISTRO` di `strumenti/controllo_regole.py` (riga 537, `MAX_TITOLO_REGISTRO`).
3. Titolo del pacchetto uguale al titolo firmato sul registro (#442): si fissa solo con l'argomento effettivo.
   - Controllo: **va costruito** (non trovato).

### Presenze, firma e recuperi dopo ogni ora

1. Dopo ogni ora: presenze e assenze da screenshot DIDAweb del docente (l'«Altro» giallo = presente, R5.1); firma entro le 14:05 solo per le ore che `FIRME-REGISTRO-2026-27.md` non dà come firmate; elenco di chi manca e che cosa manca in `report/RECUPERI-<CLASSE>-v1.x.md` nel riservato (esistono `RECUPERI-1INF-v1.1.md` e `RECUPERI-2INF-v1.0.md`), COGNOME, con fonte e ora del dato.
2. Controlli:
   - firma 14:05 in prima riga solo per ore non firmate: **esiste** nell'hook `.claude/hooks/controllo-messaggio.py` (regola (b), righe 9-11 e 181), letto da `FIRME-REGISTRO-2026-27.md`;
   - registrazione presenze: esiste `strumenti/aggiorna_presenze_dati.py` (contenuto non letto);
   - lettura di «Altro» dallo screenshot e aggiornamento dei RECUPERI dopo ogni ora: **va costruito** (non trovato).

### CANCELLO prima di ogni invio a Nicola

Lista da passare PRIMA di mandare qualunque messaggio o file; se un punto non torna, non si invia e si rifà.

| N. | Controllo | Strumento |
|---|---|---|
| 1 | Nessuna soluzione nei file degli allievi (esercizi, dispensa, PDF). Si ricercano i valori delle soluzioni nel file allievi | **esiste solo per un caso**: `report/2026-12-02/esercizi-verifica-v1.2.py` nel riservato (genera e verifica ALLIEVI e SOLUZIONI-DOCENTE da un file di esercizi); un controllo generale su qualunque file allievi **va costruito** |
| 2 | Link letti (aperti davvero) e permessi verificati (chi può aprirli, account PIAMARTA o PERSONALE) | **va costruito** (non trovato; oggi si scrive «non provato») |
| 3 | ID task della richiesta di Nicola citato nel messaggio | **va costruito** (non trovato) |
| 4 | Cornici e formato del messaggio (03nonies: verde fuori, blu solo intorno al file, rosso per il kit, turno pulito) | **esiste ma non allineato**: tipo `CORNICE` di `strumenti/controllo_regole.py` e controllo A2 di `controllo-messaggio.py`; `GUIDA-MESSAGGI-AL-DOCENTE.md:208` dice che non sono allineati a 03nonies |
| 5 | 🔴 solo con «verificato: fonte» | **parziale**: l'hook controlla «🔴 senza un'azione» (`controllo-messaggio.py:44`); la richiesta di «verificato: fonte» **va costruita** (non trovata) |
| 6 | Nessun cognome nel pubblico, titoli ≤65, codice allievo COGNOME | **esiste**: `controllo_regole.py` (COGNOME, COGNOME-VERO, TITOLO-REGISTRO) e hook git `commit-msg` |
| 7 | Conteggi e «fatto»/«pubblicato» con fonte e ora | **esiste** per «pubblicato» (VERDE, `controllo-messaggio.py`); per i conteggi in generale **non trovato** |

### Bacheca aggiornata a ogni evento

1. A ogni evento (scelta di Nicola, foto, file, presenze, firma, kit, quiz, voti) si aggiorna il sorgente della bacheca nel riservato (`bacheca/bacheca-sorgente.json`; strumenti `strumenti/bacheca_aggiungi.py`, `bacheca_cronologia.py`) e si dice la prova con ora (#444).
2. Controllo: **esiste** `strumenti/controllo_bacheca_domani.py` v1.0 (agganciato a `strumenti/controlla_controlli.py`), ma copre solo il blocco «Domani» già svolto; il controllo che la bacheca sia aggiornata dopo OGNI evento (foto, file, presenze, kit, quiz) **va costruito**.

## 00ter Argomento PREVISTO e argomento EFFETTIVO (v0.3, correzione di Nicola, 02/12/2026)

Parole di Nicola: «gli argomenti, finché non facciamo la lezione, non li possiamo sapere; possiamo preventivarli, ma oggi avevo detto Lazarus e poi abbiamo cambiato tutto».

1. **PREVISTO:** l'argomento prima della lezione. È provvisorio. Non va mai sul registro né nei post di Classroom; sta solo nel PDF lavagna provvisorio e nella bacheca, marcato «previsto».
2. **EFFETTIVO:** l'argomento dopo la frontale e le foto della lavagna (passi 1 e 2). Solo allora si fissano: titoli del registro (≤65 caratteri, voce dell'Allegato A), kit Classroom, quiz o compito, dispensa. Chi fissa l'argomento effettivo: Nicola; con quali parole lo dice: DA CONFERMARE (domanda 11).
3. **Cascata a ogni cambio di argomento** (previsto che cambia, o effettivo diverso dal previsto): si aggiornano, nello stesso giro, la bacheca (sorgente nel riservato), `ARGOMENTI-SVOLTI-2026-27.md`, il PDF lavagna, la dispensa in bozza, il kit e il quiz o compito già preparati. Un documento che resta sul vecchio argomento è un errore (stessa famiglia di #444 e #442).
4. **Controllo che segnala i documenti ancora sul vecchio argomento:**
   - esiste qualcosa di simile ma più stretto: `strumenti/controllo_bacheca_domani.py` v1.0 (#444) confronta la bacheca «Domani» con `ARGOMENTI-SVOLTI-2026-27.md` e `FIRME-REGISTRO-2026-27.md`; non guarda kit, dispensa, quiz;
   - il controllo di coerenza dell'argomento tra bacheca, ARGOMENTI-SVOLTI, titolo firmato, kit, dispensa e quiz: **da costruire** (non costruito).
5. **Conflitto C15, non risolto:** R10.0 (`CLAUDE.md`: «prima i TITOLI (registro e Classroom)... poi il docente decide quale lavoro fare e si pubblica SOLO l'ora in corso»), `GUIDA-MESSAGGI-AL-DOCENTE.md` 03septies punto 1 (titolo del registro all'inizio dell'ora) e il passo 1 punto 1 della v0.1/v0.2 contro la correzione di Nicola (titoli solo dopo frontale e foto). In questa v0.3 vale la correzione di Nicola come testo suo; `CLAUDE.md` non è stato toccato.

## 01 La scaletta (stato al 02/12/2026)

| Passo | Che cosa | Stato |
|---|---|---|
| 0 | Prima della campanella: solo ciò che NON dipende dall'argomento (vedi 00bis e 00ter) | aggiunta v0.2, ridotta v0.3 |
| 1 | Argomento PREVISTO; Nicola dà punti guida oppure no; Claude consegna il PDF lavagna con i disegni semplificati; Nicola fa la lezione frontale | descritto (testo di Nicola) |
| 2 | Durante la frontale Nicola manda le foto della lavagna; Claude le verifica, le mette in serie, ricalcola i numeri, inizia la dispensa in bozza senza consegnarla | descritto (testo di Nicola) |
| 3 | A fine frontale Nicola chiede la dispensa; Claude la consegna in PDF, il più facile possibile | descritto (testo di Nicola) |
| 4 | Kit Classroom: titolo, descrizione nelle lingue della classe, eventuali link, PDF dispensa caricato da Nicola. «E questa è la fase, finisce così» | descritto (testo di Nicola) |
| 5 | Mentre gli allievi lavorano Claude genera il quiz con la Fabbrica e dà a Nicola l'URL; Nicola modifica il post e aggiunge il quiz | descritto (testo di Nicola) |
| 6 | Correzione e voti: Claude controlla i quiz e i risultati, dà il voto, salva i quiz, genera lo script per i voti su Classroom | descritto (testo di Nicola) |
| (file integrativo) | eventuale file integrativo (esercizi): nella scaletta del 02/12, non nei messaggi successivi | **DA DETTAGLIARE con Nicola** |

**Due numerazioni, riportate entrambe, nessuna scelta mia.** Scaletta a 6 passi (Nicola, 02/12): 1 tematiche/proposte, 2 lezione frontale con PDF lavagna, 3 foto della lavagna, 4 dispensa, 5 file integrativo, 6 Moduli. Numerazione di Nicola nei messaggi successivi: «punto 1» = PDF lavagna e frontale, «punto 2» = foto e dispensa, «punto 3» = kit di Classroom («quello che si chiama il kit di Classroom»; «questa è la fase, finisce così»). Qui i passi sono numerati 1-6 come nella tabella sopra (il «punto 3» di Nicola è il mio passo 4). Il quiz e la correzione li ha descritti Nicola DOPO il «punto 3»: quindi «finisce così» riguarda la consegna, non la giornata. Vedi C13 nel capitolo 11.

**Riordino rispetto alla scaletta data prima** (1 tematiche/proposte, 2 lezione frontale con PDF per la lavagna, 3 foto della lavagna, 4 dispensa, 5 file integrativo, 6 Moduli): nei messaggi più recenti la frontale e il PDF lavagna sono un solo passo (1), le foto arrivano DURANTE la frontale (non dopo) e la dispensa comincia già mentre Nicola spiega (passo 2), per consegnarla alla fine (passo 3). La scelta delle tematiche sta ora dentro il passo 1 («argomento deciso»). Non decido io quale ordine vale: vedi capitolo 11, punto C7.

## 02 Passo 1: argomento, punti guida, PDF lavagna, lezione frontale

Parole di Nicola (02/12/2026): «decidiamo, dato un argomento, io ti do dei punti guida oppure no, e tu mi dai un PDF con i disegni semplificati da fare alla lavagna e io faccio una lezione frontale».

**Sequenza.**

1. **Argomento PREVISTO (Nicola).** Nicola sceglie l'argomento previsto; si prepara SOLO la proposta scelta (R10.2). I titoli del registro e di Classroom NON si danno ora: dipendono dall'argomento effettivo (capitolo 00ter; conflitto C15 con R10.0). Il giorno prima, se Nicola chiede la lezione di domani: visione dei 15 giorni precedenti e 2-3 ipotesi (R10.0bis), per classe, COGNOME. Prima di proporre si leggono `ARGOMENTI-SVOLTI-2026-27.md` e gli annunci degli ultimi giorni (CHECKLIST 01.3, #99).
2. **Punti guida (Nicola, oppure no).**
   1. Se Nicola li dà: si usano così come sono, senza aggiungere o togliere.
   2. Se non li dà: Claude propone i punti guida partendo dalla voce dell'Allegato A di quella classe e di quella materia (`MIE-PARTI-ALLEGATO-A.md`, `programmi-ufficiali/2026-27/`). Si marcano nel PDF e in chat **«proposti da Claude, da confermare»**. Se la voce esatta manca si usa la più vicina e lo si dice; non si propone mai di aggiungere voci all'Allegato A (R5.2, #223).
3. **PDF lavagna (Claude).** Contenuto:
   1. formato **A4**; titolo dell'argomento, classe, data e versione nel nome del file;
   2. disegni **semplificati, tratti semplici**, facili da ridisegnare a mano con un pennarello; poche parole, in italiano (il PDF lo usa solo Nicola: R6.1); etichette corte;
   3. i disegni seguono i punti guida, nello stesso ordine; accanto a ogni disegno il punto guida a cui si riferisce;
   4. **quanti disegni:** DA CONFERMARE (domanda 1); finché non è confermato: un disegno per punto guida, uno schema grande per pagina (proposto da Claude);
   5. se tra i disegni ci sono esercizi o calcoli, **nessuna soluzione** nel PDF; le soluzioni, se servono, in un file separato SOLO DOCENTE (REGOLE-NOSTRE 2.3);
   6. nessun nome di allievo; immagini disegnate da noi, mai prese da internet (come in `FRAMEWORK-LAVAGNA.md` capitolo 03, per analogia: DA CONFERMARE se vale anche qui).
4. **Strumenti.** Il PDF si produce da MD con `python3 strumenti/md2pdf.py` (usato per i PDF docente, `GUIDA-MESSAGGI` 03septies punto 4); i disegni si generano con uno script (PIL) nella cartella `strumenti/`, come `genera_lavagna_bibpc.py` (non provato per questo uso). Precedente di nome file: `LEZIONE-1-8-9-LAVAGNA-1INF-1-12.pdf` (#438).
5. **Controlli prima dell'invio.** Il PDF è l'ultima versione (`ls`); aperto e guardato pagina per pagina; ogni disegno ha un solo concetto; nessuna soluzione; nessun cognome (R1); ogni numero ricalcolato (1 KB = 1000 byte); i punti guida proposti sono marcati.
6. **Invio.** Messaggio normale con file, schema 03nonies: riga verde, testo (prima riga la cosa bloccante), riga blu, «NOME DEL FILE», scheda con SendUserFile, riga blu, riga verde. Nello stesso messaggio nessun altro strumento dopo il testo. Il blu solo intorno al file.
7. **Tempi.** Il materiale è pronto PRIMA della campanella (R10.5, #438: il 01/12 il PDF lavagna è arrivato dopo cinque solleciti). Quanti minuti prima: DA CONFERMARE (domanda 3).
8. **Lezione frontale (Nicola).** Ridisegna alla lavagna e spiega. In classe non si cambia il giro (FRAMEWORK-LEZIONE 03.1); a lezione in corso nessuna modifica visibile agli allievi senza il «sì» di Nicola (02bis.3).

**Prova da scrivere (R7).** «PDF lavagna consegnato alle HH:MM» solo dopo averlo mandato con SendUserFile e aver letto il file (pagine, versione). «Scaricabile» non si dice: il download vero è non provato da qui.

**Che cosa NON fare.**
1. Non pubblicare niente su Classroom in questo passo (R2.2).
2. Non mettere soluzioni dei calcoli nel PDF (REGOLE-NOSTRE 2.3).
3. Non sviluppare per analogia un compito che Nicola non ha chiesto (#441).
4. Non proporre di aggiungere voci all'Allegato A (#223).
5. Non dare titoli del registro oltre 65 caratteri (#434) né titoli diversi da quelli firmati (#442).
6. Non consegnare in ritardo (#438) né con i colori delle cornici sbagliati (#423, #432).
7. Non lasciare la bacheca ferma sulla proposta vecchia: aggiornarla alla scelta di Nicola (#444).

**Caso del 02/12/2026 (1INF, ore 8-10, Lazarus: dimensione dei file e velocità di trasmissione).** Nicola ha detto di non volere il PDF lavagna di Claude e ha fatto la frontale da solo. È un caso in cui il passo 1 è stato saltato per scelta sua, NON una regola: se Nicola dice di saltarlo, si va al passo 2 senza insistere e senza ripresentare il PDF.

## 03 Passo 2: durante la frontale, le foto della lavagna e la dispensa in bozza

Parole di Nicola (02/12/2026): «Intanto che io spiego, ti mando le foto della lavagna e tu inizi a metterle in serie e preparare la dispensa.»

1. **Nicola** manda le foto mentre spiega. **Claude** non interrompe e non risponde con messaggi lunghi (R4.2; PPP/«niente output» solo se Nicola lo chiede).
2. **Verifica che siano foto della lavagna**: ogni foto si guarda; se non è della lavagna (altro soggetto, foto sfocata, persone riconoscibili) si dice in una riga e non si usa. Foto con persone o nomi restano nel riservato, mai nel pubblico (R1).
3. **Messe IN SERIE**: ordine di arrivo e ordine logico della spiegazione, numerate 1, 2, 3...; ogni foto tiene il suo orario di arrivo. Se l'ordine logico differisce da quello di arrivo lo si dice.
4. **Ricalcolare i numeri**: ogni numero scritto alla lavagna (calcoli, conversioni, conteggi) si rifà da zero (1 KB = 1000 byte); se non torna, si scrive nella bozza «numero scritto: X, ricalcolato: Y», senza correggere in silenzio e senza dirlo agli allievi.
5. **Dispensa in BOZZA**: si comincia subito (MD), con foto + schemi; **non si consegna**, né a Nicola né agli allievi, finché Nicola non la chiede (passo 3). Strumenti presenti nel repository, non provati per questo uso: `strumenti/inserisci_foto_dispensa.py`, `strumenti/genera_dispensa_pc.py`.
6. **Dove si salvano le foto:** DA CONFERMARE (domanda 4); nel riservato esiste `foto-lezioni/`.
7. **Prova da scrivere:** «ricevute N foto alle HH:MM, N della lavagna, N scartate» con la fonte; «numeri ricalcolati: sì/no, quali».
8. **NON fare:** consegnare la bozza prima della richiesta; correggere i numeri della lavagna senza dirlo a Nicola; usare foto non verificate; dare conteggi senza fonte e ora (R7.1); dare al docente più testo del necessario mentre spiega (R4.2).

## 04 Passo 3: a fine frontale, la dispensa in PDF

Parole di Nicola (02/12/2026): «Quando avrò finito di spiegare, ti chiederò la dispensa. Quindi dovrai mettere insieme tutte queste cose e creare una dispensa che sia il più facile possibile e fatta in PDF.»

1. **Chi la chiede:** Nicola, a fine frontale. Senza la sua richiesta la dispensa non esce.
2. **Contenuto:** tutto insieme in UN solo PDF: le foto in serie, gli schemi, le spiegazioni. Linguaggio **da terza media**: frasi corte, una idea per frase, parole tecniche spiegate (REGOLE-NOSTRE 2.25; R9.8). Ogni riferimento a una foto o a un colore ha la voce scritta per intero accanto: gli allievi non hanno la foto (#428).
3. **Lingue:** per la 1INF italiano, arabo e cinese; 2INF solo italiano (`strumenti/solo_italiano.py`); 3INF italiano più bangla solo PC 14; 4TI italiano (R6). Per la 1INF «Ricopia sul quaderno» (R9.9; METODOLOGIA 16.4 regola 23). Se la dispensa per gli allievi vale anche in tutte le lingue della classe: DA CONFERMARE (domanda 5).
4. **Esercizi:** senza soluzioni; soluzioni in file SOLO DOCENTE separato, con «SOLO per te» sul file (REGOLE-NOSTRE 2.3).
5. **Controlli prima dell'invio** (CHECKLIST 06.17-06.18): `python3 strumenti/controlla_leggibilita.py <dispensa>.md` senza avvisi GRAVI; `python3 strumenti/controlla_pdf_ragazzi.py <file>.pdf` (nome file sicuro: minuscole, cifre, trattini; nessuna nota tecnica; pagine non fitte; copia su origin/main); numeri ricalcolati; nessun cognome nel pubblico (R1); versione nuova mai riusata (R11.2); MD + PDF.
6. **Invio:** messaggio con file, schema 03nonies, scheda con SendUserFile subito prima della riga blu di chiusura. Il PDF per Nicola e il PDF per gli allievi sono due file con due nomi chiari.
7. **Prova da scrivere:** «dispensa consegnata alle HH:MM, versione, N pagine, controlli passati: leggibilità, PDF ragazzi»; «non provato: download».
8. **NON fare:** consegnare prima della richiesta; frasi lunghe; esercizio «scrivi» senza esempio (#328); soluzioni nel file degli allievi; riferimenti a colori o foto senza la voce scritta (#428).

## 05 Passo 4: il kit Classroom

Parole di Nicola (02/12/2026): «Punto 3, quello che si chiama il kit di Classroom. Mi devi dare un kit Classroom composto dal titolo da mettere su Classroom, tutto il testo nelle lingue richieste (1INF 3 lingue, 2INF solo italiano, 3INF anche il Bangla come secondo titolo, 4TI solo italiano), titolo, descrizione di cosa viene fatto, eventuali link con informazioni aggiuntive, e io caricherò anche il PDF della dispensa che mi hai dato. E questa è la fase, finisce così.»

1. **Contenuto del kit:** 1) TITOLO in un riquadro; 2) DESCRIZIONE di che cosa si fa, in un riquadro, nelle lingue della classe; 3) eventuali LINK con informazioni aggiuntive, un link per riquadro, con l'account scritto prima (PIAMARTA o PERSONALE, R4 3quater); 4) il PDF della dispensa, che Nicola carica lui: nel kit sta solo la scheda del file («DISPENSA ALLIEVI ORA N»).
2. **Lingue per classe:** 1INF tre lingue (italiano, arabo, cinese); 2INF solo italiano (`strumenti/solo_italiano.py`); 4TI solo italiano; 3INF: vedi il conflitto C14 e la domanda 6: Nicola dice «anche il bangla come secondo titolo», R6 dice «una riga in bangla sotto ogni frase solo per l'allievo del PC 14». Non decido io.
3. **Titolo:** «G/M Ora N: argomento breve» (R2.4.2), N = ora della giornata (1 = 8-9 ... 6 = 13-14); compito senza scadenza; solo il lavoro di quell'ora. Il titolo coincide con quello firmato sul registro dove si richiama (#442). Prima: `bash strumenti/prima_di_pubblicare.sh "<titolo>"`: se il post esiste già si modifica, non si crea un doppione.
4. **Formato di consegna** (`GUIDA-MESSAGGI-AL-DOCENTE.md` 03nonies, con 03octies per «un solo kit»): cornice ROSSA; TITOLO e OGGETTO/DESCRIZIONE in riquadri da copiare; riga blu, «DISPENSA ALLIEVI ORA N», scheda con SendUserFile, riga blu; un solo kit e un solo PDF per risposta; **turno pulito**: nessun Bash, agente o git nello stesso turno (si fanno prima); se il turno non può essere pulito il kit non si manda e non si usano le cornici colorate. Frasi vietate nei testi per gli allievi: «chiama il prof», «chiedi al prof», «alza la mano per farti controllare».
5. **Controlli prima dell'invio** (03octies «controllo prima di emettere»): l'ultima versione del PDF (`ls`); tre lingue se 1INF; nessuna frase vietata; nessun cognome nel pubblico; riferimenti a foto o colori con la voce scritta (#428); ogni link provato o scritto «non provato».
6. **Pubblicazione:** Claude pubblica su Classroom SOLO con «PUBB n» di Nicola scritto in chat (R2). Se Nicola carica a mano, il kit è il pacchetto per il post a mano (R2.3). Con PUBB n: `python3 /home/user/corso-informatica-riservato/generatori/verifica_lezione.py <CLASSE>`, «pubblicato» solo con VERDE di meno di 15 minuti (R7.2).
7. **Il quiz NON fa parte del kit.** Il kit si consegna PRIMA; il quiz arriva DOPO (passo 5), come modifica del post o post separato: quale dei due, DA CONFERMARE (domanda 7).
8. **Prova da scrivere:** «kit consegnato alle HH:MM», «pubblicato» solo con VERDE; link «non provato» se non aperto.
9. **NON fare:** due kit o due PDF nella stessa risposta; kit con Bash nello stesso turno; mettere il quiz nel kit; tradurre senza controllare le lingue della classe (#426: titoli 1INF solo in italiano).

## 06 Passo 5: il quiz con la Fabbrica

Parole di Nicola (02/12/2026): «Poi, intanto che loro inizieranno a lavorare, tu genererai i quiz. I quiz devi trovare sul sistema, probabilmente passando da fabbrica. Quando hai l'URL, mi dai l'URL, io vado a modificare il post su Classroom e aggiungo il quiz.»

1. **Quando:** dopo il kit, mentre gli allievi lavorano. Il kit è già consegnato; il quiz è una modifica successiva.
2. **Come si crea (Claude, da solo):** 1) scrivere la SPEC JSON (schema in testa a `strumenti/crea_quiz_fabbrica.py`); 2) dal repository pubblico `python3 strumenti/crea_quiz_fabbrica.py SPEC.json --dry-run` e poi `--commit --push`; 3) il motore della Fabbrica crea il Moduli; 4) nel riservato `bash strumenti/leggi_fabbrica.sh --nuovo <id>` con l'export del foglio Fabbrica: connettore Drive `download_file_content`, `fileId` 1EUUhdhJl7QG6CCcN-a2h1Nd6xkQiv1r1mk3QeUUi2r4, `exportMimeType` `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (senza, si ottiene solo la scheda Indice); ripetere finché in Esiti, colonna D, c'è l'URL (codice 2 = non ancora creato). Riferimenti: `INFO-PIU-USATE-v1.16.md` nel riservato, `report/`, sezioni 9 e 12 (il brief indicava v1.2: C12); errore #375, mai «non posso creare il Moduli». Il connettore Drive lo usa solo la sessione principale: i subagenti non lo usano.
3. **Tempi:** oggi (02/12) richiesta alle 9:35 e Moduli creato alle 9:37:29. Non si promettono tempi.
4. **Regole del quiz (Nicola):** tutte le crocette con almeno 2 risposte valide; almeno il 25% di domande aperte; niente vero/falso salvo eccezione dichiarata; punteggio di oggi 30% calcoli + 40% spiegazione del procedimento + 30% crocette (se è lo standard: DA CONFERMARE, domanda 8). Lingue: oggi il quiz era solo italiano e la Fabbrica ha dato l'avviso R6; se il quiz va tradotto nelle lingue della classe: DA CONFERMARE (domanda 9). Prima di dire «quiz pronto» con aperte: `python3 strumenti/controlla_quiz_dispensa.py fabbrica/<quiz>.txt <dispensa>.md` (CHECKLIST 06.16).
5. **Consegna a Nicola:** SOLO l'URL, in PRIMA riga, in una casella copiabile con «Account PIAMARTA» scritto prima (R4 3quater); un link per casella. Poi Nicola modifica il post su Classroom e aggiunge il quiz (azione sua). Claude non scrive su Classroom senza «PUBB n».
6. **Prova da scrivere:** «Moduli creato alle HH:MM, letto da Esiti alle HH:MM»; «non provato: apertura del link dal PC di un allievo» se non provato.
7. **NON fare:** dire «non posso creare il Moduli» (#375); dare più cose insieme all'URL; dare l'URL prima che sia in Esiti; promettere tempi; mettere il quiz nel post iniziale senza il via di Nicola (FRAMEWORK-QUIZ 11.5).

## 07 Passo 6: correzione, voti, salvataggio, script per Classroom

Parole di Nicola (02/12/2026): «Poi tu devi controllare i quiz e verificare i risultati, dare un voto, salvare i quiz e alla fine generare la casella di testo con lo script per mettere i voti su Classroom.»

1. **Leggere i risultati** del Moduli dalla Fabbrica (schede Esiti e Risposte). Strumenti esistenti nel riservato `generatori/`, non provati per questo uso: `esiti_quiz_1inf_ora6.py`, `correggi_quiz_3inf.py`, `situazione_quiz.py`. Quale usare ora: da cercare e provare prima; se nessuno va bene lo si dice.
2. **Controllare sul dato vero** (R9.2): confronto con la fonte; le aperte le corregge Claude secondo le regole di Nicola (30% calcoli, 40% procedimento, 30% crocette, se confermato); i conteggi con fonte e ora (R7.1). Le aperte con punti si contano a parte (#315).
3. **Voto:** scala 40-80 con il conto scritto (R8.3). Regola di oggi: voto = 40 + 40 x punti/100. Se vale per tutte le lezioni: DA CONFERMARE (domanda 8). Il voto lo decide il docente (FRAMEWORK-LEZIONE 04.4); prima di dare i voti: lista in ordine alfabetico per cognome con TUTTI i presenti (#429); gli assenti non hanno voto.
4. **Salvare i quiz** (risposte e voti) nel RISERVATO con COGNOME, mai nel pubblico (R1). Dove, con quale nome: `CHECKLIST-LEZIONE.md` 04.5 (`strumenti/archivia_prova.py`, COMPLETO prima di dire «archiviato») e `report/AAAA-MM-GG/`.
5. **Script per i voti su Classroom:** in UN solo riquadro di codice, in FONDO al messaggio, i passi tutti prima (R4 3ter); Apps Script, account PIAMARTA. Modelli nel riservato: `report/2026-12-01/VOTI-A-CLASSROOM-1INF-ora2.gs` (imposta solo `draftGrade` e `assignedGrade`; non consegna, non restituisce; `DRY_RUN` true = prova; richiede il servizio Classroom API) e `generatori/test_voti_a_classroom.js` (prova locale). Nel brief il modello era indicato come `VOTI-A-CLASSROOM-1INF-1-12-v1.0.gs`: quel file non esiste, esiste la `.md` con quel nome (C12). Lo lancia Nicola (azione sua).
6. **Non provato:** lo script del 01/12 non fu eseguito; il nome del corso e il titolo del compito nel modello sono «non provato su Classroom». Il nuovo script va scritto «non provato» finché Nicola non lo esegue in prova (`DRY_RUN`).
7. **NON fare:** scrivere su Classroom (solo script lanciato da Nicola); dare due scale di voto (#439); lasciare fuori un presente (#429); mettere cognomi nel pubblico; dire «voti inseriti» senza prova (R7).

## 08 Passi ancora da dettagliare

Solo il file integrativo (esercizi): esercizi per gli allievi SENZA soluzioni; soluzioni in file SOLO DOCENTE (REGOLE-NOSTRE 2.3). Dove si colloca nella sequenza: DA CONFERMARE (domanda 10). Firma del registro entro le 14:05 (R5.1); dopo la lezione `ARGOMENTI-SVOLTI-2026-27.md` e bacheca (#444).

## 09 Cosa NON fare, in sintesi (errori già fatti)

| Errore | Numero |
|---|---|
| Titolo registro troppo lungo (78 caratteri, troncato) | #434 |
| Titolo del pacchetto diverso da quello firmato | #442 |
| PDF lavagna e kit in ritardo, colori e cornici sbagliati | #438, #423, #432 |
| Compito sviluppato per analogia, non chiesto | #441 |
| Bacheca ferma alla proposta vecchia | #444 |
| «Non posso creare il Moduli» | #375 |
| Voci dell'Allegato A da aggiungere | #223 |
| Foto o colori citati senza la voce scritta | #428 |
| «Nome I.» usato come codice allievo | #433 |
| Voti: due scale invece del voto chiesto | #439 |
| Dispensa con esercizi «scrivi» senza esempio | #328 |

## 10 Spunta (vale per ogni lezione, da usare con `CHECKLIST-LEZIONE.md`)

| N. | Cosa | Chi | Fatto |
|---|---|---|---|
| 1 | Argomento previsto scelto da Nicola; cose indipendenti dall'argomento pronte | Nicola, Claude | [ ] |
| 1b | Argomento effettivo fissato dopo frontale e foto; titoli registro (max 65), kit, quiz/compito, dispensa fissati; cascata fatta | Nicola, Claude | [ ] |
| 2 | Punti guida di Nicola, oppure proposti e marcati «da confermare» | Nicola, Claude | [ ] |
| 3 | PDF lavagna consegnato prima della campanella (o saltato da Nicola) | Claude | [ ] |
| 4 | Foto verificate, in serie, numeri ricalcolati | Claude | [ ] |
| 5 | Dispensa in bozza, consegnata solo dopo la richiesta | Claude | [ ] |
| 6 | Controlli leggibilità e PDF passati | Claude | [ ] |
| 7 | Kit Classroom consegnato (turno pulito, lingue giuste), poi quiz: solo l'URL a Nicola | Claude | [ ] |
| 8 | Quiz corretto, voti con il conto, salvati nel riservato, script voti in un riquadro | Claude | [ ] |
| 9 | Bacheca aggiornata; firme entro le 14:05 | Claude, Nicola | [ ] |

## 11 Conflitti trovati tra i documenti (NON risolti)

Ogni punto: dove dicono cose diverse. Decide Nicola.

1. **C1, quando si fa il quiz.** `FRAMEWORK-QUIZ.md:68` («a metà ora, dopo il primo risultato») e `:70` (8 domande, 4 minuti, soglia 6) contro `FRAMEWORK-QUIZ.md:130` (verso la fine dell'ora, a segnale del docente), `GUIDA-MESSAGGI-AL-DOCENTE.md:135` (verso la fine) e la scaletta di Nicola del 02/12 («alla fine»).
2. **C2, punteggio del quiz.** `FRAMEWORK-QUIZ.md:127` (solo le chiuse hanno punti, le aperte senza punti e senza soglia) contro la regola di Nicola del 02/12 (30% calcoli, 40% spiegazione, 30% crocette); in più `FRAMEWORK-QUIZ.md:70` (soglia 6 su 8).
3. **C3, tipi di domanda.** `FRAMEWORK-QUIZ.md:126` (6 aperte su 10, «più aperte che chiuse», un vero/falso insidioso) contro le regole di Nicola del 02/12 (aperte almeno 25%, niente vero/falso salvo eccezione, crocette con almeno 2 giuste).
4. **C4, lunghezza del titolo del registro.** «Circa 40 caratteri» in `CLAUDE.md:92` (R5.2), `FRAMEWORK-LEZIONE.md:67` e `:114` contro «al massimo 65» in `CLAUDE.md` sezione 02bis punto 1.
5. **C5, codice allievo nelle pagine.** «Nome I.» in `FRAMEWORK-LEZIONE.md:37` e `FRAMEWORK-QUIZ.md:33` e `:49` contro «COGNOME, mai Nome I.» in `CLAUDE.md` 02bis punto 2 (#433).
6. **C6, «Pubblico o vuoi vederlo prima?».** `FRAMEWORK-LEZIONE.md:20` e `:78` la prevedono; `CLAUDE.md` R2 pubblica solo con «PUBB n» e al capitolo 05 punto 1 la dà come tolta in v2.0. Inoltre `FRAMEWORK-LEZIONE.md:20` («prima la teoria, poi il compito») contro `CLAUDE.md` R2.7 (non blocca PUBB n).
7. **C7, ordine dei pezzi dell'ora.** `GUIDA-MESSAGGI-AL-DOCENTE.md:132-135` (03quater: dispensa docente per prima, poi foto, poi pacchetto, poi quiz) e `:167-173` (03septies: titolo, pacchetto, link quiz, PDF risposte) contro la scaletta di Nicola (PDF lavagna, foto durante la frontale, dispensa a richiesta, file integrativo, Moduli) descritta nel capitolo 01.
8. **C8, quando si consegna il kit.** `INFO-PIU-USATE-v1.16.md:161` nel riservato, `report/` (kit almeno 15 minuti prima dell'ora) contro `GUIDA-MESSAGGI-AL-DOCENTE.md:133` (titolo e oggetto non si danno fino alle foto della lavagna).
9. **C9, formato dei messaggi con file.** `GUIDA-MESSAGGI-AL-DOCENTE.md:153-163` (03sexies: «niente altro testo») e `:177-182` (03octies: due kit, rosso e verde) contro `:198-208` (03nonies, che le sostituisce «dove in conflitto»); `:208` dice che i controlli automatici non sono ancora allineati. Quale riga valga punto per punto non è chiaro.
10. **C10, parola «lavagna».** `FRAMEWORK-LAVAGNA.md` indica la pagina con disegni che fanno gli ALLIEVI; il «PDF lavagna» (passo 1, #438) è un documento per Nicola. Servono due nomi diversi.
11. **C11, prove per quadrimestre.** `FRAMEWORK-LEZIONE.md:79` («3-4, il minimo è 2») contro `CLAUDE.md` R5.5 («almeno 3»).
12. **C12, nomi dei file citati nel brief.** Nel brief era `INFO-PIU-USATE-v1.2.md`; l'ultima è `INFO-PIU-USATE-v1.16.md` (riservato, `report/`, sezione 9 a riga 151). Inoltre il modello dei voti era indicato come `VOTI-A-CLASSROOM-1INF-1-12-v1.0.gs`: esiste `VOTI-A-CLASSROOM-1INF-ora2.gs` (e la `.md` v1.0).
13. **C13, due numerazioni della scaletta.** Scaletta a 6 passi di Nicola (tematiche, frontale, foto, dispensa, integrativo, Moduli) contro i suoi «punto 1/2/3» (PDF lavagna e frontale; foto e dispensa; kit Classroom), con quiz e correzione descritti dopo il «punto 3» che «finisce così». Riportate entrambe nel capitolo 01; non scelgo.
14. **C14, bangla per la 3INF.** Versione A, `CLAUDE.md` R6 (tabella): «italiano, più una riga in bangla sotto ogni frase solo per l'allievo del PC 14» (stessa cosa in `CHECKLIST-LEZIONE.md:14` e `FRAMEWORK-QUIZ.md` capitolo 05 punto 5). Versione B, Nicola 02/12: «3INF anche il Bangla come secondo titolo». Non risolto: domanda 6.

## 12 DA CONFERMARE (domande a risposta breve per Nicola)

Passo 1-3:

1. **Quanti disegni** deve avere il PDF lavagna? (uno per punto guida? un massimo?)
2. Se non dai punti guida, va bene che li proponga io dall'Allegato A, marcati «proposti da Claude, da confermare»?
3. **Quanti minuti prima** della lezione vuoi il PDF lavagna?
4. **Come ti mando le foto** e dove le salvo? (nel riservato in `foto-lezioni/`, oppure altrove)
5. La dispensa per gli allievi della 1INF deve avere anche arabo e cinese, o solo italiano?

Passo 4-6:

6. **Bangla 3INF:** va anche nel titolo e in tutto il testo (per tutta la classe), oppure solo una riga sotto ogni frase per il PC 14 come in R6?
7. Il quiz si aggiunge **modificando il post del kit** (come hai detto) oppure è un post separato?
8. Il punteggio 30% calcoli + 40% procedimento + 30% crocette e il voto = 40 + 40 x punti/100 valgono per **tutte** le lezioni, o solo per oggi?
9. Il quiz va **tradotto** nelle lingue della classe (1INF tre lingue), o resta in italiano?
10. Dove va il **file integrativo** (esercizi) nella sequenza, e si fa sempre?
11. Con quali parole mi dici che l'argomento è diventato EFFETTIVO (dopo frontale e foto)? E il PDF lavagna provvisorio lo rifaccio se l'argomento cambia?

Altre voci già marcate nel testo: immagini del PDF lavagna disegnate da noi come in `FRAMEWORK-LAVAGNA.md` (capitolo 03 punto 3.6); ordine della scaletta (C7, C13); dove si salvano i quiz corretti.

## 12bis LEZIONE STANDARD 2: compito con Google Documenti invece del quiz

Richiesta del Gestore su indicazione di Nicola (02/12/2026). Stessa lezione standard, con una sola differenza.

1. **Passi 1-4 identici** alla lezione standard (capitoli 02-05): argomento previsto, PDF lavagna, frontale; foto e dispensa in bozza; dispensa in PDF; kit Classroom. Vale tutto il capitolo 00ter (previsto/effettivo).
2. **Passo 5 diverso:** invece del quiz su Moduli, un **compito con Google Documenti** da consegnare su Classroom. Mentre gli allievi lavorano, Claude prepara il modello del documento e il testo del compito; Claude dà a Nicola il necessario per modificare il post, come per il quiz (un solo elemento per messaggio, in prima riga, link con account PIAMARTA/PERSONALE scritto prima, R4 3quater). Come si crea il documento-modello e dove va il link: DA CONFERMARE; non risulta uno strumento come `crea_quiz_fabbrica.py` per i Documenti (non cercato a fondo): **da costruire o da fare a mano**.
3. **Passo 6 (correzione e voti)** adattato: lettura delle consegne su Classroom, controllo sul dato vero (R9.2), voto, salvataggio nel riservato con COGNOME, script dei voti su Classroom in un solo riquadro (modello `report/2026-12-01/VOTI-A-CLASSROOM-1INF-ora2.gs`, non provato; Nicola lo lancia).
4. **Regole di Nicola sul punteggio:** nessuna dichiarata per questo compito; quelle del quiz (30/40/30, 25% aperte) non si estendono (R7.6).
5. **DA CONFERMARE per la LEZIONE STANDARD 2** (domande 12-16, a risposta breve):
   12. **Chi crea il modello** del Documento Google: lo creo io (e come, da quale account: PERSONALE non è di Nicola) o lo crei tu?
   13. **Lingue** del compito e del modello (1INF tre lingue; 2INF e 4TI italiano; 3INF: vedi C14).
   14. **Punteggio:** quali criteri e quanti punti per ognuno?
   15. **Lettura delle consegne:** le leggo io su Classroom (strumento esistente non provato: `classroom.compiti`, `controlla_classroom.py` nel riservato) o me le dai tu?
   16. **Scala dei voti:** 40-80 come per il quiz, con quale formula?
6. **NON fare:** usare il punteggio del quiz senza conferma; scrivere su Classroom senza «PUBB n»; mettere nel modello soluzioni; dire «consegne lette» senza fonte e ora (R7).

## 13 Non provato

Nessuno strumento citato è stato eseguito per scrivere questa bozza. Non letti per intero: `leggi_fabbrica.sh`, `crea_quiz_fabbrica.py`, `esiti_quiz_1inf_ora6.py`, `correggi_quiz_3inf.py`, lo script `.gs` oltre l'intestazione e `test_voti_a_classroom.js` (esistenza verificata, contenuto no). Lo script del 01/12 non fu eseguito. Non riletti: `MODUS-OPERANDI.md`, `GUIDA-STRUMENTI-E-FILE.md`, `REGOLE-COSTRUZIONE-TEORIA.md`, `PROSSIME-LEZIONI.md`; di `METODOLOGIA-CORSO.md` e `REGOLE-NOSTRE-CLAUDE-NICOLA.md` solo i capitoli citati. Il PDF di questo file non esiste ancora (R11.2: MD + PDF quando la bozza diventa versione).

## 14 Registro delle versioni

1. **v0.3 BOZZA (02/12/2026):** correzione di Nicola (argomento previsto e argomento effettivo): nuovo capitolo 00ter, passo 0 ridotto a ciò che non dipende dall'argomento, conflitto C15, domanda 11; nuovo capitolo 12bis LEZIONE STANDARD 2 (compito con Google Documenti), domande 12-16.
2. **v0.2 BOZZA (02/12/2026):** aggiunto il capitolo 00bis (passo 0, presenze e recuperi, CANCELLO, bacheca) con, per ogni punto, il controllo che esiste e quello da costruire; nient'altro cambiato.
3. **v0.1 BOZZA (02/12/2026):** prima bozza, dalla scaletta e dai passi 1-6 dati da Nicola il 02/12/2026 (PDF lavagna e frontale, foto e dispensa, kit Classroom, quiz con la Fabbrica, correzione e voti); file integrativo da dettagliare.
