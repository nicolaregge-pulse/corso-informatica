# 00 Come si aggiorna l'Allegato A senza pasticci

**Versione 1.7** — 30/11/2026 — Area Docente (v1.7: PROCEDURA COME AD OTTOBRE, capitolo 02 riscritto su ordine del docente (30/11/2026, 17:08, 17:12, 17:17): il docente scarica la copia FRESCA e la manda in chat, Claude la elabora con `strumenti/togli_evidenziatura_allegato_a.py` (solo evidenziazione, solo righe A svolte e segnate sul registro, solo anno 2026-27), la verifica da sola con `strumenti/confronto_allegato_a.py --attese` e la rimanda, il docente la ricarica come NUOVA VERSIONE dello stesso file (Gestisci versioni), Claude rilegge la copia ricaricata; colori equivalenti (conta solo evidenziato o no); il verde degli anni scorsi resta com'è; prima v1.6: NUOVA PROCEDURA ONLINE, capitolo 02 riscritto: mai caricare un file intero sopra quello della scuola, si cambia solo il colore delle righe di Regge, copia «PRIMA» fresca e «DOPO», confronto con `strumenti/confronto_allegato_a.py`, cronologia versioni, controllo degli argomenti nel registro prima di togliere il verde; ordine del docente 30/11/2026; prima v1.5: punto 01.9, nel file PFP della scuola le annualità precedenti e il nome «2025-2026» sono normali, strumento `strumenti/annualita_pfp.py`, errore #421; prima v1.4: nuovo strumento `evidenzia_da_traccia.py` per l'evidenziazione dallo stato fatto/da fare della TRACCIA; primo uso il 23/11/2026, ordine del docente; prima v1.3: i colori sono quelli veri dello script `aggiorna_allegati.py`: giallo e bianco; la v1.2 diceva rosa e verde; audit del 18/11, residuo 03.6; lo script non è cambiato). Il modo per modificare l'Allegato A in due (o in tanti) senza cancellare il lavoro degli altri.

## 01 L'idea

