# Togliere l'evidenziazione dalle voci svolte di Regge nel 2026-27: checklist per file

**Versione 1.0** — 30/11/2026, 17:30 (ora del sistema) — Area Docente (nessun nome di allievo). Decisione del docente, 30/11/2026 ore 17:17: si cambiano SOLO le voci di Regge dell'anno in corso (2026-27) che sono FATTE e SEGNATE SUL REGISTRO; il verde degli anni scorsi (2INF e 3INF) resta com'è e la risposta al coordinatore su quel punto è sospesa. **Niente caricato su Drive, nessuna mail inviata.** Elenco di input dello strumento: `programmi-ufficiali/2026-27/consegna/20261130_ATTESE-<CLASSE>_v1.0.json`. Tabella completa con le fonti nel riservato: `report/2026-11-30/ALLEGATI-A-VOCI-SVOLTE-DA-TOGLIERE-v1.0.md`.

## 01 Che cosa si decide e che cosa no

1. **Ambito:** le righe di Regge dell'annualità 2026-27 (1INF «I Anno», 2INF «II Anno», 3INF «III Anno», 4TI «IV Anno») che hanno un'evidenziazione.
2. **I colori non contano:** giallo, verde o altro sono equivalenti (decisione del docente, 30/11/2026, 17:12). Conta solo se la riga è evidenziata o no.
3. **Classi delle righe:**
   1. **A** = svolta e segnata sul registro, con la corrispondenza sicura (letti titolo del registro e contenuto, non solo le parole): si toglie l'evidenziazione.
   2. **B** = dubbia, la decide il docente (il motivo è scritto riga per riga): per ora resta evidenziata.
   3. **C** = nessun titolo del registro la ricalca: resta evidenziata.
4. **Mai toccati:** le righe degli altri docenti (qualunque colore abbia ognuna), il verde delle annualità vecchie, le etichette «Regge», il testo di qualunque riga. Un modulo (riga intestazione) perde l'evidenziazione solo quando tutte le sue sotto-voci sono svolte.
5. **Fonti lette (originali):** le 4 copie scaricate dal docente dal Drive il 30/11/2026 sera, ~17:50 (`programmi-ufficiali/2026-27/nuovi-20261130-sera/`, file di lavoro: annualità 2026-27 verificata con `annualita_pfp.py`; il Word del 02/11/2026 è solo riferimento: le righe di Regge sono identiche, cambia solo la 4TI con «Etica professionale» spostata nella competenza 15), `REGISTRO-COMPLESSIVO-DIDAWEB-2026-27-v1.7.xlsx` (intestazioni di data, ora e titolo di ogni lezione, foglio per foglio, compreso «Ore 20-11 e 30-11»), `ARGOMENTI-SVOLTI-2026-27.md` v1.24, `FIRME-REGISTRO-2026-27.md` v3.18. «Firmata» = FIRMA ✓ o data e ora di firma in `FIRME-REGISTRO-2026-27.md`; per le lezioni dal 15/09 al 27/10 non c'è nessuna prova di firma (audit del 30/11): la riga porta «firma non provata» ma il titolo è sul registro.
6. **Le righe senza etichetta che NON sono di Regge** (secondo `registro-allegati.json`) non sono contate né toccate: 1INF competenza 8, 15 righe («Esposizione delle regole aula informatica…», «Google Drive…», «Canva…» e simili); 3INF competenza 8, 12 righe («Esposizione regole di laboratorio…», «Creazione aggiornamento CV…» e simili).

## 02 Conti finali

| File della scuola | Classe | Righe evidenziate di Regge nel 2026-27 (voci e moduli) | A: da togliere | B: da decidere | C: restano | Etichette «Regge» (restano) |
|---|---|---|---|---|---|---|
| ALLEGATO A PFP 1°Operatore Informatico 2026-2027 | 1INF | 62 | **19** | 13 | 30 | 7 |
| ALLEGATO A PFP 2°Operatore Informatico 2026-2027 | 2INF | 80 | **14** | 10 | 56 | 7 |
| ALLEGATO A PFP 3°Operatore Informatico 2026-2027 | 3INF | 41 | **2** | 8 | 31 | 7 |
| ALLEGATO A PFP 4°Tecnico Informatico 2026-2027 (Google Doc corso 63474) | 4TI | 51 | **6** | 7 | 38 | 2 |
| **Totale** | | 234 | **41** | 38 | 155 | 23 |

Riga per riga: **A = 41, B = 38, C = 155** (totale 234 righe evidenziate di Regge nel 2026-27, etichette «Regge» escluse). Le B, se il docente le conferma, si aggiungono all'elenco di input e passano ad A.

Conto finale per file (quello che deve risultare dopo il lavoro):

1. PFP 1 (1INF): tolte 19, restano evidenziate 43 (di cui 13 da decidere e 30 non nel registro) più 7 etichette «Regge».
1. PFP 2 (2INF): tolte 14, restano evidenziate 66 (di cui 10 da decidere e 56 non nel registro) più 7 etichette «Regge».
1. PFP 3 (3INF): tolte 2, restano evidenziate 39 (di cui 8 da decidere e 31 non nel registro) più 7 etichette «Regge».
1. PFP 4 (4TI): tolte 6, restano evidenziate 45 (di cui 7 da decidere e 38 non nel registro) più 2 etichette «Regge».

## 03 Checklist per file e per blocco

