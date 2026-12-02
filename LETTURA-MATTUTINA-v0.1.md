# Lettura mattutina delle regole

**Versione 0.1** — 02/12/2026 — per Nicola e per Claude, da leggere a ogni avvio (2 minuti). Richiesta di Nicola del 02/12/2026.

**Perché serve una lettura vera.** Il 19/11 e di nuovo il 02/12 Claude ha scritto «non posso creare il Moduli» (#375), anche se la procedura del mattino c'era: leggere in fretta non basta. Questa pagina ha solo dati presi dai file, con file e riga. **Sigle:** R1…R11 = le regole numerate di `CLAUDE.md`; PUBB n = il comando con cui Nicola fa pubblicare l'ora n; hook = controllo automatico che parte da solo; VERDE = verifica passata; «controllo A» = c'è un controllo automatico, «D» = non c'è nessun controllo (come scritto nel registro).

## 1 Le 10 regole più usate

Come le ho scelte: ho contato quante volte ogni regola è citata in 5 documenti (registro errori, checklist, controlli, promemoria, mappa): R7 86, R4 46, R5 27, R9 21, R1 20, R2 19, R8 19, R10 10, R11 10, R6 8, R3 7. Poi ho preso la riga che serve ogni giorno.

| N | Fai così | Fonte (file, riga) |
|---|---|---|
| 1 | Scrivi «fatto», «pubblicato», «manca» solo con la prova: da dove viene il dato e a che ora. | `CLAUDE.md` 120-122; `CHECKLIST-LEZIONE.md` 33 |
| 2 | Se un numero, un nome o un orario non l'ha detto Nicola, fai UNA domanda breve. Non inventarlo. | `CLAUDE.md` 126 (R7.6, citata 37 volte nel registro) |
| 3 | Prima di chiedere, cerca in file, cartelle e messaggi di oggi. Chiedi solo se non c'è, e scrivi dove hai cercato. | `.claude/promemoria-errori.md` 17 |
| 4 | Prima riga del messaggio: la cosa che blocca, da sola. Poi poche righe. | `CLAUDE.md` 72-73 |
| 5 | Codice e testi da copiare: UN riquadro solo, in fondo. I passi stanno tutti prima e cominciano con un verbo. | `CLAUDE.md` 75, 80, 82 |
| 6 | Ogni link: prima l'account (PIAMARTA o PERSONALE), poi il link in una casella, un link per casella. | `CLAUDE.md` 77, 81 |
| 7 | Su Classroom pubblichi solo dopo «PUBB n» e dopo `prima_di_pubblicare.sh`. Scrivi «pubblicato» solo con VERDE di meno di 15 minuti. | `CLAUDE.md` 47, 52, 122 |
| 8 | Firma del registro entro le 14:05: leggi `FIRME-REGISTRO-2026-27.md` e ricorda solo le ore non firmate. | `CLAUDE.md` 89 |
| 9 | Nomi dei ragazzi: nel pubblico solo «Nome I.», in chat solo il COGNOME. Mai password in chat. | `CLAUDE.md` 30, 40, 41 |
| 10 | Cruscotto e voti: scrivi l'ora del dato (oltre 6 minuti: «DATI VECCHI»). Il voto lo controlli tu sul dato vero. | `CLAUDE.md` 135, 147 |

Da non scordare (sezione 02bis): titoli del registro al massimo 65 caratteri; nelle pagine dei ragazzi il codice allievo è il COGNOME; nessuna modifica visibile ai ragazzi a lezione in corso; messaggi a Nicola solo da «PER NICOLA n» (`CLAUDE.md` 186-189). Lingue per classe: R6, `CLAUDE.md` 106-116.

## 2 I 10 errori più fatti

**Metodo.** Ho letto `REGISTRO-ERRORI-CLAUDE.md` v3.68 (2305 righe) e ho trovato 377 voci con numero # (da #38 a #444). Ho messo ogni voce in UNA famiglia, a mano, leggendo titoli e prime righe; l'elenco dei numeri è in `strumenti/conta_errori_famiglie.py` (lo rilanci e rifai il conto). «Dal 18/11» = voci da #356 in poi (64 voci).

| N | Famiglia di errori | Voci | Ultimi numeri # | Ultima volta | Strumento che previene |
|---|---|---|---|---|---|
| 1 | Messaggi al docente: cornici, riquadri, ordine, lunghezza, sigle non spiegate | 48 (10 dal 18/11) | #432 #423 #422 #420 #392 | 30/11, riga 2220 | Sì: `controllo-messaggio.py` (#420, #422, #423). #432 è tornato senza un controllo nuovo. |
| 2 | Cruscotto e bacheca con dati vecchi o non coerenti | 42 (2 dal 18/11) | #444 #389 #345 #341 #332 | 02/12, riga 2300 | Sì ma tardi: `controlla_controlli.py --fine-giornata`; `controllo_bacheca_domani.py` (#444). |
| 3 | Dire «fatto», «pubblicato», «a posto» senza prova o senza averlo provato | 36 (1 dal 18/11) | #393 #354 #333 #314 #277 | 24/11, riga 2115 | In parte: solo «pubblicato» e «non ha consegnato». Il controllo su «fatto» è stato tolto il 04/11. #354 e #393: nessuno. |
| 4 | Pagine e dispense per i ragazzi poco chiare, troppo lunghe o nella lingua sbagliata | 36 (5 dal 18/11) | #428 #427 #426 #385 #384 | 30/11, riga 2192 | In parte: `controlla_leggibilita.py`, `controlla_pdf_ragazzi.py`. #426-#428: nessuno. |
| 5 | Presumere o interpretare invece di chiedere (R7.6) | 33 (10 dal 18/11) | #441 #440 #430 #379 #371 | 01/12, riga 2278 | Nessuno: c'è solo la regola R7.6. #440 e #441: nessun controllo. |
| 6 | Pubblicare: doppioni, più ore insieme, PUBB e «via» non rispettati | 26 (1 dal 18/11) | #387 #335 #270 #235 #225 | 20/11, riga 2073 | Sì: `prima_di_pubblicare.sh` e `controlla_kit.py` (nel riservato). |
| 7 | Strumenti rotti o fermi (script, ponte, hook, commit) | 19 (3 dal 18/11) | #419 #418 #377 #321 #313 | 26/11, riga 2129 | In parte: `controllo-messaggio.py`. #419: nessuno. |
| 8 | Dire «non posso» o chiedere a Nicola invece di cercare nei file | 17 (12 dal 18/11) | #425 #424 #391 #390 #383 | 30/11, riga 2171 | Sì: `filtro_buon_senso.py`; avviso sul «non posso» del Moduli (#375). #424 e #425: nessuno. |
| 9 | Quiz sbagliati (domande, punteggio, formato) | 17 (0 dal 18/11) | #316 #315 #297 #292 #278 | 12/11, riga 1688 | Sì: `controlla_quiz_dispensa.py` (#316). #292: da fare. |
| 10 | Registro, firma, voti e titoli per DIDAweb | 16 (6 dal 18/11) | #442 #439 #434 #431 #429 | 01/12, riga 2285 | In parte: `controllo_regole.py` (titoli al massimo 65 caratteri). #439 e #442: nessuno. |

**Più attive da 18/11:** «non posso»/chiedere invece di cercare 12, presumere 10, formato messaggi 10, registro e voti 6, pagine per i ragazzi 5. **Seguono:** link e account 13 (ultimo #360) · report orari e controlli di fine giornata 13 (ultimo #443) · nomi di allievi dove non devono stare 12 (ultimo #433) · materiale in ritardo 3 (ultimo #438). Le altre 46 voci sono episodi isolati, non in famiglia.

**Non ho potuto contare:** (a) quali controlli scattano più spesso: nessun file registra i blocchi (`/tmp/corso-hook-vivi.log` dice solo che l'hook è partito; i messaggi bloccati non finiscono nelle bobine), quindi la sezione 1 si basa sulle citazioni, non sui blocchi veri; (b) i numeri #1-#37 (serie vecchia con altra numerazione) e i numeri non presenti nel file: #192-#195, #290, #436 e da #394 a #417; (c) quante volte è successo davvero: il registro ha una voce per episodio, ma a volte più episodi stanno nella stessa voce. «Soluzioni nei file degli allievi»: nessuna voce (la parola «soluzion» compare solo in #39 e #90, con altro senso).

## 3 Come rendere la lettura reale (solo proposte: CLAUDE.md e hook non toccati)

1. **Sezione «Regole lette» all'avvio.** Il primo messaggio del giorno porta 5-10 righe «regola, file, riga N». Un controllo di avvio in `controllo-messaggio.py` apre il file e verifica che la riga esista e contenga la regola; se no, blocca. L'idea c'è già per verifiche e lezioni (`.claude/promemoria-errori.md` 19): si estende all'avvio. Limite: prova che il file è stato aperto, non che è capito.
2. **Una pagina di 10 righe a ogni avvio.** La sezione 1 di questa pagina, rigenerata ogni mattina dal registro con `conta_errori_famiglie.py`, messa in testa al promemoria al posto delle 15 voci lunghe (circa 350 parole). Non invecchia perché i numeri si ricalcolano.
3. **Prova di lettura a campione.** Ogni mattina uno script sceglie 2 regole a caso e fa una domanda con risposta controllabile (per esempio «quanti caratteri al massimo per un titolo del registro?»: 65). Se la risposta è sbagliata, ROSSO in `controlla_controlli.py`. Dopo 2 settimane si rifà il conto di questa tabella e si confrontano le famiglie «non posso», presumere e formato messaggi.

**Non provato:** che la lettura riduca gli errori (manca una misura prima e dopo); le proposte 1-3 non sono costruite né provate.
