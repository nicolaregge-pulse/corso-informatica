# GENERAQUIZ: generare un quiz da materiali diversi, dare il link, verificare, valutare, proporre i voti

**Versione 0.1 BOZZA** — 02/12/2026 — Area Docente, documento interno (non per i ragazzi). Nessun nome di allievo.

Terzo framework di Nicola (02/12/2026): «GeneraQuiz può partire da indicazioni a voce, da un compito messo su Classroom, da un documento assegnato, da foto o da link, quindi possono essere svariati materiali e io devo generare un quiz. Quindi generarlo, dare il link di pubblicazione, verificare i risultati, valutarlo e proporre i voti per DidaWeb.» Stesso schema di `FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md`. Se questo file dice una cosa diversa da R1-R11 di `CLAUDE.md`, valgono R1-R11. Ciò che Nicola non ha detto è **DA CONFERMARE** (R7.6); nessuno strumento citato è stato eseguito per scrivere la bozza.

**Esiste già qualcosa chiamato GeneraQuiz?** Nel repository pubblico: nessun file, nessuna riga (ricerca «genera quiz»/«generaquiz» in `*.md`, `*.py`, `*.sh`, `*.json`, `*.js`, senza `archivio/`). Nel riservato: solo la bobina `bobine/corso/2026-12-02_bobina_b09df496.md`, riga 2978 (messaggio di Nicola) e righe 3033-3064 (una prima scaletta di 6 passi data in chat in una casella, uguale ai passi di questo file). Quello che ci si avvicina nel repo è la Fabbrica: `strumenti/crea_quiz_fabbrica.py`, `fabbrica/`, e `FRAMEWORK-QUIZ.md` (la pagina con il quiz).

## 00 Da rileggere prima di ogni GeneraQuiz (10 righe)

