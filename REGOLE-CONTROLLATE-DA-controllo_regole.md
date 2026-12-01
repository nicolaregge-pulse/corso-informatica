# Regole controllate da `strumenti/controllo_regole.py`

**Versione 1.3** — 01/12/2026 — documento interno (nessun nome di allievi). Ordine del docente, 1/12/2026: «stessi errori da mesi; serve un controllo meccanico, non di memoria».

Lo strumento legge le regole ALLA FONTE a ogni esecuzione (il file e la riga si cercano per testo, non per numero fisso) e le cita verbatim in ogni violazione. Se una frase sorgente cambia, l'autotest dice «FONTE NON TROVATA» e va aggiornata la tabella `FONTI` in cima al programma.

## 1. Regola, controllo, fonte

| # | Regola (sintesi) | Controllo (tipo) | Si applica a | Fonte |
|---|---|---|---|---|
| 1a | L'identificativo/codice dell'allievo è il COGNOME (+ nome solo per gli omonimi), mai «Nome I.» | `COGNOME`: «iniziale del cognome», «Nome I.» (in contesto di accesso), «Non scrivere il cognome intero», «nome e iniziale», varianti in arabo e cinese, regex di tipo `\s[A-Z]\.` | pagine, messaggi, pacchetti | `CLAUDE.md` R1.4 (riga 40) e R7.4 (riga 124); `REGOLE-NOSTRE-CLAUDE-NICOLA.md` 2.21 «Nomi doppi» |
| 1b | In chat solo COGNOME, non «COGNOME Nome» | `COGNOME` su «COGNOME Nome» | messaggi, pacchetti | `CLAUDE.md` v2.11 (riga 225) |
| 1c | Nel pubblico nessun cognome vero (file, commit, test) | `COGNOME-VERO` (elenco in `config/nomi-controllo.json` e negli elenchi dei presenti del riservato; MAI stampato, solo «presente in file:riga») | pagine, ultimi 100 commit, file dello strumento | `CLAUDE.md` R1.1-R1.2 |
| 2 | Messaggio normale in cornice 🟩; documento con 🟦 + «📄 NOME ⬇️» + [file] + 🟦; kit Classroom 🟥 con TITOLO e OGGETTO in riquadri e nessun altro testo; mai testo tra due 🟦; mai finire con 🟦 (kit rossi esclusi) | `CORNICE` | messaggi, kit | `GUIDA-MESSAGGI-AL-DOCENTE.md` 03bis, 03sexies, 03octies |
| 3 | Poche righe: al massimo 5 righe di testo fuori dai riquadri | `MAX-RIGHE` | messaggi | `CLAUDE.md` R4.2 («Poche righe»); il numero 5 è l'ordine 1/12 |
| 4 | 🔴 solo in prima riga e con un verbo d'azione imperativo | `ROSSO` (elenco finito di verbi in `VERBI`) | messaggi | `CLAUDE.md` R4.1 e R4.3; l'ordine 1/12 |
| 5 | «fatto», «verificato», «pubblicato» solo con prova (fonte e ora) nello stesso messaggio | `PROVA` | messaggi, kit; pacchetti solo «verificato» e «pubblicato» | `CLAUDE.md` R7.1 |
| 6a | Un solo file (SendUserFile) per messaggio | `UN-FILE` (conta i segnaposto `[file…]` e «SendUserFile») | messaggi, kit | `GUIDA-MESSAGGI-AL-DOCENTE.md` 03octies («un solo kit e un solo PDF») |
| 6b | Nessuna nota interna per altre chat nel testo per Nicola («NOTA PER TE», «non per Nicola», «BOZZA», «OK n»; l'etichetta «PER NICOLA n:» è ammessa, v1.3) | `NOTA-INTERNA` | messaggi, kit | ordine 1/12; `CLAUDE.md` R4.1-R4.2 |
| 7 | Post Classroom già pubblicato: si MODIFICA, non si crea | `POST-ESISTENTE` (titoli «G/M Ora N: …» dal registro) | messaggi, kit, pacchetti | `CLAUDE.md` R2.4.1; `CHECKLIST-LEZIONE.md` riga 72 |
| 8 | Ogni link in una casella di codice, uno per casella, con l'account (PIAMARTA/PERSONALE) scritto prima | `LINK` | messaggi, kit, pacchetti | `CLAUDE.md` R4 3bis e 3quater |
| 9 | Sigle (PUBB, PFP, PPP, PRI, KPI, DIDAweb, Allegato A) spiegate nello stesso messaggio | `ACRONIMO` | messaggi, kit, pacchetti | `METODOLOGIA-CORSO.md` cap. 14; ordine 1/12 |
| 10 | Titoli per il registro DIDAweb: al massimo 65 caratteri, essenziale all'inizio (il campo «Argomento» tronca: 78 caratteri tagliati a 68, «banda condivisa» perso). Non vale per Classroom «G/M Ora N: …» | `TITOLO-REGISTRO` (sezioni «Titoli per il registro», etichette «Registro, ora N», campo registro dei kit; riquadri e righe di tabella) | messaggi, kit, pacchetti | `CLAUDE.md` R5.2 («circa 40 caratteri»); `CLAUDE.md` v2.12, 02bis punto 1; ordine di Nicola 1/12 |

Il registro dei post pubblicati si ricava da: righe «post Classroom … pubblicato» di `report/LINK-UTILI.md` (riservato), eventuali `report/*/PUBBLICATI*.md`, e `--post-esistenti FILE.txt`.

## 2. Non controllabile meccanicamente (onesto)

1. **Il senso** di una frase: una sigla «spiegata» è solo cercata con uno schema («PUBB (…)», «PUBB = …», «PUBB, il …»); una spiegazione sbagliata passa.
2. **Una prova vera**: `PROVA` vede che nel messaggio ci sono un'ora e una parola di fonte, non che il dato sia vero (R7 resta una verifica a mano o con `verifica_lezione.py`).
3. **Il verbo d'azione**: con un elenco finito; un verbo valido ma non in elenco dà un falso allarme (si aggiunge a `VERBI`).
4. **La cosa «bloccante» in prima riga**: si controlla solo la forma del 🔴, non se è davvero la cosa più importante.
5. **Account giusto**: si controlla che PIAMARTA/PERSONALE compaia tra le righe prima della casella (4 nei messaggi, 12 nei pacchetti), non che sia quello corretto (R4 3quater).
6. **Cognomi nei file cifrati o in immagini** e nomi non presenti negli elenchi del riservato: non visti.
7. **Un solo SendUserFile**: nel testo di un messaggio si usa il segnaposto `[file: nome.pdf]`; lo strumento non vede le chiamate vere (le vede `controllo-messaggio.py` dalla trascrizione).
8. **Ordine dell'ora** (titolo registro, kit, quiz, PDF risposte, 03septies) e «turno pulito» (03octies): richiedono la sequenza dei messaggi, non il testo di uno.
9. **Pagine allievi**: oltre ai cognomi, il resto (frasi semplici, un'azione per passo, immagini, bottone che consegna) resta a `.claude/hooks/controlli_pagine.py` e alla lettura umana.
10. **Tensione tra regole**: R1.2 ammette ancora «Nome I.» come visualizzazione nei cruscotti, mentre l'ordine 1/12 lo vieta come identificativo/codice; lo strumento segnala «Nome I.» nelle pagine solo se la riga parla di accesso/codice/scrivere. Da chiarire con il docente e scrivere in `CLAUDE.md`.
11. **Limite delle 5 righe e regola sulle sigle**: oggi sono solo nell'ordine del docente e in `regole_messaggio.py`; non c'è una riga di `CLAUDE.md` da citare (la citazione è la riga più vicina più la nota «ordine 1/12»).

12. **Titolo del registro: «essenziale all'inizio»**: si controlla solo la lunghezza (65), non il contenuto; un titolo fuori dai blocchi riconosciuti («Titoli per il registro», «Registro, ora N», campo registro dei kit) non viene visto.

## 3. Registro delle versioni

1. v1.0 (01/12/2026): primo elenco, 9 controlli, autotest con 40 prove.
2. v1.2 (01/12/2026): controllo 10 TITOLO-REGISTRO (max 65 caratteri), ordine di Nicola.
3. v1.3 (01/12/2026): NOTA-INTERNA esclude l'etichetta «PER NICOLA n:» (ordine di Nicola).