> **Nota:** con la procedura v1.7 (`COME-SI-AGGIORNA-ALLEGATO-A.md`) le righe A le toglie lo strumento sulla copia scaricata, non il docente a mano. I «gruppi» qui sotto sono comunque l'elenco da controllare e, se serve, il modo di farlo a mano con meno clic: dentro un gruppo ci sono solo righe A o righe già senza evidenziazione, mai una riga B o C o di un altro docente. Prima e ultima riga sono scritte con il testo delle copie del 30/11 sera; l'inizio di ogni riga basta per ritrovarla.

> **Da chiedere:** i link ai 4 file della scuola (account PIAMARTA, cartella PFP) non sono in `LINK-UTILI.md`: servono una volta sola, poi si salvano lì (R4 3quater, R7.6).

### 03.1 1INF — ALLEGATO A PFP 1°Operatore Informatico 2026-2027 (annualità I)

Account PIAMARTA, Drive della scuola, cartella PFP, file «ALLEGATO A PFP 1°Operatore Informatico 2026-2027». Conto: **tolte 19, restano evidenziate 43 (di cui 13 da decidere e 30 non nel registro) più 7 etichette «Regge».**


**Competenza 8** (6 righe evidenziate: A 1, B 2, C 3)

- **Togli, gruppo 1** (1 riga A): da `– Codifica dei caratteri: ASCII e Unicode` a `– Codifica dei caratteri: ASCII e Unicode` (una sola riga).
  - `– Codifica dei caratteri: ASCII e Unicode` — 30/10/2026 h1 «Unicode, codice ASCII, interi e stringhe» (registro v1.7, foglio «1INF Tecnologia professionale», col. P; FIRMATA il 30/10 alle 08:42, FIRME-REGISTRO §03)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Deepfake di voce e volto: riconoscimento e prevenzione` — 03/11/2026 h6 «Privacy e deepfake con l'intelligenza artificiale» (registro v1.7, foglio «1INF Tecnologia professionale», col. Q; ora 13-14 FIRMATA il 03/11). Motivo: ARGOMENTI-SVOLTI-2026-27.md riga 78 dice «previsto, da aggiornare a fine giornata» e non è mai stato aggiornato: il docente conferma che l'ora si è svolta.
  - `– Trattamento delle immagini e privacy` — 03/11/2026 h6 «Privacy e deepfake con l'intelligenza artificiale» (col. Q). Motivo: il titolo dice privacy, ma il «trattamento delle immagini» non è nominato.
- **Restano evidenziate (C, non nel registro):** 3 righe; elenco nel riservato.

**Competenza 12** (10 righe evidenziate: A 0, B 0, C 10)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Restano evidenziate (C, non nel registro):** 10 righe; elenco nel riservato.

**Competenza 13** (8 righe evidenziate: A 6, B 2, C 0)

- **Togli, gruppo 2** (2 righe A): da `– Modello di Von Neumann: CPU, RAM, memorie di massa, scheda madre` a `– Configurazione di un PC a budget e documentazione tecnica`.
  - `– Modello di Von Neumann: CPU, RAM, memorie di massa, scheda madre` — 12/11/2026 h6 «Von Neumann: CPU, RAM, memorie di massa» (registro v1.7, foglio «1INF Tecnologia professionale», col. S; FIRMATA il 12/11 alle 13:49; ARGOMENTI riga 100)
  - `– Configurazione di un PC a budget e documentazione tecnica` — 18/11/2026 h1 «Configurazione di un PC a budget» e h2 «PC a budget: prove e documentazione» (registro v1.7, foglio «1INF Impresa simulata (LAB)», col. B e C; FIRMATE il 18/11 alle 08:28)
- **Togli, gruppo 3** (4 righe A): da `Reti locali domestiche e manutenzione ordinaria del PC` a `– Diagnosi dei guasti: metodo e fasi`.
  - `Reti locali domestiche e manutenzione ordinaria del PC` — intestazione del modulo: le sue tre sotto-voci sono tutte A
  - `– Dispositivi di rete: modem, router, access point Wi-Fi` — 13/11/2026 h5 «Reti locali domestiche: modem e router» (registro v1.7, foglio «1INF Laboratorio professionale», col. AW; FIRMATA il 13/11 alle 12:19; ARGOMENTI riga 103)
  - `– Manutenzione ordinaria e preventiva` — 18/11/2026 h3 «Manutenzione ordinaria e preventiva» (registro v1.7, foglio «1INF Laboratorio professionale», col. AY; FIRMATA il 18/11 alle 08:29)
  - `– Diagnosi dei guasti: metodo e fasi` — 20/11/2026 h4 «Diagnosi dei guasti: metodo e fasi» (foglio «Ore 20-11 e 30-11», riga 5; FIRMA ✓ letta alle 10:45; ARGOMENTI riga 124)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `Architettura del PC: componenti, configurazione a budget, assemblaggi…` — intestazione del modulo. Motivo: dipende da «Assemblaggio e disassemblaggio di un PC» (B).
  - `– Assemblaggio e disassemblaggio di un PC` — 16/10/2026 h4, h5, h6 «Assemblaggio PC» (registro v1.7, foglio «1INF Laboratorio professionale», col. X, Y, Z). Motivo: il disassemblaggio non è nominato; ora prima del 28/10: firma non provata (FIRME-REGISTRO, audit); la lezione non ha riga in ARGOMENTI-SVOLTI.

**Competenza 14** (18 righe evidenziate: A 3, B 4, C 11)

- **Togli, gruppo 4** (3 righe A): da `– 1ª ora: concetti di rischio e danno` a `– 3ª ora: organizzazione della prevenzione aziendale`.
  - `– 1ª ora: concetti di rischio e danno` — 22/10/2026 h6 «Sicurezza: pericolo, danno e rischio» (registro v1.7, foglio «1INF Sicurezza professionale», col. G; titolo della direzione; firma non provata, prima del 28/10)
  - `– 2ª ora: prevenzione e protezione` — 29/10/2026 h6 «Sicurezza ora 2 e 3 : prevenzione e protezione e ORG» (registro v1.7, foglio «1INF Sicurezza professionale», col. H; FIRMATA il 29/10 alle 10:33)
  - `– 3ª ora: organizzazione della prevenzione aziendale` — 29/10/2026 h6 «Sicurezza ora 2 e 3 : prevenzione e protezione e ORG» (col. H; ARGOMENTI riga 70: fatte la 2ª e la 3ª ora)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– 4ª ora: organi di vigilanza, controllo e assistenza` — 04/11/2026 h6 «Rischi infortuni, incidenti e infortuni mancati» (registro v1.7, foglio «1INF Sicurezza professionale», col. I; FIRMATA il 04/11 alle 09:24; titolo della direzione). Motivo: il titolo della direzione non coincide con la voce: ARGOMENTI-SVOLTI cap. 4b dice che la lezione era la 4ª ora (organi di vigilanza); fa fede il registro (R5.2bis): decide il docente.
  - `– 5ª ora: rischio infortuni` — 04/11/2026 h6 «Rischi infortuni, incidenti e infortuni mancati» (col. I). Motivo: il titolo parla di rischio infortuni, ma ARGOMENTI-SVOLTI cap. 4b dice che quella lezione era la 4ª ora e che la 5ª «non risulta svolta in nessun documento».
  - `– 6ª ora: rischi meccanici ed elettrici generali` — 11/11/2026 h6 «11 11 Ora 6: Rischi meccanici ed elettrici generali» (registro v1.7, foglio «1INF Sicurezza professionale», col. J; FIRMATA l'11/11 alle 12:46; scritto dal docente). Motivo: il titolo coincide, ma il 18/11 il docente aveva lasciato questa voce «da decidere» (fonti discordanti) e ARGOMENTI cap. 4b dice «da confermare».
  - `– Sicurezza dei dati: password, account, lavoro salvato in modo sicuro` — 16/09/2026 h5 «User e password» (registro v1.7, foglio «1INF Laboratorio professionale», col. C). Motivo: la password sì; account e lavoro salvato in modo sicuro non sono nominati.
- **Restano evidenziate (C, non nel registro):** 11 righe; elenco nel riservato.

**Competenza 15** (12 righe evidenziate: A 4, B 4, C 4)

- **Togli, gruppo 5** (2 righe A): da `– Modello di Von Neumann: CPU, RAM, memorie di massa, scheda madre` a `– Configurazione di un PC a budget e documentazione tecnica`.
  - `– Modello di Von Neumann: CPU, RAM, memorie di massa, scheda madre` — 12/11/2026 h6 «Von Neumann: CPU, RAM, memorie di massa» (col. S della Tecnologia; FIRMATA il 12/11 alle 13:49)
  - `– Configurazione di un PC a budget e documentazione tecnica` — 18/11/2026 h1 e h2 «Configurazione di un PC a budget», «PC a budget: prove e documentazione» (Impresa simulata B e C; FIRMATE il 18/11)
- **Togli, gruppo 6** (1 riga A): da `– IDE Lazarus: form e componenti` a `– IDE Lazarus: form e componenti` (una sola riga).
  - `– IDE Lazarus: form e componenti` — 28/10/2026 h1 «IDE Lazarus: form e componenti» (registro v1.7, foglio «1INF Laboratorio professionale», col. AG; FIRMATA il 28/10, FIRME-REGISTRO §01; ARGOMENTI riga 78)
- **Togli, gruppo 7** (1 riga A): da `– Copia, spostamento, ridenominazione ed eliminazione dei file` a `– Copia, spostamento, ridenominazione ed eliminazione dei file` (una sola riga).
  - `– Copia, spostamento, ridenominazione ed eliminazione dei file` — 13/11/2026 h4 «File e cartelle: copia, sposta, elimina» (registro v1.7, foglio «1INF Laboratorio professionale», col. AV; FIRMATA il 13/11 alle 12:19; ARGOMENTI riga 102)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Assemblaggio e disassemblaggio di un PC` — 16/10/2026 h4-h6 «Assemblaggio PC» (Laboratorio X, Y, Z). Motivo: come la voce della competenza 13: il disassemblaggio non è nominato e la firma non è provata.
  - `– TButton, TEdit, TLabel e proprietà Caption` — 28/10/2026 h2 «Lazarus: TEdit, TButton e OnClick» (col. AH) e 04/11/2026 h2 «Lazarus: Caption e OnClick, calcolatrice» (col. AN; FIRMATA il 04/11). Motivo: TLabel non nominato; ARGOMENTI riga 79 (04/11): «da confermare quanto svolto oltre al far girare l'exe».
  - `– Gestore dell'evento OnClick` — 28/10/2026 h2 «Lazarus: TEdit, TButton e OnClick» (col. AH), 04/11/2026 h2 e h3 «Lazarus: Caption e OnClick, calcolatrice», «Lazarus: OnClick, il cassiere» (col. AN, AO). Motivo: i titoli nominano OnClick, ma la voce era stata lasciata «da chiedere al docente» nella traccia del 23/11.
  - `– Estensioni e tipi di file` — 28/10/2026 h3 «Lazarus: file del progetto, consegna» (col. AI). Motivo: i file del progetto per estensione sì (ARGOMENTI riga 78); «estensioni e tipi di file» in generale non è nominato.
- **Restano evidenziate (C, non nel registro):** 4 righe; elenco nel riservato.

**Competenza 16** (4 righe evidenziate: A 4, B 0, C 0)

- **Togli, gruppo 8** (4 righe A): da `Reti locali domestiche e manutenzione ordinaria del PC` a `– Diagnosi dei guasti: metodo e fasi`.
  - `Reti locali domestiche e manutenzione ordinaria del PC` — intestazione del modulo: le sue tre sotto-voci sono tutte A
  - `– Dispositivi di rete: modem, router, access point Wi-Fi` — 13/11/2026 h5 «Reti locali domestiche: modem e router» (col. AW; FIRMATA il 13/11 alle 12:19)
  - `– Manutenzione ordinaria e preventiva` — 18/11/2026 h3 «Manutenzione ordinaria e preventiva» (col. AY; FIRMATA il 18/11 alle 08:29)
  - `– Diagnosi dei guasti: metodo e fasi` — 20/11/2026 h4 «Diagnosi dei guasti: metodo e fasi» (foglio «Ore 20-11 e 30-11», riga 5; FIRMA ✓)

**Competenza 17** (4 righe evidenziate: A 1, B 1, C 2)

- **Togli, gruppo 9** (1 riga A): da `– Copia, spostamento, ridenominazione ed eliminazione dei file` a `– Copia, spostamento, ridenominazione ed eliminazione dei file` (una sola riga).
  - `– Copia, spostamento, ridenominazione ed eliminazione dei file` — 13/11/2026 h4 «File e cartelle: copia, sposta, elimina» (col. AV; FIRMATA il 13/11 alle 12:19)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Estensioni e tipi di file` — 28/10/2026 h3 «Lazarus: file del progetto, consegna» (col. AI). Motivo: come la voce «Estensioni e tipi di file» della competenza 15.
- **Restano evidenziate (C, non nel registro):** 2 righe; elenco nel riservato.

### 03.2 2INF — ALLEGATO A PFP 2°Operatore Informatico 2026-2027 (annualità II)

Account PIAMARTA, Drive della scuola, cartella PFP, file «ALLEGATO A PFP 2°Operatore Informatico 2026-2027». Conto: **tolte 14, restano evidenziate 66 (di cui 10 da decidere e 56 non nel registro) più 7 etichette «Regge».**


**Competenza 8** (12 righe evidenziate: A 0, B 0, C 12)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Restano evidenziate (C, non nel registro):** 12 righe; elenco nel riservato.

**Competenza 12** (3 righe evidenziate: A 0, B 0, C 3)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Restano evidenziate (C, non nel registro):** 3 righe; elenco nel riservato.

**Competenza 13** (6 righe evidenziate: A 1, B 1, C 4)

- **Togli, gruppo 1** (1 riga A): da `– Assemblaggio e smontaggio di un PC` a `– Assemblaggio e smontaggio di un PC` (una sola riga).
  - `– Assemblaggio e smontaggio di un PC` — 05/11/2026 h1 «Smontaggio PC: sicurezza e componenti» e h2 «Assemblaggio PC, BIOS e avvio da USB» (registro v1.7, foglio «2INF Laboratorio professionale», col. AL e AM; FIRMATE il 05/11, ore 08:21 e 10:47)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Scheda di intervento e preventivo per il cliente` — 10/11/2026 h2 «Preventivo PC» (registro v1.7, foglio «2INF Informatica», col. R; FIRMATA il 10/11 alle 09:03). Motivo: il preventivo c'è, ma la «scheda di intervento» non è nominata; ARGOMENTI riga 91: voce da confermare.
- **Restano evidenziate (C, non nel registro):** 4 righe; elenco nel riservato.

**Competenza 14** (15 righe evidenziate: A 3, B 1, C 11)

- **Togli, gruppo 2** (1 riga A): da `– 3ª ora: organizzazione della prevenzione aziendale` a `– 3ª ora: organizzazione della prevenzione aziendale` (una sola riga).
  - `– 3ª ora: organizzazione della prevenzione aziendale` — 16/10/2026 h1 «organizzazione della prevenzione aziendale» (registro v1.7, foglio «2INF Sicurezza professionale», col. E; ARGOMENTI riga 50; firma non provata, prima del 28/10) Sul registro il titolo del 09/10 è lo stesso («Organizzazione della prevenzione aziendale…», contenuto 2ª ora): vale il titolo del 16/10, che è la 3ª ora.
- **Togli, gruppo 3** (2 righe A): da `– 5ª ora: rischio infortuni` a `– 6ª ora: rischi meccanici ed elettrici generali`.
  - `– 5ª ora: rischio infortuni` — 30/10/2026 h2 «Sicurezza 5: quinta ora e quiz» (registro v1.7, foglio «2INF Sicurezza professionale», col. H; FIRMATA il 30/10 alle 08:44) Il 18/11 questa voce era stata lasciata «da decidere» (fonti discordanti, R7.6); ora il titolo del registro del 30/10 nomina esplicitamente la quinta ora.
  - `– 6ª ora: rischi meccanici ed elettrici generali` — 13/11/2026 h1 «Sicurezza rischi elettrici e meccanici» (registro v1.7, foglio «2INF Sicurezza professionale», col. J; FIRMATA il 13/11 alle 08:12; titolo della direzione; ARGOMENTI riga 101) Il 18/11 questa voce era stata lasciata «da decidere»; ora il titolo del registro del 13/11 nomina i rischi elettrici e meccanici (6ª ora).
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– 4ª ora: organi di vigilanza, controllo e assistenza` — 21/10/2026 h4 «Sicurezza: organizzazione prevenzione» (registro v1.7, foglio «2INF Sicurezza professionale», col. F). Motivo: il titolo della direzione non nomina gli organi di vigilanza; ARGOMENTI riga 51 dice che la lezione era la 4ª ora (fa fede il registro, R5.2bis): decide il docente.
- **Restano evidenziate (C, non nel registro):** 11 righe; elenco nel riservato.

**Competenza 15** (21 righe evidenziate: A 4, B 6, C 11)

- **Togli, gruppo 4** (1 riga A): da `– Cicli for e while` a `– Cicli for e while` (una sola riga).
  - `– Cicli for e while` — 15/10/2026 h2 e h3 «Cicli for e while» (registro v1.7, foglio «2INF Laboratorio professionale», col. U, V), 19/10 h4-h6 (col. W, X, Y), 22/10 h1-h3 (col. Z, AA, AB); firma non provata (prima del 28/10)
- **Togli, gruppo 5** (1 riga A): da `– Installazione del sistema operativo` a `– Installazione del sistema operativo` (una sola riga).
  - `– Installazione del sistema operativo` — 05/11/2026 h3 «Installazione Windows 10, utenti e IP» (registro v1.7, foglio «2INF Laboratorio professionale», col. AN; FIRMATA il 05/11)
- **Togli, gruppo 6** (1 riga A): da `– Pagine web del negozio` a `– Pagine web del negozio` (una sola riga).
  - `– Pagine web del negozio` — 17/11/2026 h1 «Pagine web: browser, server e HTML» e h2 «Pagine web: lo stile con il CSS» (registro v1.7, foglio «2INF Informatica», col. S e T; FIRMATE il 17/11, 08:15 e 09:18) e 20/11/2026 h1 «Pagine web del negozio: il carrello» (foglio «Ore 20-11 e 30-11», riga 8; FIRMA ✓ alle 08:27)
- **Togli, gruppo 7** (1 riga A): da `– Gestione degli ordini via e-mail` a `– Gestione degli ordini via e-mail` (una sola riga).
  - `– Gestione degli ordini via e-mail` — 20/11/2026 h2 «Ordini via e-mail: conferma simulata» (foglio «Ore 20-11 e 30-11», riga 9; FIRMA ✓ alle 08:27)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Scene, nodi e segnali` — 08/10/2026 h1 «Progettiamo un video gioco», h2 e h3 «Il Treno Blindato» (registro v1.7, foglio «2INF Laboratorio professionale», col. N, O, P). Motivo: il gioco è fatto con Godot (cartella treno-blindato-godot), ma i titoli non nominano scene, nodi e segnali; firma non provata (prima del 28/10).
  - `– GDScript: variabili e funzioni` — 08/10/2026 h1-h3 «Progettiamo un video gioco», «Il Treno Blindato» (col. N, O, P). Motivo: come sopra: GDScript non nominato.
  - `– Game loop: _process(delta)` — 08/10/2026 h1-h3 «Progettiamo un video gioco», «Il Treno Blindato» (col. N, O, P). Motivo: come sopra: game loop non nominato.
  - `– Ramo di sviluppo della classe e rilascio delle versioni` — 12/10/2026 h4-h6 «Versioning e teoria Agile», «Pull Request sul gioco della classe», «Backlog, versioni e changelog» (registro v1.7, foglio «2INF Laboratorio professionale», col. Q, R, S) e 29/10/2026 h1-h3 «GitHub e versioning con LAzarus» (col. AF, AG, AH; FIRMATE il 29/10). Motivo: versioni e rilascio del gioco di classe sì, ma «ramo di sviluppo della classe» non è nominato.
  - `– Configurazione di utenti, servizi e risorse condivise` — 05/11/2026 h3 «Installazione Windows 10, utenti e IP» (col. AN), 09/11 h4-h6 «Win10 Admin» (col. AO, AP, AQ), 12/11 h1 «Win10: utenti, gruppi e recupero» (col. AR); tutte FIRMATE. Motivo: gli utenti sì (ARGOMENTI riga 97 collega il 12/11 h1 a questa voce); servizi e risorse condivise non sono nominati.
  - `– Preventivo` — 10/11/2026 h2 «Preventivo PC» (col. R della Informatica; FIRMATA il 10/11 alle 09:03). Motivo: non è provato che il preventivo del PC sia quello «del foglio di calcolo»: ARGOMENTI riga 91, voce da confermare; la traccia l'aveva lasciata «da chiedere».
- **Restano evidenziate (C, non nel registro):** 11 righe; elenco nel riservato.

**Competenza 16** (10 righe evidenziate: A 3, B 1, C 6)

- **Togli, gruppo 8** (2 righe A): da `– Indirizzo IP, indirizzo MAC, gateway` a `– Servizi DHCP e DNS`.
  - `– Indirizzo IP, indirizzo MAC, gateway` — 02/11/2026 h4 «Reti di calcolatori: IP, MAC e gateway» (registro v1.7, foglio «2INF Laboratorio professionale», col. AI; la firma del 02/11 non è provata: FIRME-REGISTRO, audit; ARGOMENTI riga 72)
  - `– Servizi DHCP e DNS` — 02/11/2026 h5 «Reti di calcolatori: servizi DHCP e DNS» (col. AJ; ARGOMENTI riga 73) e 03/11/2026 h1 «Servizi DHCP e DNS: verifica in 2 passaggi» (registro v1.7, foglio «2INF Informatica», col. O; FIRMATE il 03/11)
- **Togli, gruppo 9** (1 riga A): da `– Assemblaggio e smontaggio di un PC` a `– Assemblaggio e smontaggio di un PC` (una sola riga).
  - `– Assemblaggio e smontaggio di un PC` — 05/11/2026 h1 e h2 «Smontaggio PC: sicurezza e componenti», «Assemblaggio PC, BIOS e avvio da USB» (col. AL, AM; FIRMATE il 05/11)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Scheda di intervento e preventivo per il cliente` — 10/11/2026 h2 «Preventivo PC» (col. R della Informatica). Motivo: come la voce della competenza 13: la «scheda di intervento» non è nominata.
- **Restano evidenziate (C, non nel registro):** 6 righe; elenco nel riservato.

**Competenza 17** (13 righe evidenziate: A 3, B 1, C 9)

- **Togli, gruppo 10** (1 riga A): da `– Cicli for e while` a `– Cicli for e while` (una sola riga).
  - `– Cicli for e while` — 15/10/2026 h2 e h3 «Cicli for e while» (col. U, V), 19/10 h4-h6 e 22/10 h1-h3 (col. W-AB); firma non provata (prima del 28/10)
- **Togli, gruppo 11** (1 riga A): da `– Pagine web del negozio` a `– Pagine web del negozio` (una sola riga).
  - `– Pagine web del negozio` — 17/11/2026 h1 e h2 «Pagine web: …» (col. S, T della Informatica; FIRMATE) e 20/11/2026 h1 «Pagine web del negozio: il carrello» (riga 8; FIRMA ✓)
- **Togli, gruppo 12** (1 riga A): da `– Gestione degli ordini via e-mail` a `– Gestione degli ordini via e-mail` (una sola riga).
  - `– Gestione degli ordini via e-mail` — 20/11/2026 h2 «Ordini via e-mail: conferma simulata» (riga 9; FIRMA ✓ alle 08:27)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Preventivo` — 10/11/2026 h2 «Preventivo PC» (col. R della Informatica). Motivo: come la voce della competenza 15.
- **Restano evidenziate (C, non nel registro):** 9 righe; elenco nel riservato.

### 03.3 3INF — ALLEGATO A PFP 3°Operatore Informatico 2026-2027 (annualità III)

Account PIAMARTA, Drive della scuola, cartella PFP, file «ALLEGATO A PFP 3°Operatore Informatico 2026-2027». Conto: **tolte 2, restano evidenziate 39 (di cui 8 da decidere e 31 non nel registro) più 7 etichette «Regge».**


**Competenza 8** (4 righe evidenziate: A 0, B 0, C 4)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Restano evidenziate (C, non nel registro):** 4 righe; elenco nel riservato.

**Competenza 12** (9 righe evidenziate: A 0, B 0, C 9)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Restano evidenziate (C, non nel registro):** 9 righe; elenco nel riservato.

**Competenza 13** (5 righe evidenziate: A 0, B 3, C 2)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Migrazione del progetto da HTML a Godot` — 08/10/2026 h4 e h5 «Il Treno Blindato» (registro v1.7, foglio «3INF Laboratorio professionale», col. Q e R). Motivo: il gioco è fatto con Godot, ma il titolo non nomina la migrazione da HTML a Godot; firma non provata (prima del 28/10).
  - `– GDScript e game loop` — 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R). Motivo: GDScript e game loop non sono nominati.
  - `– Collisioni, aree e punteggio` — 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R). Motivo: collisioni, aree e punteggio non sono nominati.
- **Restano evidenziate (C, non nel registro):** 2 righe; elenco nel riservato.

**Competenza 14** (3 righe evidenziate: A 0, B 0, C 3)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Restano evidenziate (C, non nel registro):** 3 righe; elenco nel riservato.

**Competenza 15** (10 righe evidenziate: A 2, B 4, C 4)

- **Togli, gruppo 1** (2 righe A): da `Sviluppo web: HTML5, CSS3, pubblicazione su GitHub Pages, portfolio delle competenze` a `– Portfolio delle competenze`.
  - `Sviluppo web: HTML5, CSS3, pubblicazione su GitHub Pages, portfolio d…` — intestazione del modulo: le sue sotto-voci sono tutte già senza evidenziazione o A
  - `– Portfolio delle competenze` — 19/10/2026 h2 «Sviluppo web: portfolio delle competenze» (registro v1.7, foglio «3INF Laboratorio professionale», col. AA) e 16/11/2026 h3 «Sviluppo web: portfolio delle competenze» (col. BC; FIRMATA il 16/11 alle 09:41; ARGOMENTI riga 110)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Migrazione del progetto da HTML a Godot` — 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R). Motivo: come la voce della competenza 13.
  - `– GDScript e game loop` — 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R). Motivo: come la voce della competenza 13.
  - `– Collisioni, aree e punteggio` — 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R). Motivo: come la voce della competenza 13.
  - `– Sito per un cliente su GitHub Pages` — 19/10/2026 h3 «Pubblicazione su GitHub Pages e verifica» (col. AB) e 16/11/2026 h1 «Sviluppo web: HTML5 e GitHub Pages» (col. BA; FIRMATA il 16/11 alle 09:16). Motivo: GitHub Pages sì; il sito «per un cliente» non è nominato.