1. Una cosa per volta; Classroom mai senza «PUBB n» scritto da Nicola (R2). Il quiz lo aggiunge Nicola al post: a lui va solo l'URL, in prima riga.
2. Il Moduli lo crea la Fabbrica: mai «non posso creare il Moduli» (#375). `INFO-PIU-USATE-v1.16.md` (riservato, `report/`) sezioni 9 e 12.
3. Crocette: almeno 2 risposte giuste ciascuna. Domande aperte: almeno il 25%. Niente vero/falso, salvo eccezione dichiarata.
4. Punteggio e scala voti: DA CONFERMARE se 30/40/30 e 40+40×punti/100 valgono sempre (R7.6).
5. Lingue per classe (R6): 1INF it+ar+zh; 2INF solo italiano; 3INF vedi la domanda 5; 4TI solo italiano.
6. Prima di dire «quiz pronto» con aperte: `python3 strumenti/controlla_quiz_dispensa.py fabbrica/<quiz>.txt <dispensa>.md` (#316).
7. Ogni numero con fonte e ora del dato; «DATI VECCHI» oltre 6 minuti (R7.1, R8.4). Ciò che non provo: «non provato».
8. La valutazione la controllo io sul dato vero (R9.2); i voti sono una PROPOSTA, li inserisce Nicola su DIDAweb.
9. Risposte, giudizi e voti con COGNOME solo nel riservato; nel pubblico mai (R1).
10. Nessuna soluzione nei file per gli allievi (REGOLE-NOSTRE 2.3); cornici e formato come `GUIDA-MESSAGGI-AL-DOCENTE.md` 03nonies; un solo kit/PDF per risposta.

## 01 La scaletta

| Passo | Che cosa | Chi |
|---|---|---|
| 0 | Ingresso del materiale (5 ingressi) | Nicola dà, Claude legge |
| 1 | Generare la SPEC del quiz con le regole di Nicola | Claude |
| 2 | Fabbrica: creare il Moduli e dare l'URL | Claude, poi Nicola lo aggiunge al post |
| 3 | Verificare i risultati | Claude |
| 4 | Valutare | Claude |
| 5 | Proporre i voti per DIDAweb e salvare | Claude propone, Nicola inserisce |

## 02 Passo 0: ingresso del materiale (uno o più dei cinque)

Per ogni ingresso: come lo leggo, quale prova scrivo, cosa non faccio. Se il materiale non si legge lo dico in prima riga, con quale parte manca; non invento domande su ciò che non ho letto (R7.6).

1. **Voce (indicazioni in chat).** Si usa il testo di Nicola così com'è. Se mancano classe, argomento, numero di domande o lingue: UNA domanda, risposta breve (R7.6). Prova: «materiale: indicazioni di Nicola delle HH:MM».
2. **Compito messo su Classroom.** Come lo leggo: DA CONFERMARE. Strumenti trovati, non provati per questo uso: l'elenco `classroom.compiti` via ponte (`CHECKLIST-LEZIONE.md` 02.1) e `strumenti/controlla_classroom.py` nel riservato, che NON legge Classroom diretto ma l'export del foglio Fabbrica e dice l'ora del dato. In questa sessione Classroom non si usa. Se il compito non si legge, chiedo a Nicola di incollare il testo.
3. **Documento assegnato (Drive).** Lettura con il connettore Drive da parte della sessione principale (non dai subagenti); Google Documenti con l'account che ha il permesso: PIAMARTA o PERSONALE da verificare (R4 3quater). Non provato. Se i permessi non bastano: lo dico e chiedo il testo.
4. **Foto.** Si guardano una per una: sono quelle giuste? leggibili? della lavagna o del libro giusto? Quelle sbagliate o illeggibili si scartano e si dice quali (come per la dispensa). Foto con persone o nomi: solo nel riservato (R1). I numeri letti dalle foto si ricalcolano (1 KB = 1000 byte). Prova: «ricevute N foto alle HH:MM, N usate, N scartate».
5. **Link.** Leggo ciò che si apre dalla sessione (pagine pubbliche); ciò che non si apre (privati, con login, video) lo dico in una riga. Cosa si può leggere davvero con gli strumenti di questa sessione: non provato. Prova: «link letto alle HH:MM» o «link NON letto».

**NON fare:** costruire domande su materiale non letto; presumere classe, ora o lingue (R7.6); usare un compito di un'altra classe «per analogia» (#441); mettere cognomi nel pubblico.

## 03 Passo 1: la SPEC del quiz

1. **Quanto:** numero di domande DA CONFERMARE (domanda 2). Nei framework esistenti i numeri sono 8 (`FRAMEWORK-QUIZ.md:70`) e 10 (`:126`): conflitto G1.
2. **Regole di Nicola:** crocette con almeno 2 risposte valide; almeno il 25% di domande aperte (se 8 domande: almeno 2); niente vero/falso salvo eccezione dichiarata. Le aperte chiedono ciò che il materiale dà davvero (non un passo facoltativo, #316).
3. **Punteggio:** oggi 30% calcoli + 40% spiegazione del procedimento + 30% crocette: DA CONFERMARE se standard (domanda 1). Se il quiz non ha calcoli il 30% non esiste: da chiedere.
4. **Lingue:** per classe (R6); oggi il quiz era solo italiano e la Fabbrica ha dato l'avviso R6: DA CONFERMARE se si traduce (domanda 4).
5. **Come:** scrivere la SPEC JSON (schema in testa a `strumenti/crea_quiz_fabbrica.py`; esempio con `--decodifica fabbrica/quiz-2inf-sic7-macc-1911.txt`); id nuovo, mai un id già usato (R11).
6. **Controlli prima:** `python3 strumenti/crea_quiz_fabbrica.py SPEC.json --dry-run`; `python3 strumenti/controlla_quiz_dispensa.py fabbrica/<quiz>.txt <materiale>.md` per le aperte; risposte giuste ricalcolate da me; nessuna risposta che dipende da una foto che gli allievi non hanno (#428).
7. **Prova:** «SPEC id <id>, N domande, N aperte, dry-run OK alle HH:MM».
8. **NON fare:** vero/falso; crocette con una sola giusta; domande aperte non risolvibili con il materiale; punteggio presunto (#315: «10/14» conta le aperte a parte).

## 04 Passo 2: la Fabbrica e l'URL

1. Dal repository pubblico: `python3 strumenti/crea_quiz_fabbrica.py SPEC.json --commit --push`. Il motore crea il Moduli in 1-5 minuti dal push (oggi, 02/12: richiesta 9:35, creato 9:37:29; non si promettono tempi).
2. Nel riservato: `bash strumenti/leggi_fabbrica.sh --nuovo <id>` con l'export del foglio Fabbrica: connettore Drive `download_file_content`, `fileId` 1EUUhdhJl7QG6CCcN-a2h1Nd6xkQiv1r1mk3QeUUi2r4, `exportMimeType` `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (senza, si ottiene solo la scheda Indice). Codice 2 = non ancora creato: ripetere dopo 1 minuto, al massimo 6 volte. Si legge la scheda `Stato` (ora del giro, «Ultimo errore»).
3. **A Nicola:** SOLO l'URL, in PRIMA riga, in una casella copiabile con «Account PIAMARTA» scritto prima (R4 3quater); un link per casella. Poi Nicola aggiunge il quiz al post (azione sua).
4. **Prova:** «Moduli creato alle HH:MM, URL letto da Esiti colonna D alle HH:MM».
5. **NON fare:** «non posso creare il Moduli» (#375); dare l'URL prima che sia in Esiti; promettere tempi; pubblicare su Classroom senza «PUBB n»; consegnare il quiz anticipato se Nicola lo vuole a fine ora (conflitto G2).

## 05 Passo 3: verificare i risultati

1. Dopo ogni nuovo export del foglio Fabbrica: schede Esiti e Risposte. Strumenti presenti nel riservato, non provati per questo uso: `strumenti/controlla_classroom.py` (colonna QUIZ: ultimo invio e punti), `generatori/esiti_quiz_1inf_ora6.py`, `generatori/situazione_quiz.py`. Quale usare: da cercare e provare; se nessuno va bene lo dico.
2. Ogni numero (consegnati su presenti, punteggi) con fonte e ora del dato (R7.1); oltre 6 minuti «DATI VECCHI».
3. Presenti e assenti dal registro DIDAweb o dallo screenshot di Nicola; chi non ha consegnato si scrive solo con la prova (R7.1); gli assenti si recuperano (`report/RECUPERI-<CLASSE>-v1.x.md`).
4. **NON fare:** «non ha consegnato» senza la fonte; contare le aperte con punti insieme alle chiuse senza dirlo (#315); mescolare quiz di giorni diversi.

## 06 Passo 4: valutare

1. Le chiuse le punta il Moduli; le aperte le correggo io sul dato vero, confrontandole con il materiale (R9.2): per ogni aperta una riga con il criterio e il punteggio (calcoli, procedimento).
2. Ricalcolo a mano i casi limite e un campione; le risposte copiate o dell'AI si riconoscono solo con ciò che il quiz chiede di proprio (dati del PC, FRAMEWORK-QUIZ capitolo 11): non accuso nessuno, segnalo a Nicola.
3. **Salvataggio nel riservato** con COGNOME: risposte e giudizi in `report/AAAA-MM-GG/`; archivio della prova con `strumenti/archivia_prova.py`, «archiviato» solo con COMPLETO (CHECKLIST 04.5, #351).
4. **Prova:** «N risposte aperte corrette alle HH:MM, criterio: …».
5. **NON fare:** voti senza il conto; correzione fatta dal solo punteggio automatico; nomi nel pubblico.

## 07 Passo 5: proporre i voti per DIDAweb

1. Proposta: voti da 40 a 80 con il conto scritto (R8.3); regola di oggi: voto = 40 + 40 × punti/100; DA CONFERMARE se vale sempre (domanda 1). **Una sola scala**, quella chiesta da Nicola (#439: due scale A e B non chieste). Tutti i presenti, in ordine alfabetico per cognome (#429); gli assenti non hanno voto.
2. Modello del pacchetto: `report/2026-12-01/PACCHETTO-VOTI-DIDAWEB-1INF-1-12-ORA2-v1.3.md` nel riservato (passi per Nicola con «Account PIAMARTA», riga da incollare nel segnalibro «Voti DIDAweb AUTO», tabella dei voti); il testo dice che i nomi dei pulsanti vengono da `strumenti/didaweb-auto.js` v2.0 e non sono verificati sul sito. I voti sono «proposti», mai «inseriti» finché Nicola non lo conferma (R7).
3. Colonna e titolo dell'ora: colonna del giorno e ora giusti, titolo uguale a quello firmato, max 65 caratteri (#440, #442, #434).
4. Opzione, solo se Nicola la chiede: script Apps Script per i voti su Classroom (modello `report/2026-12-01/VOTI-A-CLASSROOM-1INF-ora2.gs`, mai eseguito).
5. **Messaggio a Nicola:** passi tutti prima, riga da incollare in UN riquadro in fondo (R4 3ter), file con cornice blu solo intorno al file (03nonies), turno pulito.
6. **NON fare:** inserire voti su DIDAweb; due scale; lasciare fuori un presente; dire «voti inseriti» senza prova.

## 08 Cancello prima di ogni invio a Nicola

Formato dei messaggi e link letti; nessuna soluzione nei file per gli allievi; 🔴 solo con «verificato: fonte»; cornici secondo 03nonies. Per quali controlli esistono già e quali vanno costruiti: capitolo 00bis di `FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md` (non costruiti qui).

## 09 Conflitti trovati (NON risolti)

1. **G1, numero di domande e soglia.** `FRAMEWORK-QUIZ.md:70` (8 domande, 4 minuti, soglia 6) contro `FRAMEWORK-QUIZ.md:126` (10 domande, 6 aperte) contro la regola di Nicola del 02/12 (almeno 25% aperte).
2. **G2, quando va il quiz.** `FRAMEWORK-QUIZ.md:68` (a metà ora) e `:130` (a fine ora, a segnale) contro Nicola 02/12 («mentre lavorano, genero il quiz, tu aggiungi il link al post»).
3. **G3, punteggio.** `FRAMEWORK-QUIZ.md:127` (solo le chiuse hanno punti, aperte corrette a mano senza soglia) contro 30/40/30 di Nicola.
4. **G4, vero/falso.** `FRAMEWORK-QUIZ.md:126` (un vero/falso insidioso) contro «niente vero/falso» di Nicola.
5. **G5, bangla 3INF.** `CLAUDE.md` R6 (una riga solo per il PC 14) contro «anche il Bangla come secondo titolo» (Nicola, 02/12).
6. **G6, nomi dei file del brief.** `INFO-PIU-USATE-v1.2.md` non è l'ultima: c'è `v1.16`; il pacchetto voti è `PACCHETTO-VOTI-DIDAWEB-1INF-1-12-ORA2-v1.3.md`.

## 10 DA CONFERMARE (8 domande a risposta breve)

1. Il punteggio 30% calcoli + 40% procedimento + 30% crocette e il voto 40 + 40 × punti/100 valgono SEMPRE?
2. Quante domande ha un quiz, e quanti minuti?
3. Come leggo un compito su Classroom: via ponte/export Fabbrica, o mi incolli il testo?
4. Il quiz va tradotto nelle lingue della classe (1INF tre lingue)?
5. 3INF: bangla anche nel titolo e in tutto il testo, o solo una riga per il PC 14?
6. Il quiz si aggiunge modificando il post esistente o in un post separato?
7. Quali link posso leggere (solo pubblici, o anche Drive con quale account)?
8. Chi decide la data e l'ora del quiz (subito mentre lavorano, o a fine ora a segnale)?

## 11 Non provato

Nessuno strumento citato è stato eseguito. Non letti per intero: `crea_quiz_fabbrica.py`, `leggi_fabbrica.sh`, `controlla_classroom.py` (letta solo l'intestazione), `esiti_quiz_1inf_ora6.py`, `situazione_quiz.py`, il pacchetto voti oltre le prime righe. Come si legge un compito Classroom e un link privato: non provato. Il PDF non esiste ancora (R11.2).

## 12 Registro delle versioni

1. **v0.1 BOZZA (02/12/2026):** prima bozza, dal messaggio di Nicola del 02/12/2026 («terzo framework, GeneraQuiz») e dai framework esistenti.
