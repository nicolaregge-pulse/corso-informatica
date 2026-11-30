# Passi per togliere il verde dalle annualità precedenti (PFP 2 e PFP 3), a mano sui file della scuola

**Versione 1.1** — 30/11/2026 (v1.1: passo 0 controllo degli argomenti nel registro, passo 1 copia fresca «PRIMA» e confronto con il riferimento, passo «DOPO» con lo strumento `strumenti/confronto_allegato_a.py`, cronologia versioni, ripristino; conti corretti delle righe del PFP 3; ordine del docente 30/11/2026; prima v1.0 del 30/11/2026 14:55, ora del sistema) — Area Docente (nessun nome di allievo). R5.2: solo ricolorare, nessun testo toccato, nessuna voce aggiunta. **Niente caricato su Drive, nessuna mail inviata.**

## 01 Perché a mano e non con un Word nostro

1. Il Word della scuola cambia anche per mano degli altri docenti: il testo incollato dal docente il 18/11 alle 14:37 differisce dal Word del 02/11 almeno nella competenza 1 (Italiano) e nella competenza 7 (righe di un altro docente). Un Word nostro fatto sul 02/11 cancellerebbe quel lavoro.
2. Togliere il verde a mano cambia solo il colore, solo nelle righe nostre, e non dipende dall'ora dell'ultima modifica.
3. Le copie `20261130_Allegato-A-2INF-2026-27_Regge_DA-CONTROLLARE_v2.docx` e `…3INF…_v2.docx` restano come prova: testo identico al 02/11, verde 0 (letto il 30/11 con uno script che confronta paragrafo per paragrafo). Non vanno caricate.

## 02 Che cosa si fa (Account PIAMARTA, Drive della scuola, cartella PFP)

Procedura completa e regole: `programmi-ufficiali/2026-27/COME-SI-AGGIORNA-ALLEGATO-A.md` v1.6, capitolo 02. **Mai caricare un file intero sopra quello della scuola; si cambia solo il colore delle righe di Regge.** Per ciascuno dei due file («ALLEGATO A PFP 2°Operatore Informatico 2026-2027» e «ALLEGATO A PFP 3°Operatore Informatico 2026-2027»):

0. **Controllo degli argomenti nel registro (fatto da Claude prima, risultato nel capitolo 05) e decisione del docente.** Dove la tabella segnala buchi, il docente decide se ricolorare comunque o prima colmare il buco.
1. **Copia fresca.** Apri il file, annota l'ora dell'ultima modifica e chi l'ha fatta, scarica il file come Word e salvalo come «PRIMA» con data e ora nel nome. Claude lo confronta con il riferimento (`python3 strumenti/confronto_allegato_a.py --riferimento RIFERIMENTO.docx PRIMA.docx`). Se qualcuno ha modificato nel frattempo, non si tocca niente: si rilegge il blocco con le differenze e si rifanno i conti.
2. **Modifica.** Cerca le righe evidenziate di VERDE: sono 5 blocchi nel PFP 2 e 7 nel PFP 3, ognuno comincia con la riga «Regge». Per ogni blocco seleziona dalla riga «Regge» all'ultima riga verde, poi Evidenziazione, Nessun colore. Il testo non cambia. Alla fine cerca ancora il verde: non deve restarne.
3. **Copia «DOPO» e confronto.** Scarica di nuovo il file come «DOPO». Claude lancia `python3 strumenti/confronto_allegato_a.py PRIMA.docx DOPO.docx`. Esito giusto: «TESTO IDENTICO, cambiati solo i colori di 90 righe nostre» (PFP 2) e «… di 82 righe nostre» (PFP 3). Sono verde in nessun colore: i 4 e i 2 «giallo in nessun colore» delle copie `_v2` sono le righe svolte, NON fanno parte di questa operazione e restano gialle se non si decide altro.
4. **Cronologia versioni.** Nel Google Doc: File, Cronologia delle versioni, Visualizza cronologia delle versioni. Guarda chi ha modificato dopo l'ora annotata.
5. **Se un altro docente ha modificato nel frattempo:** non ripetere nulla, rileggi, rifai solo il pezzo mancante.
6. **Se si sbaglia:** ripristina la versione di prima dalla cronologia (ora annotata al passo 1), non riscrivere.
7. **Più docenti nello stesso file:** orario concordato e avviso prima di iniziare e alla fine.

## 03 I 12 blocchi (letti sul Word del 02/11, ore 15:55)

