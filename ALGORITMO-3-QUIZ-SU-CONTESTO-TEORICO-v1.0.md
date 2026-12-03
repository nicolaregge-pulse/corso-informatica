# ALGORITMO 3: AGGIUNGI QUIZ A UN CONTESTO (quiz su contesto teorico)

**Versione 1.0** — 03/12/2026. Area Docente, documento interno per Claude (non per i ragazzi). Nessun nome di allievo: gli esempi usano dati inventati e dichiarati tali.

**Changelog:** v1.0 (03/12/2026): prima versione, dai passi dettati da Nicola il 03/12/2026 (via coordinatore) e dalla sua correzione sul quiz pubblicato da Claude. Restano da confermare solo: quando esce il quiz, quante domande e minuti, punteggio e le altre voci del capitolo 07. Il capitolo 05 elenca 30 errori da evitare.

**A che cosa serve:** Dà a Claude, da solo, tutto quello che serve per aggiungere un quiz su Moduli Google a una lezione qualunque già svolta (con quiz già fatto, con documento, con sola spiegazione, con una serie di file, o spiegata a voce): generarlo con la Fabbrica, pubblicarlo, valutarlo e dare i voti per DIDAweb.

**Fonte dell'algoritmo:** parole di Nicola, 03/12/2026, in `/home/user/corso-informatica-riservato/report/2026-12-03/ALGORITMI-ESSENZIALI-v0.4.md` (riservato, versione 0.4). Qui le parole di Nicola sono riportate nell'ordine in cui le ha dette; ciò che non ha detto è nel capitolo 07 e non è inventato.

## 00 Come si usa

