# 00 Allegato A: le regole in sintesi (da rileggere prima di ogni lavoro sull'Allegato A)

**Versione 1.1** — 30/11/2026, 17:40 — Area Docente (v1.1: la regola dei colori ora dice «conta solo evidenziato o non evidenziato» e l'ambito della rimozione è solo il 2026-27, decisioni del docente del 30/11/2026 ore 17:12 e 17:17; corretti il punto 4 di «In breve», la regola 5 dei Colori, la 6 e le contraddizioni D1-D3; la v1.0 resta com'è). Nessun nome di allievo, nessun dato riservato. Richiesta del docente, 30/11/2026: «Rileggi tutti i file nel repo che parlano dell'allegato A, tutte le volte sbagli.» Questo è l'UNICO documento di sintesi: in caso di dubbio si apre il file di origine indicato accanto a ogni regola. Se questo file dice una cosa diversa da `CLAUDE.md` (R1-R11), vale `CLAUDE.md`.

> **Come si cita:** `FILE:riga` = numero di riga del file al 30/11/2026 (dopo le note «superato» aggiunte ad `AUDIT-ALLEGATI-A-2026-27.md` v0.3 e a `programmi-ufficiali/README.md` v0.7). I file del riservato sono scritti con il percorso completo `/home/user/corso-informatica-riservato/...`; chi non li ha non può controllarli. Tutto ciò che non ho potuto provare è scritto «non provato».

## 00 In breve (le 8 cose che contano)

1. L'Allegato A (sigla «PFP» nei nomi dei file della Regione) è UN file Word per corso. Porta più annualità: **«2025-2026» nel nome o nel codice corso NON vuol dire file vecchio** (capitolo 02, regole 1-3).
2. La classe si riconosce dal **codice corso** e dalla **tabella «Annualità»**, mai dal numero «PFP n» nel nome (regola 3).
3. Dopo il 30/10 si può solo **TOGLIERE**. Mai aggiungere. L'unica eccezione usata è lo spostamento di «Etica professionale» della 4TI (regole 6-7).
4. **Colori: conta solo se una riga di Regge è EVIDENZIATA o no** (decisione del docente, 30/11/2026, 17:12): giallo, verde e altri colori sono equivalenti; senza evidenziazione = svolto e segnato sul registro; evidenziata = da fare o non ancora provata sul registro. **Ambito dell'operazione di togliere (17:17): solo le righe di Regge dell'anno in corso (2026-27)**; il verde degli anni scorsi resta com'è, la risposta al coordinatore su quel punto è sospesa. Il rosa non esiste più (regola 5). Procedura: `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.7.
5. La fonte è sempre il **file più recente della scuola** (account PIAMARTA), mai una nostra copia (regole 8-9).
6. Sicurezza: gli argomenti li mette la direzione e fa fede il registro (regola 10).
7. Non si presume niente: blocco, materia, classe, file giusto si CHIEDONO con UNA domanda (regola 15).
8. Prima di proporre qualunque cosa sull'Allegato A si leggono `NOTE-DA-DISCUTERE.md` e `COME-SI-AGGIORNA-ALLEGATO-A.md` (`CLAUDE.md:92-96`).

## 01 Che cos'è e com'è fatto