- **Restano evidenziate (C, non nel registro):** 4 righe; elenco nel riservato.

**Competenza 16** (5 righe evidenziate: A 0, B 1, C 4)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Indirizzamento IP` — 02/11/2026 h3 «Mastermind in rete: client e server», 04/11 h4-h5, 11/11 h4 «Comunicazione client server» (col. AP, AQ, AR, AY). Motivo: ARGOMENTI riga 80 collega il Mastermind in rete a questa competenza, ma i titoli non nominano l'indirizzamento IP.
- **Restano evidenziate (C, non nel registro):** 4 righe; elenco nel riservato.

**Competenza 17** (5 righe evidenziate: A 0, B 0, C 5)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Restano evidenziate (C, non nel registro):** 5 righe; elenco nel riservato.

### 03.4 4TI — ALLEGATO A PFP 4°Tecnico Informatico 2026-2027 (Google Doc corso 63474) (annualità IV)

Account PIAMARTA, Drive della scuola, cartella PFP, file «ALLEGATO A PFP 4°Tecnico Informatico 2026-2027 (Google Doc corso 63474)». Conto: **tolte 6, restano evidenziate 45 (di cui 7 da decidere e 38 non nel registro) più 2 etichette «Regge».**


**Competenza 13** (8 righe evidenziate: A 1, B 2, C 5)

- **Togli, gruppo 1** (1 riga A): da `– Presentazione del progetto` a `– Presentazione del progetto` (una sola riga).
  - `– Presentazione del progetto` — 17/11/2026 h5 «Presentazione del progetto individuale» (registro v1.7, foglio «4TI Laboratorio professionale», col. AA; FIRMATA il 17/11 alle 11:19; ARGOMENTI riga 115)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Controllo di versione con Git` — 03/11/2026 h5 «Sviluppo collaborativo con GitHub» (registro v1.7, foglio «4TI Laboratorio professionale», col. V; FIRMATA il 03/11). Motivo: Git sì (29/09 «Git e AI»), ma «controllo di versione con Git» come voce del progetto individuale non è nominata.
  - `– Relazione tecnica` — 17/11/2026 h4 «Documentazione tecnica del progetto» (registro v1.7, foglio «4TI Laboratorio professionale», col. Z; FIRMATA il 17/11 alle 11:18). Motivo: il titolo nomina la documentazione tecnica in generale: ARGOMENTI riga 114, voce esatta da confermare.