1. Leggi questo file per intero prima di iniziare. Ti basta questo file per fare la cosa perfetta senza errori (richiesta di Nicola, 03/12/2026).
2. Se questo file dice una cosa diversa da `/home/user/corso-informatica/CLAUDE.md` R1-R11, valgono R1-R11 (CLAUDE.md:11).
3. IO = Claude. TU = Nicola. «Tu» nei passi vuol dire Nicola.
4. Fai UN passo per volta. Il passo dopo parte solo quando Nicola lo dice (errore #441; FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:12). Se Nicola dice «aspetta il via», rispondi solo «Annotato» (R3.4, CLAUDE.md:66).
5. Ciò che non sta nei file e non l'ha detto Nicola NON si inventa: si chiede con UNA domanda a risposta breve (R7.6, CLAUDE.md:126). Le domande aperte di questo algoritmo sono nel capitolo 07.
6. Ciò che non hai potuto provare porta la scritta «non provato» (R7.5).
7. I capitoli sono sempre gli stessi nei tre algoritmi: 00 come si usa, 01 l'algoritmo in ordine, 02 regole, 03 lingue, 04 strumenti, 05 errori, 06 cancello, 07 domande aperte e non provato, 08 versioni.
8. Percorsi: pubblico `/home/user/corso-informatica` (senza nomi di allievi), riservato `/home/user/corso-informatica-riservato` (con i cognomi). I comandi indicati con `strumenti/...` si lanciano dalla radice del pubblico, salvo dove è scritto «nel riservato».
9. Limiti della sessione: al massimo 8 comandi Bash per turno e ogni comando Bash al massimo 600 caratteri; un comando più lungo si scrive in uno script nello scratchpad e si lancia da lì (CLAUDE.md:191-199, hook `limite-comandi.py`).
10. Sigle: PUBB (il comando con cui Nicola mi dice di pubblicare l'ora n su Classroom, scritto «PUBB n» con n da 1 a 6); DIDAweb (il registro elettronico della scuola, dove si firmano le ore e si mettono i voti); Allegato A (il documento che la scuola dà alla Regione con gli argomenti di ogni classe); Fabbrica (il foglio Google di Nicola con il motore che crea i Moduli dei quiz); Esiti (la scheda della Fabbrica con i link e i risultati dei quiz); PFP (la sigla dei file Word dell'Allegato A); RTL (la scrittura da destra a sinistra, come l'arabo); bacheca (la pagina HTML protetta da password dove stanno kit, PDF e testi da copiare, `docs/bacheca/`).

11. Questo è l'algoritmo 3 di 3. La parte quiz è la stessa dell'algoritmo 1: `ALGORITMO-1-SPIEGAZIONE-CON-QUIZ-v1.0.md`. L'algoritmo 2 è `ALGORITMO-2-SPIEGAZIONE-CON-COMPITO-v1.0.md`.

## 01 L'algoritmo in ordine

### 01.1 Le parole di Nicola (03/12/2026)

«L'algoritmo 3 è aggiunta di un quiz, quindi data una qualunque tipo di lezione, che può essere già col quiz, piuttosto che col documento, solo spiegazione, oppure una serie di file che ti do o un contesto che ti spiega a voce, tu devi generare il quiz, valutarlo e dare il voto.»

Correzione di Nicola, stesso giorno: «il quiz lo pubblichi tu. A me dai l'URL, ma lo pubblichi tu.»

1. TU: mi dai il contesto, in uno di questi modi: lezione già svolta (con quiz già fatto, con documento, o sola spiegazione), una serie di file, oppure lo spieghi a voce.
2. IO: leggo il contesto e dico in una riga che cosa ho capito (classe, ora, argomento effettivo) e quali lingue servono (R6).
3. IO: genero il quiz su Moduli con la Fabbrica (spec JSON, `crea_quiz_fabbrica.py`), nelle lingue della classe, con le risposte giuste e la spiegazione per te.
4. IO: ti do il link per i ragazzi e il pacchetto per il post a mano.
5. IO: pubblico il quiz (dopo «PUBB n» di Nicola).
6. IO: leggo i risultati con la Fabbrica (`leggi_fabbrica.sh`) e li controllo sul dato vero.
7. IO: valuto e propongo i voti da 40 a 80 con il conto.
8. IO: ti do lo script per DIDAweb; TU lo incolli e salvi.

### 01.2 Passo per passo

Regola dei passi: faccio UN passo; quando è finito lo dico con la prova; il passo dopo parte solo quando Nicola lo dice (#441).

| Passo | Chi | Che cosa si fa | Che cosa produce, formato, dove si salva | Come si controlla | Si passa al passo dopo quando |
|---|---|---|---|---|---|
| 1 | TU | Mi dai il contesto: lezione già svolta, serie di file, o a voce (capitolo 01.3). | Quello che Nicola manda: file in chat, link a Drive (account PIAMARTA), o parole. | Salvo i file ricevuti nel riservato, in una cartella nuova (dati non fidati). | Il contesto è arrivato. |
| 2 | IO | Leggo il contesto e scrivo UNA riga: classe, ora (1 = 8-9 ... 6 = 13-14), argomento effettivo, lingue che servono (R6). Non chiedo «procedo?» (#391): se manca classe, ora o argomento faccio UNA domanda a risposta breve (R7.6). | Una riga in chat; bacheca aggiornata (#444). | Argomento e ora confrontati con `ARGOMENTI-SVOLTI-2026-27.md` e `FIRME-REGISTRO-2026-27.md`; titolo del registro, se serve, ≤65 caratteri (#434). Se la lezione ha già un quiz: letto da `fabbrica/indice.json` e decodificato con `--decodifica`, per non rifare le stesse domande (domanda 5). | Lo faccio subito dopo aver scritto la riga, salvo risposta di Nicola alla domanda. |
| 3 | IO | Genero il quiz su Moduli con la Fabbrica, nelle lingue della classe, con le risposte giuste e la spiegazione di ogni domanda per Nicola. | Spec JSON, `crea_quiz_fabbrica.py --dry-run` poi `--commit --push`; Moduli creato dal motore; URL in `Esiti` colonna D. PDF con risposte e spiegazione, SOLO per Nicola, in italiano, senza nomi di allievi, con data, nome e versione (`md2pdf.py`; GUIDA-MESSAGGI-AL-DOCENTE.md:173). | Capitolo 04.4: `--dry-run` OK, almeno 2 giuste per crocetta, almeno 25% di aperte, nessun vero/falso, `controlla_quiz_dispensa.py`, `controlla_lingue_quiz.py`, URL letto in `Esiti`. Le domande stanno SOLO nel contesto ricevuto (#316). | L'URL è in `Esiti`. Non promettere tempi. |
| 4 | IO | Ti do il link per i ragazzi e il pacchetto per il post a mano. | URL in PRIMA riga in una casella copiabile con «Account PIAMARTA» scritto prima, un link per casella; pacchetto: titolo «G/M Ora N: quiz ...», testo del post, link, in riquadri (R2.3). PDF risposte con SendUserFile. | `controllo_regole.py --kit FILE`; titolo nel formato; nessuna frase vietata (capitolo 02); nessun cognome. | Nicola scrive «PUBB n». Quando esce il quiz: domanda 11 del capitolo 07; non inventare l'orario. |
| 5 | IO | PUBBLICO il quiz su Classroom SOLO dopo «PUBB n» scritto da Nicola in chat. | Compito senza scadenza, solo il quiz di quell'ora. Se il post esiste lo modifico, non ne creo un altro. | `bash strumenti/prima_di_pubblicare.sh "<titolo>" <CLASSE>`, poi pubblico, poi `python3 /home/user/corso-informatica-riservato/generatori/verifica_lezione.py <CLASSE>` VERDE di meno di 15 minuti. Se non riesco: prima riga «PUBB n NON riuscito: pubblica a mano» e sotto il pacchetto in riquadri (R2.5). A lezione in corso altre modifiche visibili agli allievi solo col «sì» di Nicola (02bis.3). Se va su Classroom o basta il link ai ragazzi: domanda 10. | `verifica_lezione.py` VERDE. |
| 6 | IO | Leggo i risultati con la Fabbrica e li controllo sul dato vero. | Export del foglio (connettore Drive, capitolo 04.4 punto 6) e `bash strumenti/leggi_fabbrica.sh <id>` nel riservato; risposte e voti salvati nel riservato con COGNOME (mai nel pubblico). | Confronto con la fonte (R9.2); aperte con punti contate a parte (#315); presenti dall'elenco del registro; «manca» solo con lettura fresca (fonte e ora, #185, #183); se un allievo fa il quiz più volte: domanda 2. | Nicola dice di valutare. |
| 7 | IO | Valuto e propongo i voti da 40 a 80 con il conto. | Tabella nel riservato `report/AAAA-MM-GG/VOTI-<CLASSE>-<tema>-vX.Y.md`: presenti in ordine alfabetico, voto con il conto scritto; assenti in un blocco a parte. | Formula: domanda 6 (quella del 02/12 è 40 + 40 x punti / 100). Il presente che non consegna ha 40; assenti e chi è in esperienza extrascolastica non si valutano (decisione di Nicola, 03/12/2026); una sola scala (#439); `archivia_prova.py` COMPLETO prima di dire «archiviato» (#351). | Nicola dice di passare a DIDAweb. |
| 8 | IO | Ti do lo script per DIDAweb; TU lo incolli e salvi. | UN riquadro di codice in fondo con il pacchetto di una riga; passi tutti prima (capitolo 04.5). | Data, ora e argomento letti dal registro o chiesti (#440); classe e materia giuste (#353). | Nicola salva su DIDAweb. Poi: firma 14:05, bacheca. |

### 01.3 I modi di dare il contesto (passo 1)

| Modo | Che cosa leggo | Dove |
|---|---|---|
| Lezione già svolta con quiz già fatto | Il quiz esistente (`python3 strumenti/crea_quiz_fabbrica.py --decodifica fabbrica/<id>.txt`), i suoi risultati nel foglio Fabbrica, l'argomento svolto | `fabbrica/indice.json`, `ARGOMENTI-SVOLTI-2026-27.md` |
| Lezione già svolta con documento | La dispensa o il documento (MD o PDF) | percorso dato da Nicola; per i PDF `pdftotext` se c'è, altrimenti non provato |
| Lezione già svolta con sola spiegazione | Le foto della lavagna e i PDF per la frontale di quell'ora | `report/AAAA-MM-GG/`, `bobine/corso/allegati/` |
| Serie di file | Tutti i file ricevuti; li conto e li elenco | cartella nuova nello scratchpad; per Drive capitolo 04.6 |
| A voce | Le parole di Nicola | la riga del passo 2 le riassume; non aggiungo argomenti che non ha detto |

Se il contesto è una lezione con un quiz già fatto, il nuovo quiz non ripete le stesse domande (domanda 5 del capitolo 07).
## 02 Regole che pesano su ogni passo

Le regole sono quelle di `CLAUDE.md` (v2.12). Ogni riga dice la regola in breve e dove sta (file:riga).

| Regola | Che cosa vuol dire per questo algoritmo | Dove |
|---|---|---|
| R1 Privacy (bloccante) | Nel pubblico gli allievi compaiono solo con il nome e una lettera (formato pubblico). Cognomi, voti dettagliati, note, motivi delle assenze e file degli allievi stanno solo nel riservato. La presenza o l'assenza di una lezione è un dato pubblico come il nome e una lettera. In chat gli allievi si indicano solo con il COGNOME (con il nome solo se due allievi hanno lo stesso cognome). Le password non si scrivono mai in chat. Nessun cognome nei messaggi dei commit del pubblico. | CLAUDE.md:26-41 (R1.4 a :40, password a :41) |
| R2 PUBB n (bloccante) | Mai Classroom senza «PUBB n» di Nicola scritto in chat. n = ora della giornata: 1 = 8-9, 2 = 9-10, 3 = 10-11, 4 = 11-12, 5 = 12-13, 6 = 13-14. Il pacchetto per il post a mano è SEMPRE pronto: titolo, testo, file e link, ognuno in un riquadro da copiare. Titolo «G/M Ora N: argomento breve», compito senza scadenza, solo il lavoro di quell'ora. Prima `bash strumenti/prima_di_pubblicare.sh "<titolo>"`, dopo `python3 /home/user/corso-informatica-riservato/generatori/verifica_lezione.py <CLASSE>`. «Pubblicato» solo con VERDE di meno di 15 minuti. Se il compito non risulta PUBLISHED la prima riga è «PUBB n NON riuscito: pubblica a mano» e subito sotto il pacchetto. Una ora per volta. | CLAUDE.md:43-58 |
| R3 Prefissi | PPP = in coda, nessun output, si consegna a «avanti». PRI = priorità. «Aspetta il via» = rispondo solo «Annotato». «Dammi», «fammi» = consegno appena pronto. | CLAUDE.md:60-68 |
| R4 Messaggi a Nicola (bloccante) | Prima riga: la cosa bloccante, da sola. Fuori dai riquadri al massimo 5 righe. Ogni passo è una frase che comincia con il verbo e dice il «dove» a parole. Prima di ogni passo l'account: PIAMARTA (Classroom, Moduli, Fogli, DIDAweb, Apps Script di Nicola) o PERSONALE (GitHub e riservato). Ogni cosa da copiare sta in un riquadro di codice, un valore per riquadro; un testo lungo o uno script sta in UN riquadro, in fondo, con i passi tutti prima. Ogni link: account scritto prima, casella copiabile, un solo link per casella. I file si mandano con SendUserFile, senza didascalia (caption), subito prima del riquadro. | CLAUDE.md:70-85 (3bis :77, 3ter :80, 3quater :81); `GUIDA-MESSAGGI-AL-DOCENTE.md` |
| Cornici dei messaggi | Schema fisso con file (GUIDA 03nonies): riga di quadratini VERDI, testo, riga di quadratini BLU, «NOME DEL FILE», il file, riga BLU, riga VERDE. Il blu racchiude solo il file; se non c'è un file non c'è blu. Cornici sempre aperte e chiuse, mai dispari. Dal 02/12 (GUIDA 03decies) i kit rossi e blu sono SOSPESI: in chat resta la cornice verde e i kit stanno sulla bacheca. Il testo di Nicola del 03/12 riporta ancora verde e blu: i due testi non sono stati riconciliati, vedi domanda 1 nel capitolo 07. | GUIDA-MESSAGGI-AL-DOCENTE.md:198-208 e :210-218 |
| R5 Registro | Firma entro le 14:05 solo per le ore che `FIRME-REGISTRO-2026-27.md` non dà come firmate («FIRMA ✓» verde, colonna Firma con data e ora, o «firmate» detto da Nicola; «Altro» giallo nelle presenze = presente). Titoli del registro al massimo 65 caratteri (02bis.1). Il titolo viene dalla voce dell'Allegato A di quella classe e di quella materia. Dopo il 30/10 sull'Allegato A si può solo TOGLIERE: se la voce esatta manca si usa la più vicina e lo si dice; non si propone mai di aggiungere voci. Sicurezza: i titoli li mette la direzione, fa fede il registro. | CLAUDE.md:87-104; CLAUDE.md:186; `programmi-ufficiali/2026-27/ALLEGATO-A-REGOLE-SINTESI-v1.0.md:64` (regola 9, solo togliere), `:66` (regola 11, Sicurezza), `:70` (regola 12, titoli = voci), `:89-107` (errori frequenti) |
| 02bis | (1) titoli del registro max 65 caratteri; (2) nelle pagine per gli allievi il codice allievo è il COGNOME, mai l'etichetta pubblica con nome e lettera; (3) nessuna modifica visibile agli allievi a lezione in corso (pagine e post Classroom) senza il «sì» di Nicola; (4) i messaggi a Nicola passano solo da «PER NICOLA n», tramite l'altra chat. | CLAUDE.md:184-189 |
| R7 Verifica prima delle parole (bloccante) | «Fatto», «pubblicato», «non ha consegnato», «manca» e ogni conteggio solo con la prova nello stesso messaggio: fonte e ora del dato (per esempio «letto da Drive alle 09:19»). «Pubblicato» solo con `verifica_lezione.py` VERDE. Un link al sito solo dopo «PUBBLICATO» di `bash strumenti/aspetta_pubblicazione.sh`. Ciò che non provi: «non provato». NON PRESUMERE, CHIEDI: numero, soglia, nome, PC, account, titolo, data che Nicola non ha detto vanno chiesti con una domanda sola. | CLAUDE.md:118-126 |
| R8.3 Voti | Voto proposto da 40 a 80 con il conto scritto. Prima i presenti in ordine alfabetico come nel registro, poi gli assenti in un blocco a parte. | CLAUDE.md:133-134 (R8.3) |
| R9 Ogni lavoro è un percorso (bloccante) | Il ragazzo vede sempre che cosa ha fatto, che cosa gli manca, dove deve andare adesso. La valutazione la controllo io sul dato vero prima di darla (:147). Mentre consegnano i dati si aggiornano ogni 2 minuti con un giro automatico (:148). Un bottone che consegna davvero, mai «copia, apri, incolla» (:150). Ogni passo ha un'immagine che lo spiega (:151). I quiz sono sempre su Moduli Google, con più risposte permesse (:152). Frasi da quinta elementare, un'azione per passo; per il contenuto si chiede all'assistente, non al prof (:153). | CLAUDE.md:143-156 |
| R10 Preparazione | Ordine fisso (R10.0): prima i titoli, poi Nicola decide quale lavoro, si pubblica SOLO l'ora in corso con PUBB n, poi si prepara il resto. Sempre un piano di deploy funzionante e PROVATO e il pacchetto per il post a mano. Materiale pronto prima della campanella. | CLAUDE.md:158-172 |
| Argomento PREVISTO e EFFETTIVO | Prima della lezione l'argomento è solo PREVISTO: mai sul registro, mai nei post. Dopo la frontale e le foto della lavagna diventa EFFETTIVO e SOLO ALLORA si fissano titoli del registro (max 65, voce dell'Allegato A), kit, quiz o compito, dispensa. Ogni cambio aggiorna a cascata bacheca, `ARGOMENTI-SVOLTI-2026-27.md`, PDF, dispensa in bozza, kit, quiz. Conflitto C15: R10.0 dice «prima i titoli»; vale la correzione di Nicola del 02/12 (capitolo 00ter). | FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:13 (cap. 00), :22-60 (00bis), :62-72 (00ter, conflitto a :72) |
| R11 Versioni e Git | Tutto versionato nel pubblico e nel riservato: `git pull --rebase`, commit, push. Versione nel nome del file e nell'intestazione, mai riusare un numero; a ogni cambio bump, changelog e riga in `INDICE-DOCUMENTI.md`. Documenti in MD + PDF. Le versioni già date in `docs/` non si cancellano. | CLAUDE.md:174-182 |

Altre regole che si usano spesso:

1. Frasi vietate nei testi per i ragazzi: «chiama il prof», «chiedi al prof», «alza la mano per farti controllare», e negli oggetti dei post «Il quiz di fine ora lo facciamo quando lo dico io» (GUIDA-MESSAGGI-AL-DOCENTE.md:186-188). Solo salute, comportamento o PC rotto vanno al docente.
2. Il PDF lavagna e la dispensa non contengono soluzioni dei calcoli; le soluzioni stanno in un file separato SOLO DOCENTE (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:16).
3. Unità: 1 KB = 1000 byte quando si ricalcolano i numeri della lavagna (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:15).
4. A fine ora: firma entro le 14:05, `ARGOMENTI-SVOLTI-2026-27.md`, bacheca (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:193).

## 03 Lingue per classe

La regola è R6 (CLAUDE.md:106-116). Si applica a ogni testo che arriva in mano agli allievi: dispensa, kit di Classroom, quiz, pagine. I materiali per Nicola sono sempre in italiano.

| Classe | Lingue per gli allievi | Che cosa cambia in pratica |
|---|---|---|
| 1INF | italiano, arabo e cinese | Dispensa, kit (titolo e descrizione), quiz e pagine in tutte e tre le lingue. L'arabo si scrive da destra a sinistra (RTL, `dir="rtl"`) con il font Amiri; il cinese con il font WenQuanYi Zen Hei. Il titolo del registro resta solo italiano. Il titolo di Classroom ha tutte e tre le lingue (errore #426). Nella pagina una riga «Ricopia sul quaderno» (R9.9). Le parole tecniche inglesi (commit, fork, merge) si scrivono una volta sola, nella loro colonna (REGOLE-COSTRUZIONE-TEORIA.md:46). |
| 2INF | solo italiano | Le pagine passano da `python3 strumenti/solo_italiano.py FILE.html` (toglie ogni testo zh, ar, bn e si ferma con errore se resta anche un carattere cinese, arabo o bengalese). I quiz non hanno le sigle inglesi dell'interfaccia di Windows (`strumenti/controlla_lingue_quiz.py` v1.1: i PC hanno Windows in italiano). |
| 3INF | italiano, più una riga in bangla sotto ogni frase solo per l'allievo del PC 14 | È la regola R6. Nicola il 02/12 ha detto «3INF anche il Bangla come secondo titolo»: i due testi non coincidono (conflitto C14, FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:243). Finché Nicola non risponde alla domanda 3 del capitolo 07 vale R6. Nota: `strumenti/genera_dispensa_pc.py` scrive il bangla «una riga per passo, non per frase» (righe 1-9 dello script). |
| 4TI | solo italiano | Niente traduzioni. |
| PDF per la frontale (lavagna) | sempre solo italiano | È un documento per Nicola, non per gli allievi (CLAUDE.md:106-116, punto 1; ALGORITMI-ESSENZIALI-v0.4.md:9). |

Dove sono font e RTL: `GUIDA-STRUMENTI-E-FILE.md:102-136` (capitolo 03). I PDF con arabo e cinese si fanno da HTML o con `MD2PDF_ARIOSO=1 python3 strumenti/md2pdf.py` (opzione descritta in `strumenti/md2pdf.py:13-28`: direzione giusta per it, ar, zh; i pezzi latini dentro una frase araba sono isolati). Traduzioni in arabo e cinese: sono mie e non riviste da un madrelingua, lo dico (R7.5).

Il codice allievo nelle pagine è il COGNOME (02bis.2, CLAUDE.md:187), in ogni lingua; con due omonimi si aggiunge il nome (errore #433).

Nei quiz della 1INF ogni testo ha le tre lingue nella stessa stringa, separate da « / » (esempio letto: `fabbrica/quiz-1inf-sic6-mecc-1111t.txt`, decodificato con `python3 strumenti/crea_quiz_fabbrica.py --decodifica`). Il controllo è `python3 -I strumenti/controlla_lingue_quiz.py`: esce con 1 se un quiz 1INF di `fabbrica/indice.json` non ha arabo e cinese. Se il quiz va tradotto o resta in italiano: domanda 4 del capitolo 07 (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:174, domanda 9).

### 03.1 Che cosa cambia in ogni pezzo dell'algoritmo 3

| Pezzo | 1INF | 2INF | 3INF | 4TI |
|---|---|---|---|---|
| Quiz su Moduli | tre lingue nella stessa stringa « / » (domanda 4) | solo italiano, senza sigle inglesi di Windows | italiano; bangla: domanda 3 | solo italiano |
| Titolo e testo del post Classroom | tre lingue | solo italiano | italiano; bangla: domanda 3 | solo italiano |
| PDF con risposte e spiegazione (per Nicola) | italiano | italiano | italiano | italiano |
| Titolo del registro | solo italiano | solo italiano | solo italiano | solo italiano |

## 04 Strumenti e come si usano

Ogni comando qui sotto è stato letto nel file indicato (esistenza verificata con `ls`, intestazione letta). «Provato» vuol dire che l'ho eseguito io; se non c'è scritto, non l'ho eseguito per questo uso: «non provato». Percorsi del pubblico partono da `/home/user/corso-informatica/`, quelli del riservato da `/home/user/corso-informatica-riservato/`.

### 04.1 PDF e documenti (tutti gli algoritmi)

| Strumento | Percorso | Che cosa fa e come si lancia |
|---|---|---|
| MD in PDF | `strumenti/md2pdf.py` (righe 1-5, 11, 121) | `python3 strumenti/md2pdf.py FILE.md AAAAMMGG Nome-Del-Pdf`. Il MD DEVE contenere «**Versione X.Y**». Il PDF si chiama `AAAAMMGG_Nome-Del-Pdf_vX.Y.pdf` e sta nella cartella del MD. Riquadri: riga che comincia con «> **Nota:**» (giallo), «> **Attenzione:**» (rosso), «> **Da confermare:**» (blu). `<<PAGINA>>` = salto pagina. Per arabo e cinese: `MD2PDF_ARIOSO=1` (font grande, direzione giusta it/ar/zh). |
| Regole dei messaggi | `strumenti/controllo_regole.py`; guida `strumenti/LEGGIMI-controllo_regole.md` (righe 5-12) | `python3 strumenti/controllo_regole.py --autotest` (prove), `--tutto`, `--pagine DIR_O_FILE` (cognomi nelle pagine), `--messaggio FILE` (testo esatto di un messaggio), `--kit FILE`, `--pacchetto FILE` (pacchetti `.md` del riservato, solo contenuto), `--post-esistenti FILE.txt`. Esce 1 se trova violazioni. Tipi citati nel framework: TITOLO-REGISTRO, COGNOME, COGNOME-VERO, CORNICE (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:54). |
| Hook dei messaggi | `.claude/hooks/controllo-messaggio.py`, `regole_messaggio.py`, `filtro_buon_senso.py`, `limite-comandi.py`, `promemoria-errori.py` | Partono da soli a fine risposta o prima di un comando (`.claude/hooks/LEGGIMI-controlli.md`). Se non risultano attivi (la sessione parte da `/home/user`), si rimettono con `python3 /home/user/corso-informatica/.claude/hooks/attiva-controlli-home.py` e si controlla la riga di battito in `/tmp/corso-hook-vivi.log` (REGISTRO-ERRORI-CLAUDE.md:2112-2113, errori #392 e #393). |
| Cancello di consegna | `/home/user/corso-informatica-riservato/strumenti/cancello_consegna_v1.1.py` | Lista di controllo prima di consegnare (REGISTRO-ERRORI-CLAUDE.md:2154). Come si lancia: non letto, «non provato». |
| Foto della lavagna in dispensa | `strumenti/inserisci_foto_dispensa.py` (righe 1-9) | `python3 strumenti/inserisci_foto_dispensa.py --versione 1.1 FOTO-02-06=/percorso/foto.jpg ...`; `--elenco elenco.txt`; `--prova DIR` (lavora solo le immagini); `--sfoca FOTO-xx=x,y,w,h` (rende illeggibili numeri di serie, codici). Scritto per la «Mini guida PC»: per altri argomenti non provato. |
| Dispensa PC | `strumenti/genera_dispensa_pc.py` (righe 1-9) | `python3 strumenti/genera_dispensa_pc.py --versione 1.0 [--nota "..."] [--rifai]`. Genera MD e PDF solo della «Mini guida: smontare, rimontare e installare Windows 10» (classe-2, classe-3 con bangla). Non è un generatore per argomenti qualsiasi. |
| Controllo leggibilità | `strumenti/controlla_leggibilita.py` | `python3 strumenti/controlla_leggibilita.py <dispensa>.md`. Avvisi GRAVI da correggere (frasi molto lunghe, esercizio con «scrivi» senza esempio). Non blocca da solo (CHECKLIST-LEZIONE.md:79). |
| Controllo PDF ragazzi | `strumenti/controlla_pdf_ragazzi.py` (righe 1-9) | `python3 strumenti/controlla_pdf_ragazzi.py <file>.pdf`. Nome file sicuro (minuscole, cifre, trattini, punto), nessuna nota tecnica nel PDF, pagine non fitte (oltre 150 parole = avviso), copia scaricabile su origin/main. Esce 1 se c'è un GRAVE. Il download vero resta «non provato» da qui (CHECKLIST-LEZIONE.md:80). |
| Teoria a schede | `REGOLE-COSTRUZIONE-TEORIA.md` | Ordine di lavoro (cap. 01, riga 9), struttura della pagina (cap. 03, riga 21), cosa entra (cap. 04, riga 33), lingue (cap. 05, riga 42), tabelle (cap. 06), compito (cap. 07, riga 54), prova prima di consegnare (cap. 08, riga 63). |

### 04.3 Kit di Classroom, pacchetto per il post a mano, pubblicazione

| Strumento | Percorso | Che cosa fa e come si lancia |
|---|---|---|
| Nessun doppione | `strumenti/prima_di_pubblicare.sh` (righe 1-8) | `bash strumenti/prima_di_pubblicare.sh "<titolo>" [classe]`. Legge l'ultimo elenco `classroom.compiti` archiviato dal ponte. Esce 0 = via libera, 1 = il post esiste già (si modifica), 2 = elenco vecchio o assente (si accoda prima `classroom.compiti` e si aspetta), 3 = manca il titolo. |
| Verifica della lezione | `/home/user/corso-informatica-riservato/generatori/verifica_lezione.py` | `python3 /home/user/corso-informatica-riservato/generatori/verifica_lezione.py <CLASSE>`. «Pubblicato» solo con VERDE di meno di 15 minuti (CLAUDE.md:55; CHECKLIST-LEZIONE.md:33). |
| Sito pronto | `strumenti/aspetta_pubblicazione.sh` | `bash strumenti/aspetta_pubblicazione.sh` dopo il push: scrive «PUBBLICATO <hash>» quando GitHub Pages ha finito. Il link al sito si dà solo dopo (R7.3). |
| Pubblicare dalla coda | `/home/user/corso-informatica-riservato/coda/` e `strumenti/automazione-corso.gs` (righe 389-453, 890-940 secondo `report/2026-12-01/CATALOGO-AZIONI-024-v1.0.md` righe 35-36) | File `coda/AAAA-MM-GG_CLASSE_nome.json` (titolo, descrizione, pdf, doc, moduli, bozza); modello `coda/modelli/sicurezza-deepfake.json`. Si pubblica SOLO con «PUBB n» di Nicola (R2). Le azioni `classroom.compito_modifica`, `compito_cancella`, `annuncio` sono sensibili: solo con il «sì» di Nicola (CATALOGO-AZIONI-024-v1.0.md:64-69). Dalla sessione Claude non risulta alcun accesso diretto a Classroom (CATALOGO-AZIONI-024-v1.0.md:75): tutto passa dal ponte Apps Script (account PIAMARTA, giro ogni 5 minuti, `comandi/README.md`). |
| Esempio di pacchetto | `report/2026-12-01/PACCHETTO-1INF-MARTEDI-1-12-v1.2.md` | Scheda di decisione, titoli per il registro (un riquadro per titolo), titoli per Classroom «G/M Ora N: argomento», piani A, B, C. Mostra il formato dei titoli: «1/12 Ora 1: Dal binario al decimale, passo per passo». |
| Bacheca | `strumenti/bacheca_aggiungi.py`, `strumenti/bacheca_cifra.py`, `strumenti/controllo_bacheca_domani.py`; sorgente `/home/user/corso-informatica-riservato/bacheca/bacheca-sorgente.json` (solo citato, non si modifica a mano) | `python3 strumenti/bacheca_aggiungi.py [opzioni] ID CLASSE TIPO "Titolo" STATO URL [FILE_TESTO.md]`, poi `BACHECA_PWD=... python3 strumenti/bacheca_cifra.py` (la password non si scrive mai in chat, R1.5). Dal 02/12 i kit, i PDF e i testi da copiare stanno sulla bacheca (`docs/bacheca/`), in chat resta un messaggio verde breve (GUIDA-MESSAGGI-AL-DOCENTE.md:216). |

Formato del kit (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:157-165): 1) TITOLO «G/M Ora N: argomento breve» in un riquadro; 2) DESCRIZIONE di che cosa si fa, in un riquadro, nelle lingue della classe; 3) eventuali LINK con informazioni aggiuntive, un link per riquadro con l'account scritto prima; 4) l'allegato (la dispensa), che Nicola carica lui. Compito senza scadenza, solo il lavoro di quell'ora. Il quiz NON fa parte del kit.

### 04.4 Fabbrica dei quiz (cruciale)

Che cos'è: i quiz sono Moduli Google creati dal motore della Fabbrica (un foglio Google di Nicola, account PIAMARTA). Io scrivo un file in `fabbrica/` e faccio il push; il motore crea il Moduli al giro successivo (circa 1-2 minuti il 02/12: richiesta 9:35, creato 9:37:29; non si promettono tempi). «Non posso creare il Moduli» è sbagliato (#375).

1. Documenti: `fabbrica/LEGGIMI.md` (righe 1-8 per le tipologie), `fabbrica/indice.json` (elenco dei lavori), `FRAMEWORK-QUIZ.md`, passi 5 e 6 di `FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md` (righe 167-189).
2. Spec JSON (letta in `strumenti/crea_quiz_fabbrica.py` righe 17-22 e 39-80). Campi obbligatori: `id`, `titolo`, `descrizione`, `conferma`, `domande`, `classe`. Facoltativi: `mescola` (default true), `tipologia_lezione` (default `quiz`), `sicurezza_ora`.
   1. `id`: nuovo, mai riusato, formato `quiz-<classe minuscola>-...` con classe 1inf, 2inf, 3inf o 4ti (per esempio `quiz-2inf-1203-ora2`, inventato per l'esempio). Se un id esiste già (in `indice.json` o come file) si sceglie un id nuovo con un suffisso (b, c). La classe deve comparire nell'id.
   2. Ogni domanda: `tipo` (`singola` = una sola risposta giusta; `multi` = almeno 2 giuste; `paragrafo` = aperta, senza risposte), `t` (testo), `s` (elenco `[["risposta", true]]`, almeno 2, senza doppioni), `sp` (spiegazione), `punti` (intero da 1 in su, richiesto anche per le aperte: righe 63-64).
   3. Il controllo dei cognomi non è nello strumento: lo fa l'hook del commit (righe 21-22).
3. Comandi (dal pubblico):
   1. `python3 strumenti/crea_quiz_fabbrica.py SPEC.json --dry-run` stampa l'esito e non scrive niente («OK controlli: N domande, M punti»).
   2. `python3 strumenti/crea_quiz_fabbrica.py SPEC.json --commit --push` scrive il file e la riga in `indice.json`, fa commit e push (con `pull --rebase` prima).
   3. `python3 strumenti/crea_quiz_fabbrica.py --decodifica fabbrica/X.txt` stampa la spec di un quiz esistente (utile come modello).
4. Prima di dire «quiz pronto»:
   1. `python3 strumenti/controlla_quiz_dispensa.py fabbrica/<quiz>.txt <dispensa>.md` (una aperta non può chiedere ciò che la dispensa dà solo in un passo «facoltativo», #316);
   2. `python3 -I strumenti/controlla_lingue_quiz.py` (1INF: italiano, arabo e cinese; 2INF: niente sigle inglesi di Windows);
   3. controllo dei cognomi: nessun nome di allievo nel quiz (R1).
5. Regole di Nicola sui quiz (02/12/2026, FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:174): tutte le crocette con almeno 2 risposte valide (cioè tipo `multi` con almeno 2 giuste); almeno il 25% di domande aperte; niente vero/falso salvo eccezione dichiarata; punteggio del 02/12: 30% calcoli, 40% spiegazione del procedimento, 30% crocette. Se vale per tutte le lezioni: domanda 6 del capitolo 07. R9.7 (CLAUDE.md:152): risposte multiple permesse. Il Moduli è sempre su Moduli Google, mai sul sito.
   Attenzione, conflitto C2 e C3 (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:231-232): `FRAMEWORK-QUIZ.md:126-127` dice «più aperte che chiuse», le aperte senza punti e senza soglia; la regola di Nicola del 02/12 sopra è più recente e vale per il quiz di oggi.
6. Leggere il link e i risultati (account PIAMARTA per il foglio; connettore Google Drive, solo nella sessione principale: i subagenti non lo usano):
   1. connettore Drive `download_file_content` con `fileId` `1EUUhdhJl7QG6CCcN-a2h1Nd6xkQiv1r1mk3QeUUi2r4` e `exportMimeType` `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`. Senza `exportMimeType` si ottiene solo la scheda Indice (`/home/user/corso-informatica-riservato/strumenti/leggi_fabbrica.sh`, righe 1-5);
   2. nel riservato: `bash strumenti/leggi_fabbrica.sh --nuovo <id>` (copia l'export in `storico/fabbrica-export/AAAA-MM-GG-HHMM/fabbrica.xlsx` e stampa Esiti), poi `bash strumenti/leggi_fabbrica.sh <id>` per rileggere;
   3. nella scheda `Esiti`, colonna D, c'è l'URL del Moduli quando è pronto; codice 2 = non ancora creato. Si ripete lo scarico finché c'è l'URL (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:172).
7. Le schede del foglio Fabbrica che servono (`fabbrica/LEGGIMI.md`): `Esiti` (link e risultati), `Ris <id>` (una scheda per quiz), `Situazione <CLASSE>` (una riga per allievo, una colonna per quiz, cella = miglior % o MANCA; solo docente, con cognomi, righe 13-14), `Situazione pubblica <CLASSE>` (solo nome e una lettera, righe 34-35), `Sicurezza <CLASSE>`. MANCA = nessuna risposta con prova; NON ABBINATA = risposte arrivate da abbinare alle email (righe 37-41). Con più versioni dello stesso quiz (campo `versioni` di `indice.json`) per ogni allievo vale il risultato MIGLIORE (righe 54-62). La scheda `Risposte <id>` (testo di ogni risposta e punti per domanda) fa parte del motore v2.22, PREPARATO ma NON ATTIVO (righe 70-71): non contarci.
8. Strumenti di lettura e correzione già esistenti nel riservato (`generatori/`): `situazione_quiz.py`, `esiti_quiz_1inf_ora6.py`, `correggi_quiz_3inf.py`. Non provati per questo uso: se nessuno va bene, lo dico e correggo dal foglio.
9. Giro dei risultati ogni 2 minuti mentre consegnano (R9.3, CLAUDE.md:148), con un giro automatico che non dipende dalla chat. Come si attiva per un quiz nuovo: non letto, «non provato».
10. Moduli in più lingue (1INF): ogni testo ha le tre lingue nella stessa stringa separate da « / ». Esempio decodificabile: `fabbrica/quiz-1inf-sic6-mecc-1111t.txt`.

### 04.5 Voti e script per DIDAweb

1. Scala: voto proposto da 40 a 80 con il conto scritto (R8.3, CLAUDE.md:133). Il presente che non consegna ha 40. Chi è in esperienza extrascolastica non si valuta (decisione di Nicola, 03/12/2026). Gli assenti non hanno voto. La lista parte dall'elenco dei presenti del registro, in ordine alfabetico per cognome (#429). Il voto lo decide Nicola.
2. Conto del voto: scrivilo per esteso accanto al voto. Per il quiz la formula del 02/12 è 40 + 40 × punti / 100 (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:185); vale per tutte le lezioni? domanda 6 del capitolo 07.
3. Segnalibro: `/home/user/corso-informatica-riservato/strumenti/didaweb-auto.js` («Voti DIDAweb» v2.0, righe 1-6). Dal pacchetto crea la colonna (NUOVO VOTO con la data della lezione), scrive i voti e l'argomento, chiede conferma e SALVA. Non pubblica alle famiglie. Se la pagina si ricarica dopo la creazione della colonna, il pacchetto resta in memoria: si clicca di nuovo il segnalibro. Il nome del segnalibro nei passi: nel testo di Nicola è «Voti DIDAweb»; il pacchetto del 01/12 diceva «Voti DIDAweb AUTO» (report/2026-12-01/PACCHETTO-VOTI-DIDAWEB-1INF-1-12-ORA2-v1.3.md): quale nome c'è nella barra di Nicola, domanda 8 del capitolo 07.
4. Formato del pacchetto, UNA riga: `gg/mm/aaaa h n | Argomento | COGNOME;voto COGNOME;voto ...`. Esempio con dati inventati: `03/12/2026 h 2 | Titolo di esempio | ROSSI;70 BIANCHI;55 DE LUCA;40`. Il cognome si riconosce per parole: con un cognome doppio si scrive intero (per esempio «DE LUCA»). Il segnalibro segnala: non trovati, nome che vale per più alunni, voti già presenti (non li sovrascrive), voti fuori da 40-100 (funzioni `scrivi` e `resoconto` del file).
5. Data, ora e argomento NON si presumono (#440, R7.6): si chiedono a Nicola o si leggono dallo screenshot del registro. L'argomento è il titolo FIRMATO sul registro, al massimo 65 caratteri.
6. Passi di Nicola (tutti sull'account PIAMARTA): 1) chiudere l'eventuale finestra del pacchetto precedente (#431); 2) aprire DIDAweb, Registro del docente, scegliere la classe e la materia; 3) cliccare la scheda «VALUTAZIONI»; 4) cliccare il segnalibro preferito; 5) incollare il pacchetto nella finestra «Incolla il pacchetto preparato da Claude (una riga)»; 6) cliccare «Ok»; 7) controllare il resoconto e i voti in giallo; 8) cliccare «SALVA». Il pacchetto sta in UN riquadro di codice in FONDO al messaggio, i passi tutti prima (R4 3ter).
7. Segnalibro per la firma: `/home/user/corso-informatica-riservato/strumenti/didaweb-firma.js` v1.2. Pacchetto: `gg/mm/aaaa | CLASSE h n=Argomento | CLASSE h n=Argomento`, per esempio `07/10/2026 | 3INF h5=Situazione voti e libro dei lavori | 3INF h6=Sito migliorato su GitHub` (righe 1-8 del file). Un clic = una ora firmata; chiede conferma prima di ogni firma. La firma si verifica dall'argomento salvato e dal nome del docente, non dal bottone «Firma».
8. Segnalibro alternativo: `/home/user/corso-informatica-riservato/strumenti/didaweb-voti-incolla.js` (legge la tabella dagli appunti; v0.1, non provato).
9. Generatori già usati: `generatori/didaweb_voti_2inf_assemblaggio_v1.0.js` e `generatori/didaweb_voti_1inf_ora6_v1.0.js` (script con i voti dentro; per l'assemblaggio del 03/12 «non provato su DIDAweb»). Il metodo di oggi è il pacchetto di una riga con il segnalibro (#350).
10. Per Classroom (non per DIDAweb) esiste un modello di script dei voti: `report/2026-12-01/VOTI-A-CLASSROOM-1INF-ora2.gs` (imposta solo `draftGrade` e `assignedGrade`, `DRY_RUN` true = prova, richiede il servizio Classroom API). Non è richiesto da questo algoritmo (lo script è per DIDAweb); non si usa senza che Nicola lo chieda.

### 04.6 Documenti Google, Drive e ponte Apps Script (cruciale per l'algoritmo 2)

1. Connettore Google Drive della sessione (account PERSONALE). Legge la cartella dell'account PIAMARTA solo se Nicola l'ha condivisa. Chiamate usate il 03/12 (bobina `bobine/corso/2026-12-03_bobina_b09df496.md`, righe 842 e 936-940): `search_files` con `parentId = '<id della cartella>'`, con `modifiedTime > '<data ISO>'`, con `title contains '...'`; `read_file_content` per leggere il testo di un documento; `download_file_content` per scaricare (anche l'export xlsx della Fabbrica). Il campo `fileSize` aiuta: 1024 byte = documento vuoto o con solo il titolo (osservato il 03/12, non regola scritta); un file di pochi KB ha testo.
2. Classroom NON è leggibile da questa sessione (CATALOGO-AZIONI-024-v1.0.md:75). Lo stato «Consegnato» sta solo negli screenshot di Nicola (cito il file e l'ora, #425) oppure nelle schede `Consegne <CLASSE>` del foglio Fabbrica quando il motore le scrive (`fabbrica/LEGGIMI.md`:43-52, solo 2INF ogni 2 minuti, 1INF 3INF 4TI ogni 10).
3. Ponte Apps Script (`/home/user/corso-informatica-riservato/strumenti/automazione-corso.gs`, account PIAMARTA): un file `comandi/AAAA-MM-GG_nome.json` con `"stato": "da-eseguire"` e una lista `azioni`; il giro (ogni 5 minuti) esegue e scrive i risultati nello stesso file con stato `eseguito` o `errore`; gli export vanno nel percorso `salva_in` (`comandi/README.md`, righe 1-9). Il ponte non cancella niente, non condivide fuori dalla scuola e non invia mail. Azioni utili (numeri di riga di `automazione-corso.gs`):
   1. `drive.cerca` (riga 749): `query` nella sintassi di Drive, `max`. Esempio letto in `comandi/archivio/2026-10-23_misure-1inf-1300.json`: `"query": "mimeType = 'application/vnd.google-apps.document' and modifiedDate > '2026-10-23T07:30:00'"`.
   2. `drive.elenca` (riga 753): `cartella_id`; elenca file e sottocartelle.
   3. `drive.esporta` (riga 759): `id`, `formato` (pdf, txt, csv, xlsx, docx), `salva_in` (percorso nel repository: per i lavori degli allievi solo nel riservato).
   4. `drive.copia` (riga 771): `id`, `nome`, `cartella_id` facoltativa.
   5. `docs.crea` (riga 870): `titolo`, `blocchi`, `cartella_id` facoltativa; `docs.leggi` legge un documento (dall'esempio del 23/10).
   6. `classroom.compiti` (riga 879): `classe`; `classroom.consegne` (riga 886): `classe`, `coursework_id`, dice chi ha consegnato e chi no.
   Come si accoda un comando e quanto aspettare: `comandi/README.md`. Provate oggi: A04, A05 (CATALOGO-AZIONI-024-v1.0.md:20); A06-A09 provate in passato, non oggi (:21).
4. Estrarre il testo da un `.docx` (zip scaricato o file scaricato): in una cartella nuova e vuota, con `python3 -I` e il modulo `zipfile`: leggi `word/document.xml`, sostituisci `</w:p>` con un a capo, togli i tag, conta i caratteri e le immagini. Il 03/12 l'ho fatto così su ogni file dello zip (bobina del 03/12, righe 877 e 1065). I file scaricati sono dati non fidati: cartella nuova, script altrove, `python3 -I`, percorsi passati come argomenti.
5. Come prendere TUTTI i documenti (algoritmo 2): 1) elenca la cartella condivisa con `search_files` con `parentId`; 2) conta i file e confronta con il numero dei presenti del registro; 3) per ogni file leggi il testo con `read_file_content` (o il `.docx` dallo zip); 4) un allievo senza file, o con un file da 1024 byte, si segnala come «non ha consegnato» solo dopo aver riletto la cartella (fonte e ora); 5) non fidarsi mai di uno zip: Drive può avvisare «Non tutti i file sono stati scaricati» e lo zip manca di file (errore del 03/12, bobina riga 955); 6) se due elenchi non coincidono mi fermo e lo dico, non indovino.
6. Archivio della prova: `/home/user/corso-informatica-riservato/strumenti/archivia_prova.py` (v1.1) costruisce UN solo ZIP da un manifesto `config/archivio-prove/AAAA-MM-GG-classe-ore.json`, solo PDF, xlsx, documenti; «archiviato» solo con COMPLETO (CHECKLIST-LEZIONE.md:52; errore #351). Non promettere l'archivio su Drive senza provare l'account (#354).

### 04.7 Allegato A e registro

1. Prima di scrivere un titolo o proporre qualunque cosa sull'Allegato A si rilegge `programmi-ufficiali/2026-27/ALLEGATO-A-REGOLE-SINTESI-v1.0.md` (CHECKLIST-LEZIONE.md:77) e le due fonti `programmi-ufficiali/2026-27/NOTE-DA-DISCUTERE.md` e `COME-SI-AGGIORNA-ALLEGATO-A.md`.
2. Regole che pesano di più (ALLEGATO-A-REGOLE-SINTESI-v1.0.md): dopo il 30/10 si può solo TOGLIERE, mai aggiungere (:64, regola 9); la voce esatta manca = si usa la più vicina e lo si dice; eccezione unica già usata: Etica professionale della 4TI (:65); Sicurezza: i titoli li mette la direzione e fa fede il registro (:66); i titoli del registro sono voci dell'Allegato A di quella classe e materia (:70); si dice «file vecchio» solo dopo `python3 strumenti/annualita_pfp.py FILE.docx` (:45, errore #421); blocco, materia, classe e file giusto non si presumono, si chiedono con UNA domanda (:83).
3. Dove si cerca la voce, in ordine (:71): 1) Word più recente della scuola; 2) `programmi-ufficiali/2026-27/registro-allegati.json` e `PROGRAMMI-DI-MASSIMA-2026-27.md`. `MIE-PARTI-ALLEGATO-A.md` è STORICO (avviso a riga 6): non è l'Allegato A di quest'anno, anche se CLAUDE.md:92-96 lo cita.
4. Registro e argomenti: `ARGOMENTI-SVOLTI-2026-27.md` (voce dell'Allegato A per ogni ora), `FIRME-REGISTRO-2026-27.md` (ore firmate; il titolo firmato è quello del pacchetto, #442). Le ore non firmate si ricordano in aula entro le 14:05 (R5.1).

## 05 Errori da evitare (30)

Ogni riga: il numero del registro (`REGISTRO-ERRORI-CLAUDE.md`), che cosa è successo, come si evita, quale controllo lo intercetta. Dove un controllo automatico non esiste c'è scritto «controllo manuale».

| N. | Che cosa succede | Come si evita | Quale controllo lo intercetta |
|---|---|---|---|
| #441 | Passo o compito sviluppato per analogia con un'altra classe, senza che Nicola lo avesse chiesto (compito 4TI sul firewall, 01/12; REGISTRO-ERRORI-CLAUDE.md:2278). | Si fa solo il passo in corso. Il passo dopo parte solo quando Nicola lo dice (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:12). Mai «per analogia». | controllo manuale: prima di iniziare un passo scrivo per me «Nicola l'ha detto alle HH:MM». Nessuno strumento (registro: controllo D). |
| #434 | Titolo per il registro di 78 caratteri: DIDAweb lo ha tagliato a 68 e «banda condivisa» è andato perso (REGISTRO-ERRORI-CLAUDE.md:2234). | Titolo del registro al massimo 65 caratteri, con l'essenziale all'inizio (CLAUDE.md:186). | `python3 strumenti/controllo_regole.py`, tipo TITOLO-REGISTRO. Non controlla che l'essenziale stia all'inizio: lo guardo io. |
| #442 | Il titolo dell'ora nel pacchetto era diverso dal titolo firmato sul registro (REGISTRO-ERRORI-CLAUDE.md:2285). | Il titolo del pacchetto si copia da `FIRME-REGISTRO-2026-27.md` (titolo firmato), non si riscrive. Se il titolo cambia, cambia anche la voce dell'Allegato A. | controllo manuale: confronto lettera per lettera con `FIRME-REGISTRO-2026-27.md`. Il confronto automatico è «da costruire» (registro #442). |
| #444 | La bacheca mostrava ancora «Domani: proposte da scegliere» a lezione già fatta (REGISTRO-ERRORI-CLAUDE.md:2300). | A ogni evento (scelta di Nicola, foto, file, presenze, firma, kit, quiz, voti) aggiorno il sorgente della bacheca e dico la prova con l'ora (FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:59). Ogni cambio di argomento aggiorna a cascata bacheca, `ARGOMENTI-SVOLTI-2026-27.md`, kit e quiz o compito (:68). | `python3 strumenti/controllo_bacheca_domani.py` (solo il blocco «Domani»). Il resto è controllo manuale. |
| #438 | PDF della frontale e kit consegnati dopo cinque solleciti, il 01/12 (REGISTRO-ERRORI-CLAUDE.md:2257). | I 3 PDF sono pronti PRIMA che Nicola arrivi in classe (R10.5, CLAUDE.md:172). Se un pezzo non è pronto, lo dico subito con l'ora prevista di consegna. | controllo manuale: nessun controllo sul ritardo rispetto alla campanella («da costruire», registro #438). |
| #447 | Ricorrenza di #438: kit, dispensa e quiz consegnati dopo sette solleciti, il 02/12 (REGISTRO-ERRORI-CLAUDE.md:2321). | Dopo una richiesta di kit o quiz con ora di lezione, la prima risposta arriva entro pochi minuti con l'ora di consegna prevista. Non prometto tempi che non conosco. | controllo manuale: nessun hook lo verifica («da costruire», registro #447). |
| #375 | «Non posso creare il Moduli» (19/11 e ancora il 02/12 alle 9:36): è sbagliato, il Moduli si crea con la Fabbrica (REGISTRO-ERRORI-CLAUDE.md:1993 e :2323). | Scrivo la spec JSON e lancio `python3 strumenti/crea_quiz_fabbrica.py SPEC.json` (capitolo 04). Mai la frase «non posso creare il Moduli». | `.claude/hooks/controllo-messaggio.py`, funzione `avviso_non_posso_moduli` (REGISTRO-ERRORI-CLAUDE.md:3). |
| #422 | Messaggi lunghi, sigle mie non spiegate («Fabbrica», «Esiti»), pallino rosso senza azione, «errore» senza file e riga (REGISTRO-ERRORI-CLAUDE.md:2150). | Fuori dai riquadri al massimo 5 righe. Ogni sigla mia si spiega la prima volta. Ogni «errore» cita file e riga (R7.1). | `.claude/hooks/regole_messaggio.py` (hook di fine risposta, blocca). Soglie in `config/soglie-messaggi.json` del riservato. |
| #390 | Domande inutili, dati già nei file chiesti a Nicola, messaggi troppo lunghi: «io perdo il 50% del tempo con te» (stima di Nicola, REGISTRO-ERRORI-CLAUDE.md:2094). | Prima di chiedere cerco nei file. Una sola domanda per messaggio, con risposte brevi (R7.6, CLAUDE.md:126). | `.claude/hooks/filtro_buon_senso.py` (dentro `controllo-messaggio.py`): blocca dati già nei file, messaggi lunghi, più domande, frasi ripetute. |
| #391 | Un ordine già dato da Nicola trattato come informazione: chiedo «vuoi che lo faccia?» invece di farlo (REGISTRO-ERRORI-CLAUDE.md:2101). | Se Nicola l'ha detto, lo faccio. Niente «procedo?», «te lo preparo?», «aspetto il tuo ok». Eccezioni: PUBB n, firma, pubblicazione, azioni distruttive, «aspetta il via» (R3.4). | `.claude/hooks/filtro_buon_senso.py`, controllo 7. |
| #420 | Cinque titoli del registro in UN solo riquadro invece di cinque caselle (REGISTRO-ERRORI-CLAUDE.md:2136). | Un valore per riquadro: titoli, nomi di file, link. Solo un testo lungo o uno script sta in UN riquadro (R4 3ter, CLAUDE.md:80). | `.claude/hooks/controllo-messaggio.py`, controllo (nn) `controllo_valori_in_un_riquadro`. |
| #423; #432 | Testo dopo il documento tra due righe blu invece che in cornice verde; ricomparso il 30/11 sera come #432 (REGISTRO-ERRORI-CLAUDE.md:2157 e :2220). | Il blu incornicia solo il file. Schema in `GUIDA-MESSAGGI-AL-DOCENTE.md:198-208` (sezione 03nonies). Dal 02/12 vale anche 03decies (:210-218): in chat resta la cornice verde, i kit stanno sulla bacheca. Conflitto con il testo di Nicola: domanda 1 del capitolo 07. | Il controllo A2 su verde e blu è sospeso dal 02/12 (`KIT_COLORATI_SOSPESI = True`, GUIDA:217). Restano attivi la cornice verde obbligatoria e la cornice verde rotta in `controllo_regole.py`. Il resto è controllo manuale. |
| #426 | Titoli Classroom della 1INF dati solo in italiano: mancavano arabo e cinese (REGISTRO-ERRORI-CLAUDE.md:2178). | Per la 1INF il titolo di Classroom ha italiano, arabo e cinese. Il titolo del registro resta solo italiano (R6, CLAUDE.md:106-116). | controllo manuale (registro #426, controllo D). Per i quiz: `python3 -I strumenti/controlla_lingue_quiz.py`. |
| #428 | Scaletta senza le voci scritte alla lavagna e colori riferiti a una foto che i ragazzi non hanno (REGISTRO-ERRORI-CLAUDE.md:2192). | Nei testi per i ragazzi ogni riferimento a una foto o a un colore ha la voce scritta per intero accanto (R9.8). | controllo manuale (registro #428, controllo D). |
| #433 | L'etichetta pubblica (nome e una lettera) usata come codice allievo nelle pagine: con due omonimi la consegna è ambigua (REGISTRO-ERRORI-CLAUDE.md:2227). | Nelle pagine per gli allievi il codice allievo è il COGNOME, con il nome solo per gli omonimi (CLAUDE.md:187). L'etichetta pubblica (nome e una lettera) serve solo per mostrare i dati nel pubblico. | `python3 strumenti/controllo_regole.py --pagine FILE`, tipo COGNOME. |
| #439 | Documento voti con due scale A e B invece dei voti chiesti, senza dire perché B era più alto (REGISTRO-ERRORI-CLAUDE.md:2264). | Una sola lista di voti, con la scala che Nicola ha chiesto. Se non so quale scala, UNA domanda (R7.6). | controllo manuale (registro #439, controllo D). |
| #440 | Nome della colonna di DIDAweb «G 1 H 2» dedotto senza il mese: ne esiste una di ottobre (REGISTRO-ERRORI-CLAUDE.md:2271). | Data, ora e argomento del pacchetto si chiedono a Nicola o si leggono dallo screenshot del registro. Non si deducono (R7.6). | Il segnalibro `strumenti/didaweb-auto.js` v2.0 legge nome e mese della colonna. La verifica del pacchetto è manuale. |
| #429 | Lista voti non in ordine alfabetico e presente non consegnato dimenticato (REGISTRO-ERRORI-CLAUDE.md:2199). | La lista parte dall'elenco dei presenti del registro, in ordine alfabetico per cognome (R8.3, CLAUDE.md:133). Il presente che non consegna ha 40. Gli assenti non hanno voto. | controllo manuale: conto le righe contro i presenti e cito la fonte e l'ora (registro #429, controllo D). |
| #431 | Il segnalibro DIDAweb ha rifiutato lo script perché era ancora aperto il pacchetto vecchio (REGISTRO-ERRORI-CLAUDE.md:2213). | Primo passo dei passi di Nicola: chiudere l'eventuale finestra del pacchetto precedente (clic su «Annulla»). | controllo manuale (registro #431, controllo D). |
| #350 | Modalità già decise cambiate: voti DIDAweb con uno script da Console, poi di nuovo col pacchetto; codice non in un riquadro in fondo (REGISTRO-ERRORI-CLAUDE.md:1858). | Si usa il segnalibro con il pacchetto di UNA riga. Codice in UN riquadro in fondo al messaggio, passi tutti prima (R4 3ter, CLAUDE.md:80). | Avviso «codice non in fondo» nell'hook `controllo-messaggio.py` (registro, intestazione v3.35). |
| #353 | Script dei voti dato per il lotto sbagliato (REGISTRO-ERRORI-CLAUDE.md:1873). | Prima di dare il pacchetto controllo classe, data, ora e materia, e li scrivo in una riga sopra il pacchetto. | controllo manuale. |
| #315 | Domande aperte non contate: «10/14» letto come risultato finale (REGISTRO-ERRORI-CLAUDE.md:1683). | Le aperte con punti si contano sempre a parte: «10/14» vuol dire «10 chiuse + aperte da correggere» finché il foglio non dice altro (CHECKLIST-LEZIONE.md:78). | controllo manuale. |
| #316 | Domanda aperta che chiedeva un dato dato dalla dispensa solo in un passo «facoltativo»: 10 allievi su 21 a zero (REGISTRO-ERRORI-CLAUDE.md:1688). | Prima di dire «quiz pronto» lancio `python3 strumenti/controlla_quiz_dispensa.py fabbrica/<quiz>.txt <dispensa>.md`. | `strumenti/controlla_quiz_dispensa.py` (esce 1 se c'è un avviso). |
| #328 | Dispense poco chiare per ragazzi delle medie; PDF con note tecniche o nome file strano (REGISTRO-ERRORI-CLAUDE.md:1748; CHECKLIST-LEZIONE.md:79-80). | Prima di consegnare: `python3 strumenti/controlla_leggibilita.py <dispensa>.md` (nessun avviso GRAVE) e `python3 strumenti/controlla_pdf_ragazzi.py <file>.pdf` (nome sicuro, nessuna nota tecnica, pagine non fitte). | Gli strumenti `controlla_leggibilita.py` e `controlla_pdf_ragazzi.py` (non bloccano da soli: li lancio io). |
| #269 | Soglia «7 su 10» presunta nel post e nei quiz (REGISTRO-ERRORI-CLAUDE.md:1440). | Una soglia, un numero di domande o dei minuti che Nicola non ha detto si CHIEDE (R7.6). Nel testo per i ragazzi non si scrive. | controllo manuale (R7.6, CLAUDE.md:126). |
| #173 | Quiz pubblicato come pagina del sito invece che su Moduli (REGISTRO-ERRORI-CLAUDE.md:73). | Un quiz è una prova e sta SEMPRE su Moduli Google; la copia sul sito è solo ripasso (R9.7, CLAUDE.md:152). | `python3 /home/user/corso-informatica-riservato/generatori/verifica_lezione.py <CLASSE>`: ROSSO se nel compito di un quiz manca il link al Modulo (CHECKLIST-LEZIONE.md:71). |
| #174 | Compito creato due volte: Nicola l'aveva già creato a mano (REGISTRO-ERRORI-CLAUDE.md:66). | Prima di ogni post: `bash strumenti/prima_di_pubblicare.sh "<titolo>" <CLASSE>`. Se il post esiste si modifica, non si crea (R2.4.1, CLAUDE.md:52). | `strumenti/prima_di_pubblicare.sh` (esce 0 = via libera, 1 = esiste già, 2 = elenco vecchio o assente). |
| #172 | Tre ore pubblicate insieme invece di una (REGISTRO-ERRORI-CLAUDE.md:61). | Una ora per volta: PUBB n non sblocca le ore dopo (R2.6, CLAUDE.md:57). | controllo manuale: titolo del post «G/M Ora N: ...» con un solo N. |
| #351 | Prova «archiviata» in più ZIP separati e cartella incompleta (REGISTRO-ERRORI-CLAUDE.md:1863). | Una cartella con TUTTO, un solo ZIP. Dico «archiviato» solo quando il controllo dà COMPLETO (CHECKLIST-LEZIONE.md:52). | `/home/user/corso-informatica-riservato/strumenti/archivia_prova.py` (controllo di completezza). |
| #182 | Il cruscotto prendeva l'ultimo segnale di ogni ragazzo invece del massimo (REGISTRO-ERRORI-CLAUDE.md:29). | Con più invii dello stesso quiz decido per iscritto quale invio conta (ultimo o migliore) e lo scrivo nel conto. Quale regola vale per i quiz: domanda 2 del capitolo 07. | controllo manuale: confronto «ultimo» e «migliore» e dico se coincidono. |

## 06 Lista di spunta finale (cancello)

Prima di consegnare ogni passo a Nicola passa questa lista. Se un punto non torna, non invii e rifai. Il cancello generale è nel capitolo 00bis di `FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md:43-55` (sette controlli, due già esistenti in parte, gli altri «da costruire»).

Per ogni messaggio a Nicola:

- [ ] Prima riga: la cosa bloccante, da sola (R4.1).
- [ ] Fuori dai riquadri al massimo 5 righe (hook `regole_messaggio.py`).
- [ ] Ogni sigla mia è spiegata la prima volta (#422).
- [ ] Cornice verde aperta e chiusa; blu solo intorno a un file, se c'è un file (GUIDA 03nonies, :198-208).
- [ ] Il file è mandato con SendUserFile, senza didascalia, subito prima del riquadro blu di chiusura.
- [ ] Ogni passo comincia con un verbo, dice il «dove» a parole e prima l'account (PIAMARTA o PERSONALE).
- [ ] Ogni link è in una casella copiabile, un link per casella, con l'account scritto prima.
- [ ] Un valore per riquadro; un testo lungo o uno script in UN riquadro in fondo (#420, #350).
- [ ] Nessun cognome nel pubblico; in chat solo COGNOME (R1).
- [ ] Ogni «fatto», «pubblicato», «manca» e ogni conteggio ha fonte e ora; ciò che non provo dice «non provato» (R7).
- [ ] Nessuna domanda inutile e nessuna richiesta di conferma su un ordine già dato (#390, #391).
- [ ] Passo dopo: aspetto il via di Nicola (#441).
- [ ] La bacheca è aggiornata all'evento e lo dico con l'ora (#444).
- [ ] `python3 strumenti/controllo_regole.py --messaggio FILE` sul testo esatto, se il messaggio è importante.

Per questo algoritmo, passo per passo:

- [ ] Passo 2: una riga con classe, ora, argomento effettivo e lingue; nessuna domanda ovvia e nessun «procedo?» (#390, #391).
- [ ] Passo 3: id del quiz NUOVO; `--dry-run` OK; crocette con almeno 2 giuste (tipo `multi`), almeno 25% di aperte, nessun vero/falso; le domande stanno nel contesto ricevuto (#316); `controlla_lingue_quiz.py` senza errori; URL letto in `Esiti` colonna D.
- [ ] Passo 4: URL in prima riga con «Account PIAMARTA»; pacchetto per il post a mano pronto; PDF risposte con SendUserFile; nessuna soglia, nessun tempo inventato (#269).
- [ ] Passo 5: «PUBB n» di Nicola presente in chat; `prima_di_pubblicare.sh` esito 0; `verifica_lezione.py` VERDE di meno di 15 minuti; altrimenti «PUBB n NON riuscito: pubblica a mano» e pacchetto.
- [ ] Passo 6: risultati letti con fonte e ora; «manca» solo con lettura fresca; aperte a parte.
- [ ] Passo 7: voti con il conto; tutti i presenti in ordine alfabetico; 40 al presente che non consegna; assenti ed extrascolastici fuori; una sola scala; salvati nel riservato.
- [ ] Passo 8: data, ora, argomento chiesti o letti dal registro; titolo ≤65 caratteri; primo passo «chiudi il pacchetto precedente»; riquadro unico in fondo.
- [ ] Nel pubblico nessun cognome; il quiz non contiene nomi di allievi.

## 07 Domande aperte a Nicola e non provato

### 07.1 Domande aperte (risposta breve, una per riga)

Nicola ha detto: «tu devi generare il quiz, valutarlo e dare il voto». Restano da confermare solo queste cose.

1. Cornici: in chat vale solo la cornice verde (GUIDA 03decies, 02/12) oppure verde fuori e blu intorno al file (03nonies)?
2. Se un allievo fa il quiz più volte, vale l'ultimo invio o il migliore?
3. Bangla per la 3INF: solo una riga sotto ogni frase per il PC 14 (R6) o anche nel titolo e in tutto il testo?
4. Il quiz della 1INF va tradotto in arabo e cinese o resta in italiano?
5. Se la lezione ha già un quiz, il nuovo è un quiz diverso o una nuova versione dello stesso (campo `versioni` del foglio Fabbrica, vale il risultato migliore)?
6. Punteggio e voto: 30% calcoli, 40% procedimento, 30% crocette e voto 40 + 40 x punti / 100 valgono per tutte le lezioni, anche per questo quiz?
7. Dove salvo i file che mi dai (nel riservato, in quale cartella)?
8. Il segnalibro si chiama «Voti DIDAweb» o «Voti DIDAweb AUTO»?
9. Con quali parole mi dici che l'argomento è quello effettivo?
10. Il quiz lo pubblico su Classroom (modificando il post della lezione o con un post nuovo) o basta dare il link ai ragazzi?
11. Quando esce il quiz (a metà ora, a fine ora, a un tuo segnale), quante domande e quanti minuti?

### 07.2 Non provato

1. Nessuno strumento citato è stato eseguito per scrivere questo documento, salvo `md2pdf.py` e `controllo_regole.py` sul documento stesso.
2. Come leggere un PDF di contesto: lo strumento (`pdftotext`) non è stato verificato qui.
3. `situazione_quiz.py`, `esiti_quiz_1inf_ora6.py`, `correggi_quiz_3inf.py`, `cancello_consegna_v1.1.py`: esistono, non letti.
4. La pubblicazione su Classroom con il ponte (A08, A09): letta nel catalogo, non provata oggi. Classroom non è leggibile da questa sessione.
5. Il giro dei risultati ogni 2 minuti per un quiz nuovo: come si attiva non è stato letto.
6. Il segnalibro `didaweb-auto.js` su DIDAweb oggi: non provato. Motore Fabbrica v2.22: preparato, non attivo.
7. Traduzioni in arabo e cinese: mie, non riviste da un madrelingua.
8. I numeri di riga sono quelli dei file al 03/12/2026.

## 08 Registro delle versioni

1. v1.0 (03/12/2026): prima versione, dai passi dettati da Nicola il 03/12/2026 e dalla sua correzione («il quiz lo pubblichi tu, a me dai l'URL»). Sostituisce l'idea di bozza `ALGORITMO-3-QUIZ-SU-CONTESTO-TEORICO-v0.1-BOZZA`, mai scritta. Fonti lette: come per l'algoritmo 1.