1. **Che cos'è.** L'Allegato A è il documento che la scuola dà alla Regione per dire che cosa si fa in ogni competenza di ogni classe. Non è una Bibbia fissa: è la storia reale degli argomenti di quella classe (`programmi-ufficiali/README.md:15-18`). Per Nicola è anche il posto dove «la Regione e gli enti leggono per sapere che cosa facciamo» (`GUIDA-STRUMENTI-E-FILE.md:100`).
2. **PFP.** È la sigla dei file della Regione («ALLEGATO A PFP 1…4»); nei file letti non ha altro significato (`/home/user/corso-informatica-riservato/report/2026-11-30/VERIFICA-PFP-ALLEGATO-A-v1.0.md:3`). Che cosa significhi per esteso: non provato.
3. **Quattro file Word, uno per corso.** PFP Operatore informatico (1INF, 2INF, 3INF) e PFP Tecnico informatico (4TI). Il Word 4TI del 02/11 ha 17 tabelle (`/home/user/corso-informatica-riservato/report/2026-11-18/ALLEGATO-A-4TI-VOCI-INFORMATICA-DI-BASE-v1.1.md`, capitolo 2).
4. **Il corso è un TRIENNIO unico.** La II annualità prosegue la I, la III prosegue I+II; le classi 2 e 3 di quest'anno sono coorti già avviate: si compila la colonna dell'annualità corrente (`MIE-PARTI-ALLEGATO-A.md:10-16`). La 4TI è a sé (IV anno, un'annualità sola) (`AUDIT-ALLEGATI-A-2026-27.md:16`). Un dubbio parcheggiato (unico triennio 1-2-3 oppure blocchi 1-2 e 3-4) resta da chiarire da Nicola (`MIE-PARTI-ALLEGATO-A.md:18-22`).
5. **Prima tabella: «Annualità / A.F. / I.D. Corso / I.D. Sezione / n. int.»**, una riga per annualità. Esempio letto sul Word del 02/11 della 2INF: I 2025-2026 (sezione 145031), **II 2026-2027 (sezione 190566)**, III 2027-2028 vuota, corso 55328 (`strumenti/annualita_pfp.py`, lanciato il 30/11).
6. **Poi una tabella per competenza**, con le righe «Abilità / Conoscenze» e sotto una casella «Argomenti» divisa per annualità («I Anno», «II Anno», «III Anno»; per la 4TI «IV Anno»). Le nostre voci stanno nella casella «Argomenti» dell'annualità corrente, sotto l'etichetta **«Regge»** in grassetto, con i moduli e le sotto-voci (`PROGRAMMI-DI-MASSIMA-2026-27.md:7-24`).
7. **Numeri delle competenze (letti sui Word del 02/11).**
   1. Operatore: 1-2 comunicazione, 3 inglese, 4-5 matematica e scienze, 6-7 storico-geografico-giuridico, **8 competenza digitale**, 9 cittadinanza, 10.a e 10.b religione, 11 scienze motorie, **12-14 tecnico-professionali ricorsive** (12 pianificare, 13 manutenzione, 14 sicurezza), **15-17 connotative** (15 installare e configurare, 16 manutenzione di sistemi e reti, 17 elaborazione dati).
   2. 4TI: 1-2 comunicazione, 3 inglese, 4-5 matematica e scienze, 6 storico-giuridico, **7 digitale**, 8 cittadinanza, 9 scienze motorie, 9.b religione, **10 sicurezza**, **13-16 tecnico-professionali** (13 documentazione, 14 implementazione, 15 sicurezza dell'informazione, 16 installare hardware e software). Le competenze 11-12 non ci sono.
8. **Di chi sono le competenze.**
   1. **Regge** scrive solo in: 8 e 12-17 (Operatore); 13-16 (4TI) (`PROGRAMMI-DI-MASSIMA-2026-27.md:22`; `registro-allegati.json`, blocchi `blocchi`).
   2. Le altre sono di altri docenti. Nei file compaiono come etichette Meles, Panaccione (informatica di base), Erba (`programmi-ufficiali/README.md:28`); chi abbia scritto le voci senza etichetta: non provato (`AUDIT-ALLEGATI-A-2026-27.md:25-35`).
   3. Comp. 10 della 4TI (Sicurezza) e comp. 6: non sono di Regge (`/home/user/corso-informatica-riservato/report/2026-11-30/ALLEGATI-A-PIANO-DOPO-MAIL-v1.0.md:15-16`).
   4. Le voci di Sicurezza delle ore le mette la **direzione** (regola 10).
9. **Quattro Word nel repository, tre «generazioni».**
   1. `originali-20261014/`: i file ricevuti il 14/10, non si toccano (`AUDIT-ALLEGATI-A-2026-27.md:19`).
   2. `20261102_ALLEGATO_A__PFP_*.docx`: l'ultimo Word della scuola che abbiamo in repository (02/11).
   3. `consegna/`: file nostri derivati (14/10, 23/11, 30/11 «DA-CONTROLLARE»). Il file 4TI del 23/11 si chiama `…BASE-02-11-NON-CARICARE` (regola 9).
   4. `nuovi-20261130/`: i 4 file del Drive del 30/11 (`…2025-2026_DRIVE.docx`): file di altre coorti o con 2026-27 vuoto (`consegna/20261130_REGISTRO-MODIFICHE-DA-CONTROLLARE_v1.1.md:5-12`).

## 02 Le regole (con file e riga)

### Annualità, file e classe

1. **Le annualità precedenti e il nome «2025-2026» sono normali.** Il file porta più annualità, ognuna col suo anno scolastico: nome del file, «A.F.» di una riga e codice corso possono essere di anni scorsi. Fonte: `COME-SI-AGGIORNA-ALLEGATO-A.md:23` (punto 01.9); `MIE-PARTI-ALLEGATO-A.md:10-16`; `AUDIT-ALLEGATI-A-2026-27.md:14-16`.
2. **L'annualità si legge dalle TABELLE, non dal nome.** La riga «2026-2027» della prima tabella dice dove sono le voci di quest'anno. Strumento: `python3 strumenti/annualita_pfp.py FILE.docx`; lo richiama `controlla_controlli.py` (controllo 11) per ogni docx in `programmi-ufficiali/2026-27/nuovi-*/`. Lo strumento dice i fatti, non decide quale file sia quello giusto. Fonte: `COME-SI-AGGIORNA-ALLEGATO-A.md:23`; `MAPPA-REGOLE-CONTROLLI.md:471` e `:586-588`.
3. **La classe si riconosce dal codice corso, non dal numero «PFP n».** Nel Word del 02/11 «PFP 1» è la 1INF (corso 64486) e «PFP 2» la 2INF (corso 55328); nei file Drive del 30/11 «PFP_1» è il corso 55328 (la 2INF di oggi) e «PFP_2» il corso 45316 (la 3INF). Fonte: `AUDIT-ALLEGATI-A-2026-27.md:11-16` contro `consegna/20261130_REGISTRO-MODIFICHE-DA-CONTROLLARE_v1.1.md:8-11`; `programmi-ufficiali/README.md:38-43` (tabella coorti, «prima» = 55328).
4. **Un file è «l'ultimo della scuola» solo con prova** (ora dell'ultima modifica a scuola, cronologia versioni). Nei docx non c'è autore né modifica tracciata: «non provato se il file Drive è l'ultimo» (`consegna/20261130_REGISTRO-MODIFICHE-DA-CONTROLLARE_v1.1.md:12`).

### Colori

5. **Legenda dei colori (decisione del docente, 14/10 sera; confermata 18/11 e 23/11; CORRETTA il 30/11/2026 ore 17:12 e 17:17).**
   1. **Conta solo evidenziato o non evidenziato.** Giallo, verde o altro colore sono equivalenti (17:12).
   2. **Senza evidenziazione** = parte di Regge 2026/27 già SVOLTA e segnata sul registro; un modulo è senza evidenziazione quando lo sono tutte le sue sotto-voci, «Regge» quando è tutto svolto.
   3. **Evidenziata** = ancora da fare, o non provata sul registro: resta com'è. Per togliere l'evidenziazione a una riga serve che sia FATTA e SEGNATA SUL REGISTRO (classe A della checklist).
   4. **Ambito (17:17): solo l'anno in corso, 2026-27, in tutti i file (1INF, 2INF, 3INF, 4TI).** Il verde delle annualità vecchie (2INF e 3INF) NON si tocca per ora; la risposta al coordinatore su quel verde è sospesa.
   5. Le righe degli altri docenti non si toccano, qualunque colore abbiano; un'etichetta di altro docente evidenziata torna senza colore solo per lo script di calcolo, non nella procedura v1.7.
   6. il **rosa non lo scrive più nessuno** (era il 2026/27 nei file prima del 14/10 sera): compare solo nei vecchi file derivati, che restano storici.
   Fonte: `COME-SI-AGGIORNA-ALLEGATO-A.md:11-16` (descrive lo script di calcolo, dove giallo/bianco/verde hanno ancora nomi diversi) e il punto 01.10 di `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.7; `NOTE-DA-DISCUTERE.md:22`; `programmi-ufficiali/_build/aggiorna_allegati.py:12-13, 60-82`; decisioni del docente del 30/11/2026 riportate dal coordinatore della sessione.
6. **Per il coordinatore (mail del 27/11/2026):** giallo = «da erogare», senza colore = «erogato»; le voci evidenziate degli anni precedenti «dovrebbero essere state tolte a giugno»; alcune competenze le ha evidenziate lui di giallo perché erano senza colore «come se fosse già tutto erogato». Fonte (riservato): `report/2026-11-30/EMAIL-*-ALLEGATI-A-27-11-v1.0.md:15-21` e `ALLEGATI-A-PIANO-DOPO-MAIL-v1.0.md:18`. Il nostro verde (anni scorsi) coincide con ciò che il coordinatore chiede di togliere, ma il 30/11/2026 (17:17) il docente ha deciso di lasciarlo stare per ora: vedi riga D2 del capitolo 04.
7. **Come si toglie l'evidenziazione a una voce svolta.** Non si toglie a mano nel Word: la voce è FATTA nella traccia (`strumenti/argomenti_allegato_a.py segna …`) e si rilancia `evidenzia_da_traccia.py` sul file più recente della scuola. Cambia solo il colore, il testo resta identico, lo strumento scrive un file nuovo in `consegna/` e non sovrascrive mai. Voci «Da chiedere al docente» e Sicurezza lasciate «da decidere»: restano COME SONO (R7.6). Fonte: `COME-SI-AGGIORNA-ALLEGATO-A.md:17-22 e 24`; `/home/user/corso-informatica-riservato/report/INFO-PIU-USATE-v1.16.md:235-239`.
8. **Dopo `evidenzia_da_traccia.py` non si lancia `aggiorna_allegati.py`:** rimette il blocco di Regge da `svolto-2026-27.json`, più indietro della traccia, e farebbe tornare gialle le voci fatte (e rimette il verde degli anni scorsi). Fonte: `COME-SI-AGGIORNA-ALLEGATO-A.md:21`; `ALLEGATI-A-PIANO-DOPO-MAIL-v1.0.md:18` (riservato).

### Solo togliere

9. **Dopo il 30/10/2026 sull'Allegato A si può solo TOGLIERE, mai aggiungere** (scadenza dell'Allegato: 30 ottobre; il punto «si aggiunge entro il 30 ottobre» è scaduto). Se una lezione non ha la sua voce si usa la voce più vicina già presente, lo si dice, e **non si propone mai di aggiungere voci**; ciò vale anche per i testi del registro. Fonte: `CLAUDE.md:92-96` (R5.2); `NOTE-DA-DISCUTERE.md:10-12 e 31`; `CHECKLIST-LEZIONE.md:50 e 77`; `GUIDA-STRUMENTI-E-FILE.md:91`; errore #223 (`REGISTRO-ERRORI-CLAUDE.md:1211-1212`).
10. **Eccezione, una sola, già usata:** il 18/11/2026 alle 14:45 il docente ha SPOSTATO nel Google Doc della scuola il blocco 4TI «Etica professionale» (3 sotto-voci) dalla Competenza 7 alla Competenza 15, casella «IV Anno», nel blocco «Regge», dopo «Sicurezza dell'informazione». Solo spostamento, nessuna voce nuova; i doppioni nelle competenze 13, 14, 16 non si toccano; le righe «Informatica di base» e quelle gialle di altri docenti restano dove sono. Fonte: `NOTE-DA-DISCUTERE.md:33-35` (punti 9.2-9.4; il 9.4 sostituisce il 9.3); `PROGRAMMI-DI-MASSIMA-2026-27.md:22` e modulo 7 di cap. 06.3. Qualunque altra richiesta di aggiungere o spostare voci (per esempio le competenze 2, 4, 6, 10 della mail del coordinatore) richiede una decisione del docente: `ALLEGATI-A-PIANO-DOPO-MAIL-v1.0.md:9-16` (riservato).
11. **Sicurezza (R5.2bis, 06/11/2026).** Gli argomenti delle ore di Sicurezza li mette la **direzione** e **fa fede il registro**: non scrivo né propongo titoli per il registro delle ore di Sicurezza e non cerco voci da aggiungere. L'Allegato A si tiene in **doppia modalità**: «Dichiarato» (le voci dell'Allegato A, comp. 14) e «Registro» (i titoli della direzione), affiancati in `ARGOMENTI-SVOLTI-2026-27.md` capitolo 4b (righe 125-155). Fonte: `CLAUDE.md:97-99`; `NOTE-DA-DISCUTERE.md:32`.

### Titoli e voci

12. **I titoli del registro sono voci dell'Allegato A** di quella classe e della materia di quell'ora, con le stesse parole o riconoscibili a colpo d'occhio, ~40 caratteri. Fonte: `CLAUDE.md:92`; `NOTE-DA-DISCUTERE.md:25-27`; `GUIDA-STRUMENTI-E-FILE.md:91 e 100`.
13. **Dove si cerca la voce, in ordine:** 1) Word più recente della scuola; 2) `registro-allegati.json` e `PROGRAMMI-DI-MASSIMA-2026-27.md` (coincidono riga per riga, controllo del 13/11: `/home/user/corso-informatica-riservato/report/2026-11-18/ALLEGATI-A-RACCOLTA/COMUNI/ALLINEAMENTO-ALLEGATO-A-v1.0.md:16`). `MIE-PARTI-ALLEGATO-A.md` è un estratto STORICO dei PFP 2025/26 (avviso rosso a `:6`): non è l'Allegato A di quest'anno. `allegato-a-2026-27/allegato-a-classe-N.md` (v0.1 del 17/09) non si usa per controllare i titoli (errore #91, `REGISTRO-ERRORI-CLAUDE.md:525-526`).
14. **Una voce svolta solo in parte si DIVIDE in due righe «a» FATTA e «b» DA FARE**; lo stato è FATTO o DA FARE (PARZIALE non esiste più, decisione 20/11). Se non è provato quale parte è stata svolta, non si divide e non si indovina. Una lezione conta solo quando è finita e firmata (`allegato-a-stato/LEGGIMI.md:17`). Fonte: `/home/user/corso-informatica-riservato/report/INFO-PIU-USATE-v1.16.md:238`.

### Consegna e account

15. **Flusso di Nicola** (tutto sull'**account PIAMARTA**, `CLAUDE.md:77` R4 3bis): 1) scarica dalla scuola il file più recente e guarda l'ora dell'ultima modifica; 2) lo manda in chat; 3) Claude lo rimanda con la parte di Regge aggiornata; 4) prima di ricaricarlo guarda di nuovo l'ora: se è cambiata non ricarica e riparte dal passo 2; 5) dopo il caricamento lo riscarica e lo manda: risposta «TUTTO A POSTO» o che cosa non va. Si ricarica come NUOVA VERSIONE DELLO STESSO FILE nel Drive della scuola, cartella PFP («Gestisci versioni»). Fonte: `COME-SI-AGGIORNA-ALLEGATO-A.md:28-37`; `registro-allegati.json:698`.
16. **Il Word della scuola è la fonte; nessun Word generato o caricato da noi se non dopo il controllo dell'ora.** Per la 4TI il Word del 23/11 è fatto sul file del 02/11, ha ancora «Etica professionale» nella Comp. 7 e NON va caricato; va rifatto sul file attuale della scuola (Google Doc del 18/11). Fonte: `COME-SI-AGGIORNA-ALLEGATO-A.md:22`; `NOTE-DA-DISCUTERE.md:35`; `VERIFICA-PFP-ALLEGATO-A-v1.0.md:3.1` (riservato).
17. **I file «DA-CONTROLLARE» del 30/11 (2INF e 3INF) non sono stati caricati su Drive.** Hanno solo il verde tolto (85 e 80 righe), nessun testo cambiato. Nei file Drive il verde non c'è e la colonna 2026-27 è vuota: rimettere la parte di Regge sarebbe AGGIUNGERE (serve la decisione del docente). Fonte: `consegna/20261130_REGISTRO-MODIFICHE-DA-CONTROLLARE_v1.1.md:21-26`.
18. **Link e file sempre con l'account scritto prima** e in una casella copiabile (R4 3quater). Il link del Google Doc dell'Allegato A non risulta in `report/LINK-UTILI.md` del riservato (ricerca del 30/11: nessuna riga «allegat»); se serve lo si chiede una volta e lo si salva lì (`CLAUDE.md`, R4 3quater).

### Metodo

19. **NON PRESUMERE, CHIEDI** (R7.6): blocco, materia, classe, file giusto, ora di un dato si chiedono con UNA domanda e le alternative, dopo aver letto `NOTE-DA-DISCUTERE.md`. Fonte: `CLAUDE.md:126`; errore #371 (`REGISTRO-ERRORI-CLAUDE.md:1973-1976`).
20. **Ogni tanto si chiede a Nicola di aggiornare i documenti ufficiali** (R5.4, `CLAUDE.md:102`) e a fine anno si produce il «programma svolto» per area e annualità, letto dal registro DIDAweb (`programmi-ufficiali/README.md:55`).
21. **Almeno 3 prove per quadrimestre su Classroom** è un'altra regola (R5.5) e non c'entra con l'evidenziazione dell'Allegato A.

## 03 COSE CHE SI SBAGLIANO SPESSO (e come evitarle)

| N. | Errore commesso | Come si evita | Origine |
|---|---|---|---|
| 1 | Dire che un file PFP è «dell'anno scorso» dal nome «2025-2026» o dal codice corso | Si lancia `annualita_pfp.py`: si dice il fatto («la riga 2026-27 ha codici vuoti / 0 righe») e mai «file vecchio» | #421, `REGISTRO-ERRORI-CLAUDE.md:2140-2144`; regole 1-2 |
| 2 | Scambiare «PFP 1» per la 1INF | Si legge il codice corso nella prima tabella (regola 3) | `AUDIT-ALLEGATI-A-2026-27.md:11-16` contro `REGISTRO-MODIFICHE…:8-11` |
| 3 | Dire «manca la voce» guardando un file vecchio (allegato-a-classe v0.1, MIE-PARTI) | Si guarda prima il Word della scuola, poi `registro-allegati.json` e `PROGRAMMI-DI-MASSIMA`; MIE-PARTI è storico | #91 (ISO/OSI c'era), #189 («Servizi DHCP e DNS» della 2INF c'è, modulo 7, Comp. 16, `PROGRAMMI-DI-MASSIMA-2026-27.md:211`) |
| 4 | Proporre di AGGIUNGERE voci o titoli | Dopo il 30/10 solo togliere: «voce più vicina» e lo dico | #223, #224; regola 9 |
| 5 | Dare per scontati blocco e materia (per esempio «Informatica di base») | UNA domanda con le alternative; leggere prima NOTE-DA-DISCUTERE | #371; regola 19 |
| 6 | Credere che il Word 4TI abbia una parte in alto «Informatica di base» | Quel nome è una MATERIA di un collega; il Word 4TI è diviso per competenze, una riga IV Anno per ciascuna | `VOCI-INFORMATICA-DI-BASE-v1.1.md:17 e 21` (riservato) |
| 7 | Scrivere «rosa» o «verde = tutto Regge» | Giallo previsto, bianco svolto, verde anni scorsi (regola 5) | `COME-SI-AGGIORNA-ALLEGATO-A.md:16` (la v1.2 era errata) |
| 8 | Mettere in bianco una voce non firmata, o firmata ma «da confermare» | Bianco solo con la prova del registro (R7.1); le voci incerte restano come sono (R7.6) | `ALLEGATI-A-PIANO-DOPO-MAIL-v1.0.md:11` (riservato); `COME-SI…:19` |
| 9 | Rilanciare `aggiorna_allegati.py` dopo `evidenzia_da_traccia.py` | Si rilancia solo `evidenzia_da_traccia.py` sul file più recente | regola 8 |
| 10 | Caricare o proporre di caricare il Word 4TI del 23/11 | È `NON-CARICARE`: va rifatto sul file attuale della scuola | regola 16 |
| 11 | Affermare che un file è l'ultimo della scuola | Serve l'ora dell'ultima modifica o la cronologia versioni; altrimenti «non provato» | regola 4 |
| 12 | Cercare «Etica professionale» nella Comp. 7 della 4TI | Dal 18/11 14:45 sta nella Comp. 15, IV Anno, nel blocco «Regge» | regola 10 |
| 13 | Proporre o scrivere titoli per le ore di Sicurezza | Li mette la direzione; fa fede il registro; si tengono le due righe «Dichiarato» e «Registro» | regola 11 |
| 14 | Dire «svolto» per una voce coperta solo in parte | Si divide in a (fatta) e b (da fare) | regola 14 |
| 15 | Leggere «voci evidenziate nel 1° anno» (mail del coordinatore) come «nel I Anno» | Nel file del 02/11 le voci di Regge evidenziate stanno nel **II Anno** (comp. 8, 12-16) e, per la comp. 12, anche nel I | `ALLEGATI-A-VOCI-DA-SBIANCARE-v1.0.md:148` (riservato) |
| 16 | Non leggere le fonti prima di rispondere | Prima di toccare l'Allegato A si rilegge questo file e le due fonti `NOTE-DA-DISCUTERE.md` e `COME-SI-AGGIORNA-ALLEGATO-A.md` | regola 19; `CLAUDE.md:92-96` |
| 17 | Dare un link a Drive o Documenti senza dire l'account | Sempre «Account PIAMARTA» prima, link in una casella | `CLAUDE.md` R4 3bis e 3quater |

## 04 CONTRADDIZIONI tra i file

> **Legenda:** «vale» indica il file che prevale secondo l'ordine delle fonti; dove non c'è una decisione scritta del docente, la riga dice «da chiedere» (R7.6). Nessun file è stato cancellato (R11.3).

| N. | Un file dice… | Un altro file dice… | Che cosa vale / che cosa fare |
|---|---|---|---|
| D1 | `AUDIT-ALLEGATI-A-2026-27.md:5 e 133` (v0.2): il 2026/27 è **rosa**, gli anni scorsi **verde** (e a `:55` il blocco di Regge è «tutto evidenziato in verde»). Anche `PROGRAMMI-DI-MASSIMA-2026-27.md:387` (v1.0, 14/10): «parte 2026/27 in rosa». | `COME-SI-AGGIORNA-ALLEGATO-A.md:11-16` e `NOTE-DA-DISCUTERE.md:22`: il previsto è **giallo**, il rosa non lo scrive più nessuno. | Vale COME-SI. **Dal 30/11/2026 (17:12) i colori sono comunque equivalenti: conta solo evidenziato o no.** L'AUDIT v0.2 porta ora una nota «superato da» (correzione fatta). |
| D2 | `COME-SI-AGGIORNA-ALLEGATO-A.md:14 e 42` e `aggiorna_allegati.py:60-82`: nelle righe degli anni scorsi la parte di Regge si colora di **verde** («già consegnata»). | Mail del coordinatore del 27/11 (`EMAIL-*-ALLEGATI-A-27-11-v1.0.md:15-19`, riservato): le voci evidenziate negli anni precedenti vanno **tolte** («a giugno»). Bozza di risposta: «il verde l'ha messo una mia procedura a ottobre, lo tolgo» (`ALLEGATI-A-AUDIT-NUOVI-v1.1.md:13`, riservato). | **DECISO dal docente il 30/11/2026, ore 17:17: «lasciamo stare» il verde degli anni scorsi, per ora NON si tocca** (2INF e 3INF); si cambiano solo le voci dell'anno in corso FATTE e SEGNATE SUL REGISTRO. La risposta al coordinatore su quel punto è sospesa (invio: non provato). Resta il rischio: lo script di calcolo `aggiorna_allegati.py` rimette il verde e le voci gialle: non lanciarlo. |
| D3 | `allegato-a-stato/LEGGIMI.md:7`: nel PDF dello stato il FATTO è **verde** e il DA FARE **giallo**. | `COME-SI-AGGIORNA-ALLEGATO-A.md:13-14`: nel Word FATTO = **bianco** e verde = anni scorsi. | Sono due strumenti diversi (PDF e Word) con colori diversi. Il PDF non è il Word: non scambiarli. **Per il Word vale la decisione del 30/11/2026 (17:12): giallo e verde sono equivalenti, conta solo evidenziato o no.** Nota in questo file; il LEGGIMI non è cambiato. |
| D4 | `programmi-ufficiali/README.md:50-53` e `STRUTTURA-REGISTRI-CLASSI.md:56-58`: durante l'anno la voce NON fatta **si cancella**; «il giallo indica sempre pianificato ma non ancora fatto». | `COME-SI-AGGIORNA-ALLEGATO-A.md:12 e 24`: le voci non fatte restano gialle (previsto); non c'è un'opzione «togli» nello script. | Non c'è una decisione scritta su QUANDO si cancellano le voci non fatte. Da chiedere a Nicola (probabile: a fine anno). |
| D5 | `programmi-ufficiali/README.md:17`: l'Allegato A «si può e si deve modificare» quando si fanno cose nuove o si spostano argomenti. | `CLAUDE.md:92-96` e `NOTE-DA-DISCUTERE.md:31`: dopo il 30/10 solo togliere. | Vale CLAUDE.md. README (v0.6, 18/08) porta ora una nota «superato in parte da». |
| D6 | `CLAUDE.md:92-93` (R5.2): la voce si prende da `MIE-PARTI-ALLEGATO-A.md` e da `programmi-ufficiali/2026-27/`; `GUIDA-STRUMENTI-E-FILE.md:100`: idem. | `MIE-PARTI-ALLEGATO-A.md:6`: è un estratto STORICO 2025/26, non è l'Allegato A di quest'anno. | Vale MIE-PARTI:6. `CLAUDE.md` va aggiornato dal docente (non modificato qui). Fonte vera: Word della scuola, poi `registro-allegati.json` e `PROGRAMMI-DI-MASSIMA`. |
| D7 | `REGISTRO-ERRORI-CLAUDE.md:525-526` (#91): i titoli si controllano SOLO sul .docx più recente in `consegna/`. | `COME-SI-AGGIORNA-ALLEGATO-A.md:22` e `NOTE-DA-DISCUTERE.md:35`: la fonte è il Word della scuola; il file 4TI di `consegna/` è `NON-CARICARE` e ha ancora «Etica professionale» nella Comp. 7. | Vale il file della scuola; `consegna/` è solo un derivato nostro. #91 è valido per il divieto dei file v0.1, non per la scelta di `consegna/`. |
| D8 | `GUIDA-STRUMENTI-E-FILE.md:100`: per «DHCP e DNS» della 2INF si usa «La rete: Hardware e software» (Comp. 8, I anno). | `REGISTRO-ERRORI-CLAUDE.md:37` (#189) e `PROGRAMMI-DI-MASSIMA-2026-27.md:211`: «Servizi DHCP e DNS» c'è nei moduli di Regge (2INF, modulo 7, Comp. 16). | **GRAVE (voce sbagliata per il registro).** Vale PROGRAMMI-DI-MASSIMA (Comp. 16). La frase della GUIDA riprende una voce di un altro docente del 2025/26. |
| D9 | `NOTE-DA-DISCUTERE.md:22` (6.3) e `AUDIT-ALLEGATI-A-2026-27.md:59-123`: Regge scrive in tutte le aree (comp. 1, 2, 4, 6, 9, 15 ecc.). | `PROGRAMMI-DI-MASSIMA-2026-27.md:22`: Regge scrive solo in 8 e 12-17 (Operatore) e 13-16 (4TI); l'AUDIT v0.2 è «superato dalla versione consolidata» (`AUDIT:133`). | Vale PROGRAMMI (v1.2). Ciò che chiede il coordinatore sulle comp. 2, 4, 6, 10 non è di Regge (`ALLEGATI-A-PIANO-DOPO-MAIL-v1.0.md:9-16`, riservato). |
| D10 | `PROGRAMMI-DI-MASSIMA-2026-27.md:23` (01.2.8): per il Tecnico «7 = privacy e uso consapevole». | Lo stesso file `:22`: dal 18/11 la 7 non ha più voci di Regge. | Riga 23 non aggiornata allo spostamento. Vale `:22`. Segnalata, non modificata (fonte del generatore). |
| D11 | `PROGRAMMI-DI-MASSIMA-2026-27.md:141` (2INF «Lingue di aiuto: italiano e cinese») e `:248` (3INF «italiano e bengalese»). | `CLAUDE.md` R6: 2INF solo italiano; 3INF italiano più bangla solo per l'allievo del PC 14. | Vale CLAUDE.md R6. Segnalata. |
| D12 | `NOTE-DA-DISCUTERE.md:33` (9.2): lo spostamento è da una parte in alto «Informatica di base». | `VOCI-INFORMATICA-DI-BASE-v1.1.md:17` (riservato): quella parte NON esiste nel Word 4TI; `NOTE-DA-DISCUTERE.md:34` (9.3, 14:40): eccezione non usata; `:35` (9.4, 14:45): usata. | Vale il 9.4 (sostituisce il 9.3). Il 9.2 descriveva una parte che nel Word non c'è: errore #371. |
| D13 | `MIE-PARTI-ALLEGATO-A.md:24-27` e `:119-120` («Classe 2 dal PFP 1», «Classe 3 dal PFP 2»); `programmi-ufficiali/README.md:39` («prima» = «1 INF-Spe.», corso 55328). | `AUDIT-ALLEGATI-A-2026-27.md:11-16`: PFP 1 = 1INF (corso 64486), PFP 2 = 2INF (corso 55328); Drive del 30/11: PFP_1 = corso 55328 (`REGISTRO-MODIFICHE…:8`). | Il numero «PFP n» cambia con la fonte. Vale il codice corso (regola 3). Nessun file è corretto. |
| D14 | Mail del coordinatore: le voci evidenziate stanno «nel 1° anno» (2INF e 3INF). | Word del 02/11: le voci di Regge evidenziate stanno nel **II Anno** (comp. 8, 12-16), la comp. 12 anche nel I Anno (`ALLEGATI-A-VOCI-DA-SBIANCARE-v1.0.md:148`, riservato). | Discrepanza di nome da segnalare al coordinatore; il file della mail non è in repository (non provato sul file attuale). |
| D15 | `PROGRAMMI-DI-MASSIMA-2026-27.md:394` v0.3: «nessuna voce di Regge nella competenza 8 di 1INF, 3INF e 4TI». | Stesso file `:22` e `registro-allegati.json`: blocco «8» presente in 1INF, 2INF, 3INF. | Valgono le versioni più recenti (v0.6 e seguenti). Il v0.3 è storia del file. |
| D16 | 4TI «Etica professionale» in Comp. 7: `20261110_Attivita-e-Competenze-4TI-2026-27_Docente_v1.0.md:53 e 99`, `MIE-PARTI-ALLEGATO-A.md:307`, `ALLEGATO-A-STATO-DEL-PROGRAMMA-v1.0.html`, `allegato-a-2026-27/allegato-a-classe-4.md`. | Dal 18/11: Comp. 15 (`PROGRAMMI-DI-MASSIMA-2026-27.md:22`, `registro-allegati.json`, `…Docente_v1.1.md`, `allegato-a-stato` v1.1). | File storici o superati, restano come sono (R11.3). Vale il Comp. 15. |
| D17 | `allegato-a-stato/LEGGIMI.md:7`: fonte dello stato = Word del 02/11/2026. | Il Word 02/11 ha ancora «Etica professionale» nella Comp. 7; lo spostamento è solo nel Google Doc della scuola e nello stato v1.1 (`VERIFICA-PFP-ALLEGATO-A-v1.0.md:3.1`, riservato). | Lo stato v1.1 è giusto sul contenuto ma il file locale 02/11 non coincide con la scuola: serve il file attuale. |
| D18 | `COME-SI-AGGIORNA-ALLEGATO-A.md:11-24`: i punti sono numerati 5, 6, 8, 9, 7 (fuori ordine). | Il «punto 01.9» e il «01.8» sono citati in molti file con questi numeri. | Non cambiare la numerazione (i rimandi funzionano). Nota per chi cita: si cita «01.9», non «la riga 23». |

> **Le 3 contraddizioni più gravi:** D2 (il verde nostro è ciò che il coordinatore chiede di togliere, e lo script lo rimette; il docente ha deciso di lasciarlo stare per ora), D8 (la GUIDA dà per «DHCP e DNS» una voce di un altro docente, mentre la voce di Regge c'è), D6 (R5.2 manda a `MIE-PARTI`, che è storico).

## 05 Inventario dei file letti o cercati

> **Metodo (30/11/2026):** `grep -rIil -E "allegato ?a|PFP"` nei due repository, esclusa la cartella `.git`. Risultato: **272 file nel pubblico e 473 nel riservato**. Sono letti per intero o nelle parti pertinenti i file delle tabelle 05.1 e 05.2 (circa 55 file, alcuni solo nelle righe indicate); il resto (circa 690 file) è solo cercato e raggruppato (tabella 05.3): non letto riga per riga, non provato che non contengano altre regole. Nessun docx è stato modificato: i docx sono letti solo nella struttura (annualità, tabelle, colori).

### 05.1 Pubblico `/home/user/corso-informatica/`

| Percorso | Contenuto in una riga |
|---|---|
| `CLAUDE.md` (R5, righe 87-102) | R5.2 solo togliere, R5.2bis Sicurezza, R5.3 argomenti svolti |
| `programmi-ufficiali/2026-27/COME-SI-AGGIORNA-ALLEGATO-A.md` | colori, strumenti, annualità (01.9), passi di Nicola |
| `programmi-ufficiali/2026-27/NOTE-DA-DISCUTERE.md` | scadenza 30/10, solo togliere, Sicurezza, spostamento Etica 4TI |
| `programmi-ufficiali/2026-27/AUDIT-ALLEGATI-A-2026-27.md` | audit del 14/10 dei 4 file e prima proposta (colori rosa/verde, superata) |
| `programmi-ufficiali/2026-27/AUDIT-RETI-4TI.md`, `TESTO-COMPETENZA-16-RETI-4TI.md` | voci di rete 4TI (Comp. 16) a che punto siamo e testo del 20/10 |
| `programmi-ufficiali/2026-27/PROGRAMMI-DI-MASSIMA-2026-27.md` | fonte della parte di Regge: moduli, competenze, sotto-voci, registro versioni |
| `programmi-ufficiali/2026-27/registro-allegati.json` | blocchi di Regge per classe e competenza, date di caricamento, spostamento 4TI |
| `programmi-ufficiali/2026-27/svolto-2026-27.json`, `copertura-allegato-a.json` | voci svolte confermate; quali lezioni coprono quali voci |
| `programmi-ufficiali/2026-27/20261118_Attivita-e-Competenze-4TI-2026-27_Docente_v1.1.md` (e v1.0) | attività 4TI e voce più vicina (v1.0 superata per Etica in Comp. 7) |
| `programmi-ufficiali/2026-27/consegna/20261130_REGISTRO-MODIFICHE-DA-CONTROLLARE_v1.1.md` | come sono fatti i 4 file Drive; 85 e 80 righe tolte dal verde |
| `programmi-ufficiali/2026-27/20261102_ALLEGATO_A__PFP_{1,2,3,4}_*.docx`, `originali-20261014/`, `nuovi-20261130/` | Word letti solo come struttura (annualità, tabelle, colori) con `annualita_pfp.py` |
| `programmi-ufficiali/README.md` | natura dell'Allegato A, coorti, convenzione giallo, fine anno (v0.6, in parte superato) |
| `programmi-ufficiali/_build/aggiorna_allegati.py`, `evidenzia_da_traccia.py`, `allegati_comune.py`, `compila_allegati.py` | script dei colori e della compilazione |
| `MIE-PARTI-ALLEGATO-A.md` | estratto STORICO delle parti di Regge dai PFP 2025/26 |
| `allegato-a-stato/LEGGIMI.md`, `stato-allegato-a.json`, `ALLEGATO-A-STATO-DEL-PROGRAMMA-v1.1.html` | PDF dello stato fatto/da fare, strumento `aggiorna_allegato_a_stato.py` |
| `allegato-a-2026-27/allegato-a-classe-{1..4}.md` | bozze v0.1 del 17/09 delle parti di Regge (superate dal Word) |
| `piano-di-studio-2026-27/piano-di-studio-classe-{1..4}.md`, `PROGRAMMA-PREVENTIVO-2026-27.md`, `GRIGLIA-ARGOMENTI.md`, `PIANO-ORE-LEZIONE.md`, `MAPPA-ARGOMENTI.md` | materiali di preparazione (v0.x del 18/08-14/10) da cui nasce il programma di massima |
| `ARGOMENTI-SVOLTI-2026-27.md` (cap. 4b) | righe per lezione con voce dell'Allegato A; Sicurezza in doppia modalità |
| `FIRME-REGISTRO-2026-27.md`, `PROSSIME-LEZIONI.md`, `STRUTTURA-REGISTRI-CLASSI.md`, `RIPARTENZA.md`, `MODUS-OPERANDI.md` | rimandi alla regola «solo togliere» e ai titoli = voci dell'Allegato A |
| `GUIDA-STRUMENTI-E-FILE.md` (righe 91 e 100), `CHECKLIST-LEZIONE.md` (50, 77), `REGOLE-NOSTRE-CLAUDE-NICOLA.md` (319-324) | regole operative sull'Allegato A |
| `REGISTRO-ERRORI-CLAUDE.md` (#91, #189, #223, #224, #371, #421), `MAPPA-REGOLE-CONTROLLI.md` | errori sugli Allegati A e relativi controlli |
| `strumenti/annualita_pfp.py`, `strumenti/argomenti_allegato_a.py`, `strumenti/aggiorna_allegato_a_stato.py` | strumenti: annualità, traccia, stato |
| `.claude/hooks/promemoria-errori.py`, `.claude/promemoria-errori.md` | promemoria a ogni messaggio del docente |
| `INDICE-DOCUMENTI.md` | elenco dei documenti con le versioni |

### 05.2 Riservato `/home/user/corso-informatica-riservato/`

| Percorso | Contenuto in una riga |
|---|---|
| `report/2026-11-30/EMAIL-*-ALLEGATI-A-27-11-v1.0.md` | mail del coordinatore del 27/11 (testo dato dal docente, non verificato su Gmail) |
| `report/2026-11-30/ALLEGATI-A-PIANO-DOPO-MAIL-v1.0.md` | punto per punto: di chi è, che cosa fare, che cosa serve una decisione |
| `report/2026-11-30/ALLEGATI-A-VOCI-DA-SBIANCARE-v1.0.md` | elenco righe di Regge in verde nei Word del 02/11 |
| `report/2026-11-30/ALLEGATI-A-AUDIT-NUOVI-v1.1.md` | audit dei 4 file Drive del 30/11 (sostituisce la v1.0, che sbagliava) |
| `report/2026-11-30/VERIFICA-PFP-ALLEGATO-A-v1.0.md` | verifica dei 4 file: colori, 4TI da rifare, Sicurezza dichiarato/registro |
| `report/2026-11-23/ALLEGATO-A-EVIDENZIAZIONE-v1.0.md` (+ dati json) | prima evidenziazione dalla traccia, per classe |
| `report/2026-11-18/INDICE-ALLEGATI-A-v1.1.md`, `ALLEGATI-A-RACCOLTA/` (80 copie) | indice di tutti gli Allegati A (92 file) e voci di Regge del 02/11 |
| `report/2026-11-18/PASSI-TOGLIERE-EVIDENZIATURA-ALLEGATI-A-v1.0.md` | passi e voci da imbiancare (58) |
| `report/2026-11-18/AUDIT-REGISTRI-ALLEGATI-A-v1.0.md`, `AUDIT-FINALE-SPOSTAMENTO-ETICA-4TI-v1.0.md`, `ALLEGATO-A-4TI-VOCI-INFORMATICA-DI-BASE-v1.1.md` | audit; spostamento Etica; struttura vera del Word 4TI |
| `report/2026-11-18/ALLEGATI-A-RACCOLTA/COMUNI/ALLINEAMENTO-ALLEGATO-A-v1.0.md` | allineamento del 13/11 |
| `report/INFO-PIU-USATE-v1.16.md` (sezioni 17-18), `report/PROCEDURA-MATTINA-v1.2.md` | traccia degli argomenti, stati FATTO/DA FARE |
| `dati/allegato-a-traccia/stato-traccia.json`, `dati/ingresso/2026-11-02/`, `dati/ingresso/2026-11-30/` | traccia e copie dei Word ricevuti |
| `report/LINK-UTILI.md` | cercato: nessun link dell'Allegato A |

### 05.3 Cercati, non letti riga per riga (gruppi, conteggi del grep del 30/11)

| Gruppo | N. file | Che cosa sono |
|---|---|---|
| Pubblico `docs/` (compiti, avanzamento, cruscotti, anteprime, progetto4ti) | 113 | pagine per i ragazzi; citano l'Allegato A solo come rimando |
| Pubblico `classe-1/` (47), `classe-2/` (2), `classe-3/` (7) | 56 | dispense, libri, compiti con rimandi alle competenze |
| Pubblico: altri file (`strumenti/`, `tests/`, `mappe/`, `sbobinature/`, `aica-icdl/`, `guide-docente/`, `CORSO-INFORMATICA.md`, `ATLANTE.md`, `MANIFESTO.md`, `LIBRO-COMPLETO.md`, `CATALOGO.md` …) | circa 60 | citazioni dell'Allegato A, non regole |
| Riservato `bobine/corso/` | 56 | cronaca delle chat (non è fonte di regole) |
| Riservato `report/` (radice e cartelle datate; 93 nel solo 18/11, di cui 80 copie in `ALLEGATI-A-RACCOLTA/`) | 265 | rapporti, audit, pacchetti: letti solo i 15 elencati in 05.2 |
| Riservato `dati/` (37 in `dati/verifiche/`), `generatori/` (28), `storico/` (13), `comandi/` (12), `config/` (10), `lezioni-pronte/` (9), `cruscotti/` (8), altro | circa 150 | dati di classe, generatori, cruscotti: citazioni occasionali |

## 06 Come si usa questo file

1. Prima di ogni lavoro sull'Allegato A (titoli, registro, argomenti svolti, evidenziazione, risposta al coordinatore) si legge il capitolo 02 e il capitolo 03.
2. Il promemoria `.claude/promemoria-errori.md` e `CHECKLIST-LEZIONE.md` §06 punto 15 rimandano a questo file.
3. Se si trova una regola nuova o una contraddizione nuova, si aggiunge una riga al capitolo 04 (nuova versione di questo file) e si corregge lo strumento, non si aggiunge una regola a `CLAUDE.md` (principio, `CLAUDE.md` capitolo 00 punto 2).

## 07 Non provato

1. L'ultimo file della scuola dopo il 02/11 (il Drive del 30/11 potrebbe essere una copia precedente).
2. Se il coordinatore ha già ricevuto una risposta (la bozza esiste, l'invio no).
3. Il significato per esteso di «PFP».
4. Chi abbia scritto le voci senza etichetta degli altri docenti.
5. Che i circa 690 file solo cercati non contengano altre regole sull'Allegato A.

## 08 Registro delle versioni

2. **v1.1 (30/11/2026, 17:40)**: regola dei colori («conta solo evidenziato o non evidenziato»), ambito (solo 2026-27, verde degli anni scorsi invariato, risposta al coordinatore sospesa), punto 4 di «In breve», regola 5 e 6 dei Colori, contraddizioni D1-D3; procedura rimandata a `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.7. Decisioni del docente, 30/11/2026, ore 17:12 e 17:17. La v1.0 resta com'è.
1. **v1.0 (30/11/2026)**: prima versione. Sintesi di `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.5, `NOTE-DA-DISCUTERE.md` v0.6, `PROGRAMMI-DI-MASSIMA-2026-27.md` v1.2, `MIE-PARTI-ALLEGATO-A.md` v0.3, `AUDIT-ALLEGATI-A-2026-27.md` v0.2, `programmi-ufficiali/README.md` v0.6, `allegato-a-stato/LEGGIMI.md` v1.1 e dei rapporti del riservato dal 18/11 al 30/11. Richiesta del docente, 30/11/2026.