1. Il file Word vero è uno solo: quello della scuola, che toccano anche gli altri docenti.
2. La parte di Regge non si scrive a mano nel Word: vive nel programma `PROGRAMMI-DI-MASSIMA-2026-27.md`.
3. **Dal 30/11/2026, ore 17:08 (v1.7), la procedura è come ad ottobre:** il docente scarica dal Drive della scuola la copia FRESCA e la manda in chat; Claude la elabora (solo l'evidenziazione delle righe A) e la rimanda; il docente la ricarica come NUOVA VERSIONE dello stesso file (Gestisci versioni), così la cronologia resta e si può tornare indietro (capitolo 02). La v1.6 (modifica a mano online) è superata. Resta vietato caricare un Word costruito da noi sul vecchio riferimento (quello del 02/11, le copie `_v2`, i file di `consegna/` del 14/10, 23/11 e 30/11): cancellerebbero il lavoro degli altri docenti (dopo il 02/11 altri docenti hanno lavorato nel Google Doc della 4TI, competenze 1 e 7 diverse dal nostro Word).
4. Gli script `aggiorna_allegati.py` e `evidenzia_da_traccia.py` restano come CALCOLO (quali righe devono essere gialle, bianche, verdi) e come prova; i loro file in `consegna/` (compresi quelli con `_v2`) **non si caricano mai**: si carica solo la copia fresca elaborata dallo strumento del capitolo 02.
5. I colori, come li usa davvero lo script (dal 14/10 sera, decisione del docente):
   1. **giallo** = la parte di Regge del 2026/27 ancora PREVISTA, cioè da fare;
   2. **bianco** (nessuna evidenziazione) = la parte di Regge del 2026/27 già SVOLTA e firmata sul registro, cioè le voci elencate in `svolto-2026-27.json`; un modulo è bianco quando sono bianche tutte le sue sotto-voci, e «Regge» è bianco quando è tutto svolto;
   3. **verde** = la parte di Regge degli anni scorsi, già consegnata (righe degli anni precedenti); l'etichetta di un altro docente che fosse in verde torna senza colore;
   4. il giallo o il bianco già presenti nelle parti degli altri docenti non si toccano.
6. **Differenza con la v1.2 (che diceva rosa e verde):** il **rosa** non lo scrive più nessuno e non significa più «previsto»: era il colore del blocco 2026/27 nei file preparati prima del 14/10 sera. Oggi il previsto è giallo e il rosa compare solo nei vecchi file derivati (per esempio `…Docente_v1.0.docx` e `…_Regge.docx` del 14/10 in `consegna/`), che restano storici. Lo script riconosce ancora un vecchio blocco rosa o verde per poterlo sostituire. Il **verde** resta, ma solo per gli anni scorsi, non più per tutta la parte di Regge.
8. **Dal 23/11/2026 l'evidenziazione si fa dalla TRACCIA** (`strumenti/argomenti_allegato_a.py`, stato nel riservato `dati/allegato-a-traccia/stato-traccia.json`), con `programmi-ufficiali/_build/evidenzia_da_traccia.py`:
   1. FATTA = bianco; DA FARE (anche se solo in parte) = giallo; modulo e «Regge» bianchi solo se tutto il loro contenuto è FATTO;
   2. le voci in «Da chiedere al docente» e quelle di Sicurezza lasciate «da decidere» il 18/11 restano COME SONO (R7.6);
   3. cambia solo il colore: lo strumento controlla che il testo sia identico e che fuori dal blocco di Regge i colori siano identici; non aggiunge né toglie voci (R5.2); scrive un file nuovo in `consegna/` e non sovrascrive mai (R11);
   4. **non lanciare `aggiorna_allegati.py` dopo questo strumento**: rimette il blocco di Regge con `svolto-2026-27.json`, che è più indietro della traccia, e farebbe tornare gialle le voci fatte. Quando il docente risponde alle domande della traccia si usa di nuovo `evidenzia_da_traccia.py` sul file più recente della scuola;
   5. la 4TI: il Word della scuola è stato cambiato dal docente il 02/11 e il 18/11 (Comp. 15 e 16, «Etica professionale»), la traccia della 4TI viene dal 14/10 e dall'aggiornamento del 18/11: il file 4TI del 23/11 è fatto sul Word del 02/11 e NON va caricato (dalla v1.6 nessun file nostro si carica: si cambia il colore online, capitolo 02). Dopo il 30/10 si può solo TOGLIERE; l'unica eccezione, già usata, è lo spostamento di «Etica professionale» dalla Competenza 7 alla 15 della 4TI (18/11/2026, `NOTE-DA-DISCUTERE.md` punto 9.4).
9. **Le annualità nel file PFP della scuola (30/11/2026, errore #421).** Il corso è un TRIENNIO unico (`MIE-PARTI-ALLEGATO-A.md`, righe 10-16: la II annualità è il proseguo della I, la III di I+II; «le classi 2 e 3 sono coorti già avviate negli anni scorsi, si compila la colonna dell'annualità corrente»; `AUDIT-ALLEGATI-A-2026-27.md` 01, tabella: «III anno, 2026-2027 (I e II già compilati)»). Per questo il file PFP della scuola porta PIÙ annualità, ognuna con il suo anno scolastico (I 2025-2026, II 2026-2027, III 2027-2028), e il nome del file, l'«A.F.» di una riga e il codice corso possono restare di anni scorsi: è NORMALE. **Mai concludere che un file è vecchio dal nome («2025-2026») o dal codice corso.** L'annualità si identifica dalle TABELLE: la prima tabella («Annualità / A.F. / I.D. Corso / I.D. Sezione») ha una riga per annualità, il 2026-27 è la riga con «2026-2027», e le sue voci stanno nelle caselle «Argomenti» con l'etichetta di quell'annualità («II Anno», «III Anno»). Strumento: `python3 strumenti/annualita_pfp.py FILE.docx` (elenca le annualità presenti, dice quale riga è il 2026-27 e quanto contenuto, giallo e verde hanno le caselle di ogni annualità); lo richiama `controlla_controlli.py` (controllo 11) per ogni docx in `programmi-ufficiali/2026-27/nuovi-*/`. Ciò che il file contiene o non contiene nella riga 2026-27 si dice come fatto, mai come «file vecchio».
7. Come si toglie l'evidenziatura a una voce svolta (fino al 18/11, con `aggiorna_allegati.py`): non si toglie a mano nel Word. La voce si scrive in `svolto-2026-27.json` (solo voci già presenti nell'Allegato A di quella classe, R5.2; non se ne aggiungono) e si rilancia lo script sul file più recente della scuola: la voce torna bianca. Lo script non ha un'opzione «togli»: rimette ogni volta tutto il blocco di Regge, giallo per il previsto e bianco per lo svolto.

10. **Conta solo evidenziato o no (decisione del docente, 30/11/2026, ore 17:12 e 17:17).** Giallo, verde e altri colori sono equivalenti: una riga di Regge evidenziata che è FATTA e SEGNATA SUL REGISTRO perde l'evidenziazione; evidenziata ma non svolta o non nel registro resta com'è. **Ambito: solo le righe di Regge dell'anno in corso (2026-27)**; il verde degli anni scorsi (2INF e 3INF) resta com'è e la risposta al coordinatore su quel punto è sospesa. Mai toccate le righe degli altri docenti, qualunque colore abbiano. I punti 01.5 e 01.6 descrivono i colori come li scrive lo script di calcolo; per la procedura di togliere l'evidenziazione vale questo punto.

## 02 La procedura (dalla v1.7): copia fresca, Claude elabora, nuova versione sul Drive

Vale per i quattro file PFP della scuola (1INF, 2INF, 3INF, 4TI) e, con l'elenco giusto, per gli altri elenchi ufficiali. Quando i passi dicono «Account PIAMARTA» è l'account della scuola dove sta il Drive; i file e gli strumenti stanno sull'account PERSONALE (repository GitHub e riservato). Un file e una classe per volta.

### 02.1 Le regole che non si discutono

1. **Si carica solo la copia FRESCA scaricata dal docente e poi elaborata dallo strumento**, come NUOVA VERSIONE dello stesso file. Mai un Word costruito da noi sul riferimento del 02/11, mai una copia `_v2`, mai un file di `consegna/` precedente.
2. **Si cambia solo l'evidenziazione delle righe A**: svolte e segnate sul registro, di Regge, dell'anno in corso (2026-27). Il testo mai. Le righe degli altri docenti mai (qualunque colore). Il verde degli anni scorsi com'è (decisione del docente, 30/11/2026, 17:17). Dopo il 30/10 sull'Allegato A si può solo TOGLIERE (R5.2): nessuna voce aggiunta.
3. **I colori sono equivalenti** (decisione del docente, 30/11/2026, 17:12): giallo, verde o altro, conta solo se la riga è evidenziata o no.
4. **L'elenco delle righe è l'INPUT dello strumento:** `programmi-ufficiali/2026-27/consegna/20261130_ATTESE-<CLASSE>_v1.0.json` (solo le righe di classe A; le B passano ad A solo se il docente lo dice, le C restano). Checklist per il docente con le fonti (data e titolo del registro): `consegna/20261130_TOGLIERE-VERDE-SOLO-VOCI-SVOLTE_v1.0.md`; tabella completa nel riservato `report/2026-11-30/ALLEGATI-A-VOCI-SVOLTE-DA-TOGLIERE-v1.0.md`. Lo strumento cerca ogni riga per competenza, annualità e testo (non per numero di paragrafo): se una riga non c'è o è ambigua, si ferma e non scrive niente.
5. **Il docente non seleziona righe a mano.** I «gruppi contigui» della checklist servono solo come controllo o come ripiego.

### 02.2 I passi

(a) **Docente, copia fresca.**
   1. Account PIAMARTA, Drive della scuola, cartella PFP: apri il file della classe (per esempio «ALLEGATO A PFP 2°Operatore Informatico 2026-2027»).
   2. Guarda in alto la data e l'ora dell'ultima modifica e chi l'ha fatta, e scrivile in chat.
   3. Scarica il file come Word (File, Scarica, Microsoft Word) e mandalo in chat subito.
(b) **Claude, elabora e verifica.**
   1. Confronta la copia fresca con il riferimento dei conti (dal 30/11 sera: le copie di `programmi-ufficiali/2026-27/nuovi-20261130-sera/`): `python3 strumenti/confronto_allegato_a.py --riferimento RIFERIMENTO.docx FRESCA.docx`. Se dice «NESSUNA modifica di altri» si va avanti. Se elenca differenze di altri, si guarda se toccano una riga A: se no, si va avanti (lo strumento cerca per testo); se sì, si rifà la classificazione di quella riga prima di elaborare.
   2. Elabora: `python3 strumenti/togli_evidenziatura_allegato_a.py FRESCA.docx --attese ATTESE.json --out AAAAMMGG-HHMM_DOPO_<classe>.docx` (prima, a piacere, con `--dry-run` per vedere l'elenco).
   3. La verifica automatica è dentro lo strumento (`confronto_allegato_a.py --attese`): testo identico, cambiate solo le righe attese, nessun'altra riga ricolorata (nemmeno degli altri docenti), nessuna riga attesa rimasta evidenziata. Se non è «OK», il file non viene scritto.
   4. Rimanda il file con SendUserFile, con il rapporto in poche righe («tolte N righe, testo identico, nessun'altra riga cambiata») e l'ora dell'ultima modifica annotata dal docente.
(c) **Docente, controllo e caricamento.**
   1. Account PIAMARTA, Drive della scuola: apri il file della classe e guarda di nuovo l'ora dell'ultima modifica.
   2. Se è ancora quella scritta al passo (a), vai avanti. Se è cambiata, NON caricare: riscarica la copia fresca e mandala in chat; Claude rifà solo il pezzo mancante.
   3. Carica il file ricevuto come NUOVA VERSIONE dello stesso file: tasto destro sul file in Drive, Gestisci versioni, Carica nuova versione. La cronologia resta e si può tornare indietro.
(d) **Claude, rilettura.**
   1. Il docente riscarica il file caricato (stesso modo del passo (a)) e lo manda in chat.
   2. Claude lancia `python3 strumenti/confronto_allegato_a.py --attese ATTESE.json FRESCA.docx RICARICATA.docx` e deve leggere «OK: TESTO IDENTICO, tolta l'evidenziazione a N righe attese…». Solo allora scrive «fatto», con l'ora del dato (R7).
   3. Se non è «OK», si ripristina (02.4).

### 02.3 Se un altro docente ha modificato nel frattempo

Non si ripete tutto: si rilegge la copia fresca com'è adesso (passo (a)), si guarda che cosa è cambiato e si rifà solo il pezzo che manca. L'elenco ATTESE resta valido finché le sue righe ci sono ancora con lo stesso testo.

### 02.4 Se si sbaglia: si ripristina, non si riscrive

Account PIAMARTA, Drive della scuola: tasto destro sul file, Gestisci versioni, scegli la versione di prima della nostra e ripristinala (l'ora annotata al passo (a)). Prima controlla che dopo quella versione non ci siano modifiche di altri docenti: se ci sono, si ripristina solo il colore delle righe, non la versione. Poi si ricomincia dal passo (a).

### 02.5 Più docenti nello stesso file

Si concorda l'ora prima (messaggio al coordinatore), si avvisa quando si inizia e quando si finisce, e non si lavora mentre un altro docente ha il file aperto.

> **Nota:** i nomi dei menu di Google Drive e Docs (Scarica, Gestisci versioni, Carica nuova versione) sono quelli in italiano come li conosco; non provati sul Drive della scuola il 30/11/2026. Se un menu ha un altro nome si scrive qui il nome vero. Non provato nemmeno: che l'evidenziazione di un file scaricato da Google Docs sia scritta come `w:highlight` o come sfondo `w:shd` (lo strumento gestisce tutti e due).

### 02.6 Gli strumenti (v1.7)

1. `python3 strumenti/togli_evidenziatura_allegato_a.py PRIMA.docx --attese ATTESE.json --out DOPO.docx [--dry-run] [--json]`: toglie l'evidenziazione alle sole righe A, scrive un file NUOVO (mai sopra un file esistente), riapre il file scritto e lo controlla; se il controllo non è OK lo cancella e dice perché. Uscita 0 = OK.
2. `python3 strumenti/confronto_allegato_a.py --attese ATTESE.json PRIMA.docx DOPO.docx` (v1.1): il controllo DOPO, anche sulla copia ricaricata. Le modalità `PRIMA DOPO` e `--riferimento` sono quelle della v1.6.
3. `python3 strumenti/prova_togli_evidenziatura_allegato_a.py`: prova automatica su una copia generata con python-docx (non è un file della scuola): 9 prove su 9 superate il 30/11/2026 (righe tolte, verde dell'anno scorso e altro docente invariati, riga di altro docente o dell'anno scorso rifiutata, riga ricolorata, testo cambiato o riga rimasta evidenziata rilevati, file esistente non sovrascritto).
4. `python3 strumenti/annualita_pfp.py FILE.docx`: righe, giallo e verde per annualità (01.9).
5. Prova sulle 4 copie scaricate dal docente il 30/11/2026 sera, ~17:50 (`nuovi-20261130-sera/`, copie nella cartella di lavoro, i file originali non sono toccati) e sul Word del 02/11/2026: 1INF tolte 19 righe, 2INF 14, 3INF 2, 4TI 6; ogni volta «OK: TESTO IDENTICO, …, nessun'altra riga ricolorata»; nel 2INF le 90 righe verdi dell'anno scorso sono rimaste al loro posto. Riprovate le modalità della v1.6 sulle copie `_v2`: 2INF 94 righe, 3INF 84 righe, come prima.

## 03 Che cosa controlla lo script da solo

1. Riconosce la classe dalla tabella delle annualità.
2. Nella riga di quest'anno toglie il vecchio blocco «Regge» e ci rimette quello aggiornato, in giallo il previsto e in bianco lo svolto; nelle righe degli anni scorsi colora di verde la parte di Regge (da «Regge» fino all'etichetta di un altro docente: Meles, Panaccione, Erba) e toglie il verde dalle etichette degli altri. Si può rilanciare quante volte si vuole: il risultato è sempre lo stesso.
3. Se qualcuno ha cambiato a mano il blocco di Regge del 2026/27 nel Word, si ferma e mostra la differenza, senza sovrascrivere niente.
4. Dice che cosa hanno cambiato gli altri docenti dall'ultima volta.
5. Riapre il file salvato e controlla che il testo degli altri sia identico a prima; se non lo è, butta il file.
6. Con `--verifica` controlla il file che sta a scuola dopo il caricamento: la parte di Regge è quella preparata e il testo degli altri è identico.

> **Nota (v1.6):** questo capitolo descrive lo script come CALCOLO; il file che produce non si carica sopra quello della scuola (capitolo 02). Script `programmi-ufficiali/_build/aggiorna_allegati.py`; file pronti in `programmi-ufficiali/2026-27/consegna/` con data e ora nel nome; memoria dell'ultima volta in `programmi-ufficiali/2026-27/registro-allegati.json`. Provato il 14/10 con un collega che aggiunge una riga (segnalata) e con una modifica a mano del verde (fermato).

## 04 Registro delle versioni
8. **v1.7 (30/11/2026)**: capitolo 02 riscritto (procedura come ad ottobre: copia fresca del docente, elaborazione di Claude, nuova versione sul Drive, rilettura), punti 01.3, 01.4 e 01.10 (colori equivalenti, solo l'anno in corso, il verde degli anni scorsi resta); nuovo strumento `strumenti/togli_evidenziatura_allegato_a.py` v1.0, `strumenti/confronto_allegato_a.py` v1.1 (modalità `--attese`, sfondo `w:shd`, competenza e annualità per riga), prova `strumenti/prova_togli_evidenziatura_allegato_a.py`; elenchi di input `consegna/20261130_ATTESE-<CLASSE>_v1.0.json` e checklist `consegna/20261130_TOGLIERE-VERDE-SOLO-VOCI-SVOLTE_v1.0.md`. Ordini del docente, 30/11/2026 ore 17:00, 17:08, 17:12, 17:17. La v1.6 (modifica a mano online) è superata e il suo PDF resta com'è; `20261130_PASSI-TOGLIERE-VERDE-2INF-3INF-A-MANO_v1.1.md` è superato.
7. **v1.6 (30/11/2026)**: capitolo 02 riscritto (procedura online: nessun file intero sopra quello della scuola, solo colore delle righe di Regge, passo 0 controllo degli argomenti nel registro, passo 1 copia fresca e confronto con il riferimento, PRIMA/DOPO, cronologia versioni, ripristino, orari), punti 01.3, 01.4 e 01.8.5 allineati, nuovo strumento `strumenti/confronto_allegato_a.py` v1.0 con modalità `--riferimento`, prova sui file reali. Ordine del docente, 30/11/2026. Il documento v1.5 resta com'è.
6. **v1.5 (30/11/2026)**: punto 01.9 (annualità precedenti e nome «2025-2026» normali; si identifica l'annualità dalle tabelle), strumento `strumenti/annualita_pfp.py` v1.0 con prova, controllo 11 di `controlla_controlli.py`; errore #421. Il documento v1.4 resta com'è.
5. **v1.4 (23/11/2026)**: punto 01.8, evidenziazione dalla traccia con `evidenzia_da_traccia.py` (nuovo, v1.0), avvertenza sul non rilanciare `aggiorna_allegati.py`, caso 4TI; file prodotti `consegna/20261123-0849_Allegato-A-<classe>-2026-27_Regge*.docx`; resoconto per classe in `report/2026-11-23/ALLEGATO-A-EVIDENZIAZIONE-v1.0.md` (riservato). Il documento v1.3 resta com'è.
4. **v1.3 (18/11/2026)**: colori descritti come li usa lo script (giallo = previsto, bianco = svolto, verde = anni scorsi), differenza con rosa/verde della v1.2 (punti 01.5 e 01.6), come si toglie l'evidenziatura (01.7), punti 03.2 e 03.3 allineati; script non cambiato. Audit del 18/11, residuo 03.6.
3. **v1.2 (14/10/2026)**: consolidata: un solo script (`aggiorna_allegati.py` con `allegati_comune.py`), colori rosa/verde/giallo, file v1.0.
2. **v1.1 (14/10/2026)**: controllo dell'ora dell'ultima modifica prima di ricaricare e controllo finale dopo («TUTTO A POSTO»).
1. **v1.0 (14/10/2026)**: prima versione.