- **Restano evidenziate (C, non nel registro):** 5 righe; elenco nel riservato.

**Competenza 15** (8 righe evidenziate: A 0, B 0, C 8)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Restano evidenziate (C, non nel registro):** 8 righe; elenco nel riservato.

**Competenza 16** (27 righe evidenziate: A 5, B 4, C 18)

- **Togli, gruppo 2** (1 riga A): da `– I 7 livelli ISO/OSI` a `– I 7 livelli ISO/OSI` (una sola riga).
  - `– I 7 livelli ISO/OSI` — 06/10/2026 h5 «Modello ISO OSI: i sette livelli. QUIZ» (registro v1.7, foglio «4TI Laboratorio professionale», col. J), 20/10 h3 «Modello ISO OSI: ripasso dei 7 livelli» (col. N), 17/11 h3 «ISO OSI, IPv4 e subnetting: ripasso e quiz» (col. Y; FIRMATA il 17/11 alle 11:21); firma di ottobre non provata
- **Togli, gruppo 3** (1 riga A): da `– Incapsulamento: il viaggio di un pacchetto, livello per livello` a `– Incapsulamento: il viaggio di un pacchetto, livello per livello` (una sola riga).
  - `– Incapsulamento: il viaggio di un pacchetto, livello per livello` — 20/10/2026 h4 «ISO OSI: verifica e incapsulamento» (registro v1.7, foglio «4TI Laboratorio professionale», col. O; firma non provata) e 17/11 h3 (col. Y; FIRMATA)
