# 00 Checklist della lezione (dal registro degli errori)

**Versione 2.12** — 09/12/2026 (v2.12: §02 punto 2, in chat COGNOME e nome, mai il solo cognome, CLAUDE.md v2.14, #463; prima v2.11: §06 punto 15, rimando alla sintesi sull'Allegato A; prima v2.10: §04 punto 5, 17/11/2026) — documento interno del docente e di Claude

Nicola, 26/10/2026: «finite le lezioni, mettiti a rivedere tutti gli errori e correggi la situazione». Ho riletto tutte le voci di `REGISTRO-ERRORI-CLAUDE.md` (dal #1 al #124) e le ho trasformate in una lista di controlli, nell'ordine in cui servono durante la giornata. Ogni controllo porta il numero dell'errore da cui nasce. Si legge prima di ogni lezione, insieme alle 11 regole di `CLAUDE.md` (v2.2 del 06/11/2026). Dove un punto di questa lista dice una cosa diversa da R1-R11, valgono R1-R11.

Controlli automatici (28/10/2026): una parte di questa lista la fanno da soli gli hook di Claude Code (dal 04/11/2026: cosa bloccante in prima riga, ordine copia/incolla, «pubblicato» solo con VERDE, link solo dopo PUBBLICATO, orario quando il docente nomina un'ora; niente cognomi nei commit e nei push del pubblico; massimo 8 comandi per turno); come funzionano e quando valgono in `.claude/hooks/LEGGIMI-controlli.md`. Dal 28/10/2026 sera `MAPPA-REGOLE-CONTROLLI.md` dice per ogni voce del registro quale controllo la copre (A automatico, B passo notturno, C superata, D scoperta); la Chat del giorno esegue ogni notte i passi di `.claude/passi-notturni.md`. Per le voci D questa lista resta l'unico controllo.

> **Nota:** una regola sola non basta: questo elenco esiste perché il 26/10 ho ripetuto errori già scritti (#105, #110, #112, #89). Da ora la checklist si spunta davvero, punto per punto, e nel resoconto di fine lezione si scrive quali controlli sono saltati.

## 01 Il giorno prima o prima della campanella

1. Rileggo le 11 regole di CLAUDE.md e questo file; controllo la classe, l'orario e la materia di ogni ora in `orario/` (#98, #119).
2. Lingue della classe: 1INF italiano, arabo e cinese; 2INF solo italiano, ogni pagina passa da `strumenti/solo_italiano.py`; 3INF italiano più la riga in bangla solo per il PC 14; 4TI italiano (#49, #82, #119).
3. Rileggo gli annunci, i compiti e `ARGOMENTI-SVOLTI-2026-27.md` degli ultimi giorni: niente lezioni già fatte (#99).
4. Preparo le pagine del giorno: il cruscotto unico della classe a indirizzo fisso (es. `docs/1inf/`), il percorso dei ragazzi, la casella dell'assistente, il giro automatico ogni 2 minuti durante le consegne (#71, #75, CLAUDE.md R8 e R9). Ordine fisso (R10.0): prima i titoli (registro e Classroom), poi il docente sceglie, poi preparo solo la proposta scelta, con il piano di deploy provato e il pacchetto per il post a mano; si pubblica solo l'ora in corso con PUBB n.
5. Controllo che ogni consegna abbia UN bottone che consegna davvero; mai «copia, apri, incolla» (#81, #62, R9.5).
6. Ogni passo per i ragazzi è un'azione che si vede sullo schermo, pensata per un dodicenne; il primo risultato visibile nel controllo arriva entro 10 minuti; niente ricerche sul PC se si può fare su GitHub (#110, #123).
7. Ogni controllo automatico che dà punti è protetto dagli abusi e non è più rigido dello scopo della lezione (#116, #123; il 26/10 il controllo voleva un nome di cartella preciso).
8. Ritmo dello script (v8.3): ogni 5 minuti di norma, ogni minuto solo durante le consegne, spento senza lezione; i comandi eseguiti si archiviano subito in `comandi/archivio/`; pochi comandi, solo se servono (#125). Battito dello script: meno di 3 minuti, provato con un comando del ponte, altrimenti «NON VERIFICATO» e piano B (#82, #88, #104).
9. Audit di tutte le pagine, anche del docente, bottone per bottone, sul telefono: `node --check` sugli script e prova nel browser (#75, #80, #118).
10. Ogni esercitazione Lazarus si consegna SEMPRE con unit1.pas + screenshot del programma che gira (Nicola, 29/10/2026): la pagina ha il passo di consegna di tutti e due i file e il cruscotto ha le colonne «.pas» e «screenshot».
11. Per ogni cosa c'è il piano B, già pronto e provato (Nicola, 29/10/2026): consegna, quiz, cruscotto, percorso facilitato; la pagina dei ragazzi mostra «Se il bottone non funziona: …».

## 02 Pubblicare

0. Su Classroom si pubblica solo dopo «PUBB n» (n = ora della giornata, 1 = 8-9 … 6 = 13-14), un'ora per volta; se dopo il controllo il compito non è PUBLISHED, prima riga «PUBB n NON riuscito: pubblica a mano» e il pacchetto (CLAUDE.md R2).
1. Prima di creare un compito leggo i compiti del giorno della classe (`classroom.compiti`): se il docente ha già pubblicato, gli do solo il testo da aggiungere (#89, #93, #121).
2. Pubblicare = pagina + compito + annuncio «OGGI FATE SOLO…». Dico «pubblicato» solo dopo aver visto lo stato «PUBLISHED» di Classroom e il sito con «PUBBLICATO» (#79, #94, #105, #120).
3. Scadenza: il compito del mattino su Classroom si pubblica SENZA scadenza (CLAUDE.md R2, 28/10/2026); l'audit notturno segnala come errore un compito in coda con la scadenza. Prima valeva la campanella dell'ultima ora (#97, #122): superata.
4. Un solo compito per ora (titolo «G/M Ora N», solo il lavoro di quell'ora, R2.4.2) e un annuncio «OGGI…» per classe e per giorno; un annuncio sbagliato si corregge, non se ne aggiunge un altro (#93, #107). Prima valeva «un solo compito al giorno»: superato da R2 e R10.3.
5. Nei testi per Classroom: titoletti in maiuscolo, una riga per passo, nomi dei bottoni copiati dalla pagina vera (errore del 05/10 in 3INF, #106).
6. Prima di scrivere «pubblicato», «è tutto pronto», «è online», «possono cominciare» per una classe lancio `python3 /home/user/corso-informatica-riservato/generatori/verifica_lezione.py <CLASSE>` (Classroom vero via ponte + pagina pubblicata) e lo dico solo se stampa VERDE, entro 15 minuti; l'hook `controllo-messaggio.py` blocca il messaggio altrimenti (#63, #83, #104, #105, #115, #120, #127, #128, #135).

## 03 Durante la lezione

1. Le domande all'assistente si leggono e si risolvono a ogni giro; domande e risposte stanno nel cruscotto; in chat una riga sola, e in prima riga solo una domanda che è una criticità (CLAUDE.md R8, #123, #124).
2. In chat: risposte corte, gli allievi con COGNOME e nome (mai il solo cognome, R1.4 v2.14), i testi da copiare nei riquadri, un'azione per riga (#56, CLAUDE.md R4 e R7).
3. Ogni schermata Veyon va subito nel cruscotto; «fuori lezione» solo quando lo schermo mostra chiaramente un'altra attività (#73, #109).
4. Uscite: ora di uscita e di rientro; dopo 5 minuti senza rientro è una criticità nel bottone rosso e in prima riga (CLAUDE.md R8).
5. Durante la lezione NON spingo sul riservato più del necessario: salvo in locale e spingo a fine ora; le consegne dei ragazzi passano dallo stesso repository (#112, #124).
6. Prima di dire «fatto», «risolto» o «c'è» controllo la prova nel repository o su Classroom (#63, #83, #115).
7. Quando Nicola chiede di scrivere un errore, lo scrivo subito e do il numero (#113).
8. Firma del registro entro le 14:05: prima si legge `FIRME-REGISTRO-2026-27.md`; si ricorda solo un ora che lì non risulta firmata, una volta sola (#52, #87, #96, #137).

## 04 Dopo la lezione

1. Fotografia di fine lezione dei repository e del cruscotto, nel riservato (R8.8: i dati si storicizzano nel riservato).
2. Voti: tutti i presenti, da 40 a 80, con il conto scritto, controllati da me sul dato vero prima di darli; i KPI solo dopo il sì di Nicola; prima della stringa per DIDAweb, la Disciplina da scegliere (#95, #98, #117, CLAUDE.md R8 e R9).
3. Argomenti svolti in `ARGOMENTI-SVOLTI-2026-27.md`, legati all'Allegato A, togliendo l'evidenziazione a ciò che è fatto; dopo il 30/10 sull'Allegato A si può solo togliere: se manca la voce esatta si usa la più vicina (R5.2), mai «voce da aggiungere»; per ogni ora di Sicurezza si tengono due righe affiancate, «Dichiarato (Allegato A)» e «Registro (titolo della direzione)», perché i titoli li mette la direzione (06/11/2026); `PROSSIME-LEZIONI.md` aggiornato con le 3 proposte non sviluppate per blocco di ore (CLAUDE.md R5 e R10).
4. Nel resoconto: quali controlli di questa lista sono saltati oggi e perché.
5. Archiviare una prova = una cartella con TUTTO (testo, Moduli, risposte grezze, lavori, voti, indice, LEGGIMI), un solo ZIP, e il controllo di completezza (`strumenti/archivia_prova.py`, riservato) deve dare COMPLETO prima di dire «archiviato» (#351, 17/11/2026; `GUIDA-STRUMENTI-E-FILE.md` capitolo 06).

## 05 Correzioni fatte oggi (26/10/2026)

1. Controllo dei repository della 2INF: conta solo una cartella con un progetto vero; lib, backup e i file che Lazarus rifà sono segnalati; il nome del primo progetto è libero; chi non ha progetti prepara solo il repository (#123).
2. Casella dell'assistente: «Mandata!» solo quando l'invio è partito (#124).
3. Cruscotto unico con il calendario e i giorni salvati: allievo o docente con la password (richiesta di Nicola).
4. Regola della scadenza riallineata: #97 e #122 dicevano due cose diverse; vale il punto 02.3 di questa lista (dal 28/10/2026: nessuna scadenza, regola 27).

## 06 Controlli nati il 29/10/2026 pomeriggio

1. Un JSON letto da una pagina cambia formato solo aggiungendo campi: i vecchi restano come alias per un giorno (#147).
2. Pagina del docente e pagina dei ragazzi si scrivono nello stesso giro, con lo stesso «generato» (#148).
3. I quiz del giorno si leggono tutti insieme a ogni giro; ogni quiz del giorno ha il suo comando di lettura nella configurazione della situazione quiz (#149).
4. Sicurezza: compito con il quiz e pagina dell'ora dopo pronti prima della lezione (#150).
5. Un conteggio di consegne si rilegge alla fonte prima di consegnare un report e porta fonte e ora (#151).
6. Un'attività automatica si dichiara pronta solo dopo un giro di prova vero (#152); una pagina si dichiara verificata solo sul sito vero con i dati veri, non con «?prova=1» (#153).
7. Prima di chiedere al docente presenze o voti si guarda nei file del giorno (#154).
8. Nessuna pagina dei ragazzi dice «alza la mano» o «chiedi al prof» per problemi di contenuto: si scrive all'assistente; la mano alzata solo se il PC non funziona (#171, controllo `alza_la_mano` in `controlli_pagine.py`).
9. Ogni quiz per i ragazzi è un Modulo Google in modalità quiz (forms.crea_quiz), con il link nel compito su Classroom prima di pubblicare; la copia sul sito è solo ripasso e non conta (#173, oggi R9.7; audit: fallisce se nel compito di un quiz manca un link docs.google.com/forms).
10. Prima di accodare o creare un post su Classroom: `bash strumenti/prima_di_pubblicare.sh "<titolo>"` e l'elenco Classroom deve avere meno di 2 minuti; se il post esiste già si modifica, non si crea (#174, oggi R2.4.1).
11. Il codice per i ragazzi si prova nella stessa sequenza dei passi della guida (progetto nuovo, incolla il codice, incolla il form, F9), con UN solo `unit1.pas` + `unit1.lfm` e gli eventi collegati da codice (`AfterConstruction`); se non è provato su un Lazarus vero lo si dice (#175).
12. Titolo di ogni compito nel formato «G/M Ora N: argomento breve» (N = ora della giornata, 1 = 8-9 … 6 = 13-14, R2.1 e #210; prima era «ora della classe», #194: superato), controllato su tutti i compiti del giorno e dei giorni accanto in `classroom.compiti` prima di pubblicare (#194).
13. Prima di preparare un giorno (pagine, post, cruscotti, testi per il registro) l'orario si confronta, ora per ora e classe per classe, con il registro DIDAweb o con lo screenshot del docente; il piano settimanale è solo una proposta e un orario «da confermare» non si usa per preparare (#196, 04/11/2026).
14. La pagina-lezione dei laboratori guidati con quiz rispetta il Framework QUIZ (`FRAMEWORK-QUIZ.md`, capitolo 07): 4 bottoni con link aperti dal sito vero, componente nominato in ogni passo, quiz su Moduli con soglia, consegna con un bottone, ore dopo bloccate, un solo indirizzo nel post Classroom, nessun segnaposto rimasto.
15. Allegato A e Sicurezza (06/11/2026, #223): dopo il 30/10 l'Allegato A si può solo togliere, mai aggiungere; prima di proporre qualunque cosa si leggono `NOTE-DA-DISCUTERE.md` e `COME-SI-AGGIORNA-ALLEGATO-A.md`. Per la Sicurezza i titoli del registro li mette la direzione (non si propongono né si cambiano) e in `ARGOMENTI-SVOLTI-2026-27.md` capitolo 04b ogni ora ha le due righe «Dichiarato» e «Registro». **Prima di ogni lavoro sull'Allegato A (file PFP, voci, colori, evidenziazione, titoli del registro) si rilegge `programmi-ufficiali/2026-27/ALLEGATO-A-REGOLE-SINTESI-v1.0.md`** (regole con file e riga, errori frequenti, contraddizioni; 30/11/2026, #421).
16. Quiz con domande aperte (12/11/2026, #316): prima di dire che il quiz è pronto si lancia `python3 strumenti/controlla_quiz_dispensa.py fabbrica/<quiz>.txt <dispensa>.md`: una domanda aperta non può chiedere ciò che la dispensa dà solo in un passo «facoltativo». Le aperte con punti si contano sempre a parte: «10/14» vuol dire «10 chiuse + aperte da correggere» finché il foglio non dice altro (#315).
17. Dispense e testi per i ragazzi (13/11/2026, #328): prima di consegnare una dispensa si lancia `python3 strumenti/controlla_leggibilita.py <dispensa>.md` e si correggono gli avvisi GRAVI (frasi molto lunghe, esercizio con «scrivi» senza esempio); gli AVVISI si leggono e si correggono quando serve. Non blocca niente da solo.
18. PDF per i ragazzi (13/11/2026, #330, #331): prima di consegnare un PDF si lancia `python3 strumenti/controlla_pdf_ragazzi.py <file>.pdf`: nome del file sicuro (minuscole, cifre, trattini), nessuna nota tecnica nel PDF, pagine non fitte (oltre 150 parole = avviso), copia scaricabile già su origin/main. Il download vero resta non provato da qui: il messaggio lo dice e il PDF si manda anche con SendUserFile.

## Changelog

1. v1.0 (26/10/2026): prima versione, dalla revisione di tutto il registro degli errori.
2. v1.1 (27/10/2026): ritmo dello script e archivio dei comandi eseguiti (#125).
3. v1.2 (28/10/2026): rimando ai controlli automatici (`.claude/hooks/LEGGIMI-controlli.md`).
4. v1.3 (28/10/2026): punto 02.6, verifica della lezione con `verifica_lezione.py` prima di dire «pubblicato».
5. v1.4 (28/10/2026): rimando a `MAPPA-REGOLE-CONTROLLI.md` e ai passi notturni; nuovi controlli automatici (hook del messaggio e prima del push, audit notturno).
6. v1.5 (28/10/2026): punto 02.3 allineato alla regola 27 di `CLAUDE.md`: compito del mattino SENZA scadenza (non più la campanella).
8. v1.7 (29/10/2026): §01 punti 10 e 11, consegna Lazarus con unit1.pas + screenshot e piano B per ogni cosa (Nicola).
7. v1.6 (29/10/2026): §06 controlli nati dagli errori #147-#154 (controllati da `controlla_controlli.py` e dall'hook del messaggio).
9. v1.8 (02/11/2026): §06 punto 9, i quiz sono sempre su Moduli (#173, regola 33).
10. v1.9 (02/11/2026): §06 punto 10, nessun doppione su Classroom (#174, regola 34).
11. v2.0 (02/11/2026): §06 punto 11, il codice per i ragazzi si prova come lo fanno loro (#175).
12. v2.1 (03/11/2026): §06 punto 12, titoli dei compiti nel formato unico (#194).
13. v2.2 (04/11/2026): §06 punto 13, l'orario si confronta con il registro DIDAweb prima di preparare un giorno (#196).
15. v2.4 (04/11/2026): allineata a CLAUDE.md v2.0 (R1-R11): PUBB n, domande nel cruscotto, uscite come criticità, controlli automatici ridotti, 8 comandi per turno, preparazione della sola proposta scelta.
14. v2.3 (04/11/2026): §06 punto 14, la pagina rispetta il Framework QUIZ (`FRAMEWORK-QUIZ.md`).
16. v2.5 (06/11/2026): allineata a CLAUDE.md v2.2: 01.4 ordine fisso R10.0; 02.4 un compito per ora; 04.3 Allegato A solo togliere, Sicurezza in doppia modalità; §06 punto 12 (N = ora della giornata) e punto 15 (Allegato A e Sicurezza); rimandi alle vecchie «regola N» sostituiti con R2, R8, R9. Regola Sicurezza del docente 06/11/2026 in attesa di R5.2bis in `CLAUDE.md`.
17. v2.6 (12/11/2026): §06 punto 16, controllo quiz-dispensa (#316) e aperte a parte (#315).
18. v2.7 (13/11/2026): §06 punto 17, controllo di leggibilità delle dispense (#328).
19. v2.8 (13/11/2026): §02 punto 2, in chat solo il COGNOME (CLAUDE.md v2.11).
20. v2.9 (13/11/2026, audit del pomeriggio): §06 punto 18 sui PDF per i ragazzi.
21. v2.10 (17/11/2026): §04 punto 5, archiviare una prova: tutto in una cartella, un solo ZIP, COMPLETO prima di dire archiviato (#351).
22. v2.11 (30/11/2026): §06 punto 15, rimando a `programmi-ufficiali/2026-27/ALLEGATO-A-REGOLE-SINTESI-v1.0.md` (richiesta del docente: «tutte le volte sbagli»).
23. v2.12 (09/12/2026): §02 punto 2, COGNOME e nome in chat (CLAUDE.md v2.14, decisione del docente, errore #463).