| File | Competenza | Annualità | Righe verdi | Prima riga | Ultima riga |
|---|---|---|---|---|---|
| PFP 2 (2INF) | 8 | I Anno | 15 | Regge | Rischi in rete |
| PFP 2 (2INF) | 13 | I Anno | 6 | Regge | Informazioni di base sulle reti |
| PFP 2 (2INF) | 14 | I Anno | 21 | Regge | rischio agricoltura |
| PFP 2 (2INF) | 15 | I Anno | 31 | Regge | impostazione pagina e tabella |
| PFP 2 (2INF) | 16 | I Anno | 17 | Regge | Reti MAC address |
| PFP 3 (3INF) | 8 | II Anno | 13 | Regge | Scheda di intervento e fatturazione |
| PFP 3 (3INF) | 12 | I Anno | 21 | Regge | Progetto RAE |
| PFP 3 (3INF) | 12 | II Anno | 10 | Regge | Cartografia e Grafica Rappresentazione della terra… |
| PFP 3 (3INF) | 13 | II Anno | 8 | Regge | Lazarus vs Delphi |
| PFP 3 (3INF) | 14 | II Anno | 22 | Regge | rischio agricoltura |
| PFP 3 (3INF) | 15 | II Anno | 5 | Regge | Prove di alcuni Software disponibili in rete |
| PFP 3 (3INF) | 16 | II Anno | 3 | Regge | Assemblare e riparare un PC |

Totali: PFP 2 = 90 righe (85 voci e 5 etichette «Regge»); PFP 3 = 82 righe (75 voci e 7 etichette; la v1.0 diceva «80 voci e 2 etichette»: era un conto sbagliato, i blocchi sono 7). Non provato: che nel file della scuola di oggi i blocchi siano ancora questi (letto solo il Word del 02/11).

## 04 Non si toccano

1. Il giallo vecchio delle competenze 4 e 5 della 3INF (II Anno: 8 e 10 righe): non è nostro (matematica e scienze; regola 14/10: il giallo degli altri docenti non si tocca).
2. Le competenze 1INF e 4TI: nessun verde.

## 05 Controllo degli argomenti nel registro (passo 0, numeri, 30/11/2026)

1. Fonti: `ARGOMENTI-SVOLTI-2026-27.md` fino al 30/11, registro complessivo DIDAweb v1.7, titoli del registro letti il 19/11 e il 30/11, e per le annualità passate il registro 2025-26 del repository (2INF annualità I, 3INF annualità II). Per la 3INF annualità I (2024-25) non c'è registro: non provato.
2. Metodo: confronto per parole tra la voce dell'Allegato A e i titoli del registro; «trovata» da 60% di parole in comune; «parziale» dal 40% al 59%; «non trovata» sotto il 40%. Non trovata vuol dire che nessun titolo del registro la ricalca, non che non sia stata svolta.
3. **Esito: 0 blocchi su 12 con tutte le voci nel registro; 12 blocchi su 12 con buchi.** Voci verdi 160: trovate 46, parziali 33, non trovate 81.
4. Per blocco (voci / trovate / parziali / non trovate):

| Blocco | Voci | Trovate | Parziali | Non trovate |
|---|---|---|---|---|
| 2INF comp. 8, I Anno | 14 | 2 | 4 | 8 |
| 2INF comp. 13, I Anno | 5 | 1 | 0 | 4 |
| 2INF comp. 14, I Anno | 20 | 7 | 3 | 10 |
| 2INF comp. 15, I Anno | 30 | 9 | 6 | 15 |
| 2INF comp. 16, I Anno | 16 | 8 | 5 | 3 |
| 3INF comp. 8, II Anno | 12 | 2 | 4 | 6 |
| 3INF comp. 12, I Anno | 20 | 1 | 4 | 15 |
| 3INF comp. 12, II Anno | 9 | 3 | 1 | 5 |
| 3INF comp. 13, II Anno | 7 | 3 | 0 | 4 |
| 3INF comp. 14, II Anno | 21 | 7 | 5 | 9 |
| 3INF comp. 15, II Anno | 4 | 2 | 0 | 2 |
| 3INF comp. 16, II Anno | 2 | 1 | 1 | 0 |

5. La tabella con i titoli, le date, i file e le righe è nel riservato (`report/2026-11-30/ALLEGATI-A-CONTROLLO-ARGOMENTI-NEL-REGISTRO-v1.0.md`). Finché il docente non decide, il verde non si toglie.
6. Le 4 righe candidate al bianco della 2INF e le 2 della 3INF hanno tutte l'ora nel registro; per «4ª ora: organi di vigilanza» il titolo della direzione sul registro è diverso: decide il docente.

## 06 Registro delle versioni

1. v1.0 (30/11/2026): prima versione.
2. v1.1 (30/11/2026): passi 0 e 1 (registro e copia fresca), PRIMA/DOPO con lo strumento di confronto, cronologia versioni, ripristino, orari; capitolo 05 con i numeri del controllo; conto dei blocchi del PFP 3 corretto. La v1.0 resta com'è.