- **Togli, gruppo 4** (2 righe A): da `– Indirizzo IPv4 e maschera di rete` a `– Subnetting`.
  - `– Indirizzo IPv4 e maschera di rete` — 03/11/2026 h3 «Indirizzamento IPv4: rete e host» e h4 «IPv4 e subnetting: maschera e gateway» (registro v1.7, foglio «4TI Laboratorio professionale», col. T e U; FIRMATE il 03/11) e 10/11 h4 e h5 «Indirizzamento IPv4 e subnetting» (col. W, X; FIRMATE il 10/11 alle 10:25)
  - `– Subnetting` — 03/11/2026 h4 «IPv4 e subnetting: maschera e gateway» (col. U), 10/11 h4 e h5 «Indirizzamento IPv4 e subnetting» (col. W, X), 17/11 h3 «ISO OSI, IPv4 e subnetting: ripasso e quiz» (col. Y); FIRMATE
- **Togli, gruppo 5** (1 riga A): da `– Analisi dei requisiti e scelta del progetto` a `– Analisi dei requisiti e scelta del progetto` (una sola riga).
  - `– Analisi dei requisiti e scelta del progetto` — 20/10/2026 h5 «Progetto individuale: analisi requisiti» (registro v1.7, foglio «4TI Laboratorio professionale», col. P) e 06/10 h3 «Definizione del progetto individuale» (col. H); firma non provata (prima del 28/10)
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Il modello TCP/IP` — 27/10/2026 h3 «Protocolli di rete» (col. Q). Motivo: TCP/IP non è nominato (solo ISO/OSI); firma non provata (prima del 28/10).
  - `– Dispositivi di rete e livello di lavoro: hub, switch, access point,…` — 27/10/2026 h4 «Reti e architettura di rete» (col. R). Motivo: i dispositivi di rete e il livello di lavoro non sono nominati; firma non provata (prima del 28/10).
  - `– Gateway, DHCP e DNS` — 03/11/2026 h4 «IPv4 e subnetting: maschera e gateway» (col. U; FIRMATA). Motivo: il gateway sì; DHCP e DNS non sono nominati.
  - `– Controllo di versione con Git` — 03/11/2026 h5 «Sviluppo collaborativo con GitHub» (col. V). Motivo: come la voce della competenza 13.
- **Restano evidenziate (C, non nel registro):** 18 righe; elenco nel riservato.

**Competenza 14** (8 righe evidenziate: A 0, B 1, C 7)

- Nessuna riga A: non si toglie niente in questo blocco.
- **Da decidere (B), restano evidenziate finché il docente non risponde:**
  - `– Controllo di versione con Git` — 03/11/2026 h5 «Sviluppo collaborativo con GitHub» (col. V). Motivo: come la voce della competenza 13.
- **Restano evidenziate (C, non nel registro):** 7 righe; elenco nel riservato.


## 04 Strumenti e prova

1. `strumenti/togli_evidenziatura_allegato_a.py` (v1.0): prende il Word scaricato e l'elenco `…ATTESE-<CLASSE>_v1.0.json`, toglie l'evidenziazione alle sole righe A (stessa competenza, stessa annualità, stesso testo, dentro il blocco «Regge»), scrive un file NUOVO e lo controlla da solo. Se una riga attesa manca o è ambigua, si ferma senza scrivere niente.
2. `strumenti/confronto_allegato_a.py` (v1.1): nuova modalità `--attese`: testo identico, cambiate solo le righe attese, nessun'altra riga ricolorata, nessuna riga attesa rimasta evidenziata. Le modalità PRIMA/DOPO e `--riferimento` della v1.0 non sono cambiate (riprovate: 2INF 94 righe e 3INF 84 righe sulle copie `_v2`, come il 30/11).
3. Prova su copia generata con python-docx (non è un file della scuola): `python3 strumenti/prova_togli_evidenziatura_allegato_a.py`: 9 prove su 9 superate (righe tolte, verde dell'anno scorso e altro docente invariati, riga di altro docente o dell'anno scorso rifiutata, riga ricolorata o testo cambiato o riga rimasta evidenziata rilevati, file esistente non sovrascritto).
4. Prova sulle 4 copie del 30/11 sera (copie nella cartella di lavoro, i file originali non sono toccati): 1INF tolte 19, 2INF 14, 3INF 2, 4TI 6, ogni volta «OK: TESTO IDENTICO, … nessun'altra riga ricolorata»; ripetuta anche sul Word del 02/11 con lo stesso esito; 2INF dopo la prova: 90 righe verdi dell'anno scorso ancora al loro posto.

## 05 Non provato

1. Che nel frattempo nessun altro docente abbia cambiato i file: i conti sono sulle copie delle ~17:50; lo strumento controlla le righe una per una sulla copia fresca e si ferma se una manca. Il rapporto `report/2026-11-30/ALLEGATI-A-AUDIT-FILE-NUOVI-SERA-v1.0.md` (altro agente) non c'era ancora al momento di scrivere: appena c'è, le liste vanno allineate.
2. Che il colore Google Docs sia scritto come evidenziazione di Word (`w:highlight`) o come sfondo (`w:shd`): lo strumento gestisce tutti e due, ma non è provato su un file scaricato dal Drive della scuola.
3. La firma delle lezioni dal 15/09 al 27/10 e del 02/11 (2INF): non provata (`FIRME-REGISTRO-2026-27.md`, audit); per quelle righe il titolo è sul registro.
4. Il contenuto vero delle lezioni: «da confermare dal docente» in `ARGOMENTI-SVOLTI-2026-27.md` per quasi tutte; le righe A hanno il titolo del registro che nomina la voce.

## 06 Registro delle versioni

1. **v1.0 (30/11/2026)**: prima versione. Richiesta del docente, 30/11/2026: «togliere … solo dalle voci FATTE e SEGNATE SUL REGISTRO»; ambito corretto più volte nello stesso pomeriggio (colori equivalenti 17:12; solo l'anno in corso 17:17).
