# Allegati A: audit dei file nuovi della sera del 30/11/2026

**Versione 1.0** — 30/11/2026, ora del sistema 16:06 UTC — Area Docente, **pubblico** (nessun nome di allievo e nessun nome di collega: i colleghi sono indicati col ruolo). Versione completa, con i nomi delle etichette del Word, le regole lette con file e riga e il dettaglio riga per riga: nel riservato `report/2026-11-30/ALLEGATI-A-AUDIT-FILE-NUOVI-SERA-v1.0.md`. **Niente caricato su Drive, nessuna mail inviata, nessun Word modificato.** I capitoli hanno lo stesso numero del riservato; il capitolo 02 («Regole lette») c'è solo là.

> **Come si cita.** «par» = numero di paragrafo (da 1) del file nuovo; «voce» = riga dentro un blocco «Regge», esclusa l'etichetta «Regge»; «evidenziata» = qualunque colore (giallo, verde, altro), regola del docente del 30/11/2026 17:12; l'evidenziazione BIANCA esplicita (highlight white) conta come NON evidenziata e si dice a parte. Strumenti: `strumenti/audit_allegato_a_file_nuovi.py` (questo audit, rilanciabile), `strumenti/confronto_allegato_a.py`, `strumenti/annualita_pfp.py`. Riferimento «02/11» = `programmi-ufficiali/2026-27/20261102_ALLEGATO_A__PFP_*.docx`; file «sera» = `programmi-ufficiali/2026-27/nuovi-20261130-sera/20261130_sera_ALLEGATO_A__PFP_*.docx`.

## 00 Esito in breve

1. **I 4 file della sera sono i 2026-27 giusti** (non i 2025-26 del mattino): la tabella «Annualità» di ognuno ha la riga 2026-2027 con corso e sezione: 1INF I (64486 / 194793), 2INF II (55328 / 190566), 3INF III (45316 / 190549), 4TI IV (63474 / 192872). Gli stessi codici del Word del 02/11. Ora di ultima modifica: **non nel file** (il docx ha solo «creato 2024-10-28»); ora di scarico circa 17:50 (detta dal docente).
2. **Che cosa hanno cambiato gli altri dal 02/11:**
   1. **1INF** (809 -> 827 paragrafi): blocco «SCIENZE» nuovo in comp. 5 (16 righe: 11 gialle, 5 senza evidenziazione); il coordinatore ha messo in giallo 20 righe di comp. 6 (7) e comp. 7 (13); 1 riga di comp. 12 riscritta da un altro docente di laboratorio.
   2. **2INF** (1114 -> 1132): blocco «SCIENZE» in comp. 5 (16 righe); giallo del coordinatore su 18 righe (comp. 6: 6; comp. 7: 12); in comp. 12 un altro docente di laboratorio ha tolto o riscritto 39 righe gialle e imbiancato 8 della I annualità e ha aggiunto un blocco nuovo di 28 righe nella II annualità.
   3. **3INF** (1274 -> 1317): blocco «SCIENZE» in comp. 5 (16 righe); giallo del coordinatore su 13 righe (comp. 6: 5; comp. 7: 8); comp. 12 III annualità: blocco nuovo di 21 righe di un altro docente di laboratorio; comp. 8 II annualità: lo stesso docente ha tolto 4 righe sue gialle; comp. 5 II: 1 riga da giallo a senza evidenziazione.
   4. **4TI** (688 -> 692): il testo coincide col Google Doc del 18/11 (incollato dal docente alle 14:37) tranne due cose: una riga spezzata dall'incolla e un blocco duplicato «COMPETENZA LINGUISTICA» (inglese, 17 paragrafi non vuoti senza evidenziazione) che non c'è più. L'unica riga di Regge che cambia colore è l'etichetta «Regge» di comp. 15 (da gialla a senza evidenziazione).
3. **Righe di Regge: nessuna cambiata dagli altri in 1INF, 2INF, 3INF** (testo e colori identici al 02/11, controllato paragrafo per paragrafo). **4TI: «Etica professionale» è in comp. 15**, nel blocco «Regge» «IV Anno», dopo «Sicurezza dell'informazione» (4 righe, tutte gialle); in comp. 7 non c'è più né «Regge» né «Etica»: come nel Google Doc del 18/11.
4. **Voci di Regge evidenziate (qualunque colore), anno 2026-27 / non evidenziate:** 1INF 62 / 26; 2INF 80 / 14; 3INF 41 / 11; 4TI 51 / 4 (etichette «Regge» escluse). **Annualità vecchie (verde, invariate):** 2INF I annualità 85 voci verdi + 5 etichette; 3INF I annualità 20 + 1, II annualità 55 + 6.
5. **Da ricolorare:** annualità vecchie secondo la mail: **172 righe** (2INF I: 90 = 85 voci + 5 etichette; 3INF I e II: 82 = 75 voci + 7 etichette; capitolo 07); anno 2026-27, classe A (svolte e sul registro): **41 righe** (1INF 19, 2INF 14, 3INF 2, 4TI 6), più 38 da decidere (B) e 155 che restano (C). Le A sono le stesse del rapporto delle 17:30: nessuna riga di Regge è cambiata, quindi la classificazione regge.
6. **Sorprese** (capitoli 08 e 09): lo strumento `togli_evidenziatura_allegato_a.py` v1.0 non copre le annualità vecchie e si ferma su 6 righe di testo ripetuto (2INF); `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.7 dice ancora «il verde resta», contro la regola (a) di oggi; il bianco esplicito conta «altro = evidenziata» nello strumento; il giallo lasciato da altri nelle annualità vecchie (2INF: 27 righe, 3INF: 17) non è di Regge e la mail resta in parte aperta.

## 01 I file e la fonte (originali letti)

| Classe | File (cartella nuovi-20261130-sera) | sha256 (primi 16) | byte | Riga 2026-27 della tabella «Annualità» | docx «creato» | Ultima modifica |
|---|---|---|---|---|---|---|
| 1INF | `20261130_sera_ALLEGATO_A__PFP_1_Operatore_Informatico_2026-2027.docx` | 06a677efcaf95131 | 959037 | I 2026-2027, corso 64486, sez. 194793 | 2024-10-28T14:28:00Z | non nel file |
| 2INF | `20261130_sera_ALLEGATO_A__PFP_2_Operatore_Informatico_2026-2027.docx` | 1dd5d478f5c8dfb8 | 968989 | II 2026-2027, corso 55328, sez. 190566 | 2024-10-28T14:28:00Z | non nel file |
| 3INF | `20261130_sera_ALLEGATO_A__PFP_3_Operatore_Informatico_2026-2027.docx` | ecb2c34510a068da | 975942 | III 2026-2027, corso 45316, sez. 190549 | 2024-10-28T14:28:00Z | non nel file |
| 4TI | `20261130_sera_ALLEGATO_A__PFP_4_Tecnico_Informatico_2026-2027.docx` | 76ae79e889a81898 | 951630 | IV 2026-2027, corso 63474, sez. 192872 | 2024-10-28T14:28:00Z | non nel file |

1. **Ora di scarico:** circa 17:50 del 30/11/2026, detta dal docente (non verificabile nei file). Sul disco i file risultano scritti alle 15:49 UTC. Un file della scuola è «l'ultimo» solo con l'ora dell'ultima modifica letta su Drive (non provato: il docente la scrive in chat al passo (a) della procedura).
2. I 4 file sono quelli che l'archivio delle voci (`ARCHIVIO-VOCI-PROGRAMMA-v1.0.json`, fonti S1-S4) legge: md5 uguali (controllato).
3. Le altre annualità presenti nei file sono normali (COME-SI-AGGIORNA 01.9): 2INF ha la I 2025-2026 (sez. 145031); 3INF la I 2024-2025 e la II 2025-2026; 1INF ha anche II 2027-2028 e III 2028-2029 vuote; 4TI ha la sola IV.

## 03 Che cosa hanno cambiato gli altri docenti dopo il 02/11 (per classe e competenza)

Confronto paragrafo per paragrafo (`confronto_allegato_a.py --riferimento`, rifatto con `audit_allegato_a_file_nuovi.py` per avere competenza, annualità e docente di ogni gruppo). Il docx non ha autori: il chi è dedotto dall'etichetta nella casella o dalla mail; dove non c'è, è scritto «non provato».

### 03.1 1INF (809 -> 827 paragrafi)

| Competenza e annualità | Chi | Che cosa | Righe | Colori |
|---|---|---|---|---|
| c.5 I | docente di Scienze | blocco aggiunto «SCIENZE» | 16 | dopo: 11 giallo, 5 senza evidenziazione |
| c.6 I | coordinatore (per la mail del 27/11; il docx non ha autore) | righe da «senza evidenziazione» a giallo | 7 |  |
| c.7 I | coordinatore (per la mail del 27/11; il docx non ha autore) | righe da «senza evidenziazione» a giallo | 13 |  |
| c.12 I | altro docente di laboratorio | righe riscritte (1 -> 1) | 1 | prima: 1 giallo; dopo: 1 giallo |

### 03.2 2INF (1114 -> 1132 paragrafi)

| Competenza e annualità | Chi | Che cosa | Righe | Colori |
|---|---|---|---|---|
| c.5 II | docente di Scienze | blocco aggiunto «SCIENZE» | 16 | dopo: 9 giallo, 7 senza evidenziazione |
| c.6 II | coordinatore (per la mail del 27/11; il docx non ha autore) | righe da «senza evidenziazione» a giallo | 6 |  |
| c.7 II | coordinatore (per la mail del 27/11; il docx non ha autore) | righe da «bianco esplicito» a giallo | 12 |  |
| c.12 I | altro docente di laboratorio (non provato: righe senza etichetta) | righe da giallo a bianco esplicito | 8 |  |
| c.12 I | altro docente di laboratorio (non provato: righe senza etichetta) | righe tolte | 33 | prima: 33 giallo |
| c.12 I | altro docente di laboratorio (non provato: righe senza etichetta) | righe riscritte (6 -> 1) | 1 | prima: 6 giallo; dopo: 1 bianco esplicito |
| c.12 II | altro docente di laboratorio | blocco aggiunto | 28 | dopo: 20 bianco esplicito, 6 giallo, 2 in parte bianco esplicito+senza evidenziazione |

### 03.3 3INF (1274 -> 1317 paragrafi)

| Competenza e annualità | Chi | Che cosa | Righe | Colori |
|---|---|---|---|---|
| c.5 II | docente di Scienze | riga da giallo a senza evidenziazione («Proteine, zuccheri, lipidi.») | 1 |  |
| c.5 III | docente di Scienze | blocco aggiunto «SCIENZE» | 16 | dopo: 9 giallo, 7 senza evidenziazione |
| c.6 III | coordinatore (per la mail del 27/11; il docx non ha autore) | righe da «senza evidenziazione» a giallo | 5 |  |
| c.7 III | coordinatore (per la mail del 27/11; il docx non ha autore) | righe da «senza evidenziazione» a giallo | 8 |  |
| c.8 II | altro docente di laboratorio | righe tolte | 4 | prima: 4 giallo |
| c.12 III | altro docente di laboratorio | blocco aggiunto | 21 | dopo: 18 giallo, 3 senza evidenziazione |

### 03.4 4TI (688 -> 692 paragrafi)

| Competenza e annualità | Chi | Che cosa | Righe | Colori |
|---|---|---|---|---|
| c.1 IV | docente di Italiano (non provato) | righe riscritte (5 -> 7) | 7 | prima: 3 giallo, 2 bianco esplicito; dopo: 4 giallo, 2 bianco esplicito, 1 in parte bianco esplicito+giallo |
| c.3 (inglese) | non provato | tolto un blocco duplicato «COMPETENZA LINGUISTICA» (inglese, IV Anno vuoto) | 17 | prima: 17 senza evidenziazione |
| c.7 IV | altro docente (senza etichetta) | al posto del blocco «Regge / Etica» (5 righe) ora 16 righe di altro docente | 16 | prima: 5 giallo; dopo: 10 giallo, 6 senza evidenziazione |
| c.10 IV | non provato | aggiunti 2 paragrafi vuoti | 0 |  |
| c.13 IV | non provato | un paragrafo vuoto diventa «1» in fondo al blocco «Regge» (presente anche nel Google Doc del 18/11) | 1 | dopo: 1 senza evidenziazione |
| c.15 IV | Regge (docente o chi per lui: non provato) | etichetta «Regge» da giallo a senza evidenziazione | 1 |  |
| c.15 IV | il docente (spostamento del 18/11) | blocco «Etica professionale» (4 righe) aggiunto in fondo al blocco «Regge» | 4 | dopo: 4 giallo |

**Riga di Regge cambiata dagli altri dopo il 02/11:** 1INF 0, 2INF 0, 3INF 0, 4TI: 1 (etichetta «Regge» di comp. 15, da giallo a senza evidenziazione) e lo spostamento di «Etica professionale» (4 righe) da comp. 7 a comp. 15, fatto dal docente il 18/11.

## 04 Righe di Regge per classe, competenza e annualità (file nuovi)

Voci = righe del blocco «Regge» senza l'etichetta. In 1INF e 3INF comp. 8 dopo il blocco di Regge (9 e 4 voci) ci sono altre righe senza etichetta, gialle, che NON sono di Regge (1INF: 15; 3INF: 12): non contate e non toccate. Il numero di voci di ogni blocco 2026-27 coincide con `registro-allegati.json`, tranne la 4TI comp. 16 (27 voci nel Word; il json ne ha 17: voci di rete aggiunte il 20/10) e comp. 13 (10 voci + un «1» isolato).

### 04.1 1INF

| Comp. | Annualità | Anno | Etichetta «Regge» | Voci | Evidenziate | Non evidenziate | Note |
|---|---|---|---|---|---|---|---|
| 8 | I | 2026-27 | giallo | 9 | 6 | 3 | 15 righe senza etichetta dopo il blocco, non di Regge (15 evidenziate) |
| 12 | I | 2026-27 | giallo | 19 | 10 | 9 |  |
| 13 | I | 2026-27 | giallo | 13 | 8 | 5 |  |
| 14 | I | 2026-27 | giallo | 18 | 18 | 0 |  |
| 15 | I | 2026-27 | giallo | 19 | 12 | 7 |  |
| 16 | I | 2026-27 | giallo | 4 | 4 | 0 |  |
| 17 | I | 2026-27 | giallo | 6 | 4 | 2 |  |

Voci NON evidenziate (par, competenza, colore):

| par | Comp. | Annualità | Voce | Colore |
|---|---|---|---|---|
| 349 | 8 | I | – Bit, byte e multipli (KB, MB, GB) | nessuno |
| 350 | 8 | I | – Conversioni tra le basi 2 e 10 | nessuno |
| 354 | 8 | I | – Regolamento strumenti digitali e intelligenza artificiale | nessuno |
| 540 | 12 | I | Organizzazione del laboratorio: accesso alla postazione, regole, archiviazione del lavoro, | nessuno |
| 541 | 12 | I | – Autenticazione, logout e blocco della sessione (Ctrl+Alt+Canc) | nessuno |
| 542 | 12 | I | – Consegna digitale degli elaborati su Classroom | nessuno |
| 543 | 12 | I | – Regolamento del laboratorio | nessuno |
| 544 | 12 | I | Ciclo di vita del software: richieste di modifica, backlog, sviluppo iterativo Agile, vers | nessuno |
| 545 | 12 | I | – Requisiti e richiesta di modifica | nessuno |
| 546 | 12 | I | – Product backlog e priorità | nessuno |
| 547 | 12 | I | – Sviluppo iterativo e incrementale (Agile) | nessuno |
| 548 | 12 | I | – Versioni del software e changelog | nessuno |
| 664 | 13 | I | Organizzazione del laboratorio: accesso alla postazione, regole, archiviazione del lavoro, | nessuno |
| 665 | 13 | I | – Autenticazione, logout e blocco della sessione (Ctrl+Alt+Canc) | nessuno |
| 666 | 13 | I | – Consegna digitale degli elaborati su Classroom | nessuno |
| 667 | 13 | I | – Regolamento del laboratorio | nessuno |
| 670 | 13 | I | – Standard hardware: form factor, socket, slot PCIe, RAM DDR | nessuno |
| 748 | 15 | I | – Standard hardware: form factor, socket, slot PCIe, RAM DDR | nessuno |
| 751 | 15 | I | Sviluppo di un videogioco 2D con Godot Engine: scene, nodi, risorse grafiche, esportazione | nessuno |
| 752 | 15 | I | – Editor Godot: scena, nodi, Ispettore | nessuno |
| 753 | 15 | I | – Importazione di risorse grafiche | nessuno |
| 754 | 15 | I | – Esportazione per browser e smartphone | nessuno |
| 760 | 15 | I | – File, cartelle e struttura ad albero | nessuno |
| 763 | 15 | I | – Archiviazione locale, in rete e in cloud | nessuno |
| 819 | 17 | I | – File, cartelle e struttura ad albero | nessuno |
| 822 | 17 | I | – Archiviazione locale, in rete e in cloud | nessuno |

### 04.2 2INF

| Comp. | Annualità | Anno | Etichetta «Regge» | Voci | Evidenziate | Non evidenziate | Note |
|---|---|---|---|---|---|---|---|
| 8 | II | 2026-27 | giallo | 13 | 12 | 1 |  |
| 12 | II | 2026-27 | giallo | 9 | 3 | 6 |  |
| 13 | II | 2026-27 | giallo | 6 | 6 | 0 |  |
| 14 | II | 2026-27 | giallo | 17 | 15 | 2 |  |
| 15 | II | 2026-27 | giallo | 26 | 21 | 5 |  |
| 16 | II | 2026-27 | giallo | 10 | 10 | 0 |  |
| 17 | II | 2026-27 | giallo | 13 | 13 | 0 |  |
| 8 | I | anni scorsi | verde | 14 | 14 | 0 |  |
| 13 | I | anni scorsi | verde | 5 | 5 | 0 |  |
| 14 | I | anni scorsi | verde | 20 | 20 | 0 |  |
| 15 | I | anni scorsi | verde | 30 | 30 | 0 |  |
| 16 | I | anni scorsi | verde | 16 | 16 | 0 |  |

Voci NON evidenziate (par, competenza, colore):

| par | Comp. | Annualità | Voce | Colore |
|---|---|---|---|---|
| 513 | 8 | II | – Phishing e ingegneria sociale | nessuno |
| 764 | 12 | II | Controllo di versione e metodologia Agile: Manifesto, backlog, Pull Request, versionamento | nessuno |
| 765 | 12 | II | – Manifesto Agile e principi | nessuno |
| 766 | 12 | II | – Product backlog con stima a punti | nessuno |
| 767 | 12 | II | – Pull Request: struttura e revisione | nessuno |
| 768 | 12 | II | – Versionamento, changelog e grafo dei commit | nessuno |
| 769 | 12 | II | – Verifica di fine modulo | nessuno |
| 915 | 14 | II | – 1ª ora: concetti di rischio e danno | nessuno |
| 916 | 14 | II | – 2ª ora: prevenzione e protezione | nessuno |
| 999 | 15 | II | Programmazione in Lazarus: strutture di selezione if/then/else e selezioni annidate | nessuno |
| 1000 | 15 | II | – Struttura di selezione if/then/else | nessuno |
| 1001 | 15 | II | – Selezioni annidate e indentazione del codice | nessuno |
| 1002 | 15 | II | – Applicazioni di conversione: mph e km/h, °C e °F | nessuno |
| 1003 | 15 | II | – Esercitazioni: Indovina il numero, Cassa del cinema | nessuno |

### 04.3 3INF

| Comp. | Annualità | Anno | Etichetta «Regge» | Voci | Evidenziate | Non evidenziate | Note |
|---|---|---|---|---|---|---|---|
| 8 | III | 2026-27 | giallo | 4 | 4 | 0 | 12 righe senza etichetta dopo il blocco, non di Regge (12 evidenziate) |
| 12 | III | 2026-27 | giallo | 15 | 9 | 6 |  |
| 13 | III | 2026-27 | giallo | 5 | 5 | 0 |  |
| 14 | III | 2026-27 | giallo | 3 | 3 | 0 |  |
| 15 | III | 2026-27 | giallo | 15 | 10 | 5 |  |
| 16 | III | 2026-27 | giallo | 5 | 5 | 0 |  |
| 17 | III | 2026-27 | giallo | 5 | 5 | 0 |  |
| 12 | I | anni scorsi | verde | 20 | 20 | 0 |  |
| 8 | II | anni scorsi | verde | 12 | 12 | 0 |  |
| 12 | II | anni scorsi | verde | 9 | 9 | 0 |  |
| 13 | II | anni scorsi | verde | 7 | 7 | 0 |  |
| 14 | II | anni scorsi | verde | 21 | 21 | 0 |  |
| 15 | II | anni scorsi | verde | 4 | 4 | 0 |  |
| 16 | II | anni scorsi | verde | 2 | 2 | 0 |  |

Voci NON evidenziate (par, competenza, colore):

| par | Comp. | Annualità | Voce | Colore |
|---|---|---|---|---|
| 948 | 12 | III | Sviluppo collaborativo: fork, branch, Pull Request, merge, release; metodologia Agile e Sc | nessuno |
| 949 | 12 | III | – Fork e branch | nessuno |
| 950 | 12 | III | – Pull Request, merge e risoluzione dei conflitti | nessuno |
| 951 | 12 | III | – Release e changelog | nessuno |
| 952 | 12 | III | – Backlog, sprint, review e retrospettiva | nessuno |
| 953 | 12 | III | – Verifica e recupero | nessuno |
| 1161 | 15 | III | – Struttura della pagina in HTML5 | nessuno |
| 1162 | 15 | III | – Fogli di stile CSS3 | nessuno |
| 1163 | 15 | III | – Pubblicazione su GitHub Pages | nessuno |
| 1164 | 15 | III | – Commit e cronologia delle modifiche | nessuno |
| 1165 | 15 | III | – Navigazione multipagina e menu | nessuno |

### 04.4 4TI

| Comp. | Annualità | Anno | Etichetta «Regge» | Voci | Evidenziate | Non evidenziate | Note |
|---|---|---|---|---|---|---|---|
| 13 | IV | 2026-27 | giallo | 11 | 8 | 3 |  |
| 14 | IV | 2026-27 | giallo | 9 | 8 | 1 |  |
| 15 | IV | 2026-27 | nessuno | 8 | 8 | 0 |  |
| 16 | IV | 2026-27 | giallo | 27 | 27 | 0 |  |

Voci NON evidenziate (par, competenza, colore):

| par | Comp. | Annualità | Voce | Colore |
|---|---|---|---|---|
| 545 | 13 | IV | – Analisi dei requisiti e scelta del progetto | nessuno |
| 553 | 13 | IV | – Git e intelligenza artificiale con NotebookLM | nessuno |
| 554 | 13 | IV | 1 | nessuno |
| 581 | 14 | IV | – Analisi dei requisiti e scelta del progetto | nessuno |

### 04.5 Annualità vecchie: evidenziazioni di ALTRI docenti rimaste (non si toccano)

| Classe | Comp. | Annualità | Docente | Colore | Righe |
|---|---|---|---|---|---|
| 2INF | 4 | I | senza etichetta | giallo | 6 |
| 2INF | 5 | I | senza etichetta | giallo | 4 |
| 2INF | 7 | I | senza etichetta | misto:giallo+nessuno | 1 |
| 2INF | 8 | I | senza etichetta | giallo | 8 |
| 2INF | 13 | I | docente di informatica di base | giallo | 8 |
| 3INF | 4 | II | senza etichetta | giallo | 7 |
| 3INF | 4 | II | senza etichetta | misto:giallo+nessuno | 1 |
| 3INF | 5 | II | senza etichetta | misto:giallo+nessuno | 1 |
| 3INF | 5 | II | senza etichetta | giallo | 8 |

La mail chiede «voci evidenziate nel 1 anno» per 2INF comp. 8, 13, 14, 15, 16 e per 3INF comp. 4, 5, 8, 12-16. Dopo aver tolto il verde di Regge restano, nelle annualità vecchie, queste righe gialle di altri: 2INF I annualità comp. 4 (6), 5 (4), 7 (1 mista), 8 (8, senza etichetta, prima del blocco di Regge), 13 (8, docente di informatica di base); 3INF II annualità comp. 4 (8, 1 mista) e comp. 5 (9, 1 mista). In 3INF comp. 8 II annualità il giallo di altro docente di laboratorio è già stato tolto (4 righe cancellate); in 2INF e 3INF comp. 12 il giallo vecchio non c'è più (cancellato o imbiancato da un altro docente).

## 05 Differenze con l'audit del 02/11 (`ALLEGATI-A-AUDIT-FONTI-ORIGINALI-v1.0.md` capitolo 03) e con la mail

| Classe | 02/11: righe / gialle / senza (voci + etichette Regge) | Sera: righe / gialle / senza | Differenza |
|---|---|---|---|
| 1INF | 95 / 69 / 26 | 95 / 69 / 26 | uguale |
| 2INF | 101 / 87 / 14 | 101 / 87 / 14 | uguale (verde 90 uguale) |
| 3INF | 59 / 48 / 11 | 59 / 48 / 11 | uguale (verde 82 uguale) |
| 4TI | 59 / 56 / 3 | 59 / 54 / 5 | comp. 7 -> 15 (Etica); comp. 13 con il «1» isolato (+1 riga senza colore); etichetta comp. 15 senza colore (gialle 56 -> 54) |

«Righe» include le etichette «Regge» (1INF 7, 2INF 7, 3INF 7, 4TI 5 il 02/11 e 4 oggi). Le cifre del 02/11 sono quelle dell'audit (1INF 95/69/26, 2INF 101/87/14, 3INF 59/48/11, 4TI 59/56/3): le ho ricalcolate sul Word del 02/11 e coincidono.

**Colori cambiati dai colleghi (non sono di Regge):**

1. **Giallo del coordinatore** (mail 1634: «alcune competenze le ho evidenziate io di giallo»): ora provato dal file, perché il 02/11 quelle righe non erano evidenziate. 1INF comp. 6 (7 righe) e comp. 7 (13); 2INF comp. 6 (6 da senza evidenziazione) e comp. 7 (12, da bianco esplicito); 3INF comp. 6 (5) e comp. 7 (8). Totale **51 righe**, nessuna in un blocco di Regge. Il giallo è «da erogare» per il coordinatore: non vanno toccate.
2. Nel 2INF un altro docente di laboratorio ha portato il suo blocco di comp. 12 dalla I alla II annualità (testo aggiunto in II, 28 righe; in I tolte 39 righe gialle e imbiancate 8).
3. Nel 3INF lo stesso docente ha aggiunto un blocco in comp. 12 III annualità (21 righe, gialle e senza evidenziazione) e tolto 4 righe sue gialle in comp. 8 II annualità.
4. Il docente di Scienze ha aggiunto il blocco «SCIENZE» in comp. 5 in tutti e tre i file Operatore (16 righe ciascuno; 1INF 11 gialle e 5 senza, 2INF e 3INF 9 gialle e 7 senza).

**La mail del coordinatore (bobina 30/11, righe 1630-1642), stato nei file della sera:**

| Riga | Richiesta | Stato nei file della sera | Di chi |
|---|---|---|---|
| 1630 | pfp 1 e 2, comp. 2 non vuota (o solo in terza) | invariata dal 02/11: nessuna riga cambiata in comp. 2 di 1INF e 2INF | non di Regge; decisione del docente |
| 1632 | pfp 1 e 3, comp. 4 matematica | invariata (nessuna riga cambiata in comp. 4) | matematica |
| 1634 | giallo messo dal coordinatore su pfp 1, 2, 3 | provato: 51 righe in comp. 6 e 7, nessuna di Regge | coordinatore |
| 1636 | pfp 2, comp. 8, 13, 14, 15, 16: voci evidenziate nel 1 anno | il verde di Regge c'è ancora: 90 righe in 5 blocchi (comp. 8: 15, 13: 6, 14: 21, 15: 31, 16: 17, etichette comprese); restano anche 27 righe gialle di altri nella I annualità | nostro (verde); il giallo di altri no |
| 1638 | pfp 3, comp. 4, 5, 8, 12-16: voci evidenziate nel 1 anno | verde di Regge ancora 82 righe in 7 blocchi (II annualità comp. 8, 12-16; I annualità comp. 12); comp. 4 e 5: ancora 17 righe gialle di altri; comp. 8: giallo di un altro docente già tolto | verde nostro; comp. 4, 5 non nostre |
| 1640 | pfp 4, comp. 6: non ci sono argomenti | invariata: nessuna riga cambiata in comp. 6 | non di Regge |
| 1642 | pfp 4, comp. 10: non ci sono argomenti | invariata (solo 2 paragrafi vuoti aggiunti) | Sicurezza: la direzione (R5.2bis) |

## 06 4TI: «Etica professionale», competenze 1, 7 e Google Doc del 18/11

1. **«Etica professionale» è nella competenza 15**, casella «IV Anno», dentro il blocco «Regge», subito dopo «Sicurezza dell'informazione: firewall, segmentazione, autenticazione, backup, phishing, intrusioni» e le sue 3 sotto-voci. Il blocco ha 4 righe («Etica professionale: protezione dei dati, normativa, intelligenza artificiale nel lavoro», «– Protezione dei dati e GDPR», «– Normativa e codice etico», «– Intelligenza artificiale: usi e limiti nel lavoro»), **tutte gialle**. Nella competenza 7 non c'è più né l'etichetta «Regge» né «Etica» (il 02/11 c'erano e erano gialle).
2. **Confronto col Google Doc del 18/11 14:37** (testo incollato dal docente, bobina 18/11 righe 8914-9646: 589 righe non vuote contro 571 del file): il testo del file è **identico** a quello del Doc, comprese le competenze 7 e 15, tranne due punti: a) «Il disagio giovanile…» sta in una riga sola invece di due (a capo dell'incolla); b) il Doc ha un blocco duplicato «COMPETENZA LINGUISTICA» (inglese, versione «lingua straniera (INGLESE)», 17 paragrafi non vuoti, nessuno evidenziato) che nel file non c'è più: dopo il 18/11 qualcuno lo ha tolto, non è di Regge. I colori del Doc non erano leggibili (testo incollato): non provato che coincidano. Nel file l'unico colore cambiato dal 02/11 nelle righe di Regge è l'etichetta «Regge» di comp. 15 (da gialla a senza evidenziazione).
3. **Competenza 1** (altro docente, Italiano; non provato): 5 righe del 02/11 riscritte in 7: «Accoglienza e test di ingresso: Analisi del testo…», «Il disagio giovanile: letture analitiche di brani e racconti…», «L'analisi del testo», «Narrativa: Il ragazzo di Via Padova…», «Ripasso generale di grammatica», «Simulazione delle prove di esame…», «Letture analitiche di brani e racconti storici e fantascientifici». **Competenza 7** (altro docente, senza etichetta): 16 righe al posto del blocco di Regge: 6 senza evidenziazione («Regolamento laboratorio…» fino a «Excel “Calendario 26-27”…») e 10 gialle («Gmail: CC, CCN…» fino a «GDPR - Regolamento 2016/679…»). Non sono di Regge: non si toccano.
4. **Blocco «Regge» della comp. 13:** in fondo c'è una riga «1» senza evidenziazione (il 02/11 era un paragrafo vuoto; c'è anche nel Doc del 18/11, dove l'avevo già segnalata). Non è una voce, ma sta dentro il blocco: gli strumenti la contano come undicesima voce, non evidenziata (voci vere: 10). Da decidere con il docente se toglierla (R5.2: toglierla non aggiunge niente).
5. **Competenze 6 e 10 della 4TI** (mail 1640 e 1642): invariate dal 02/11, ancora senza argomenti (comp. 10: aggiunti solo 2 paragrafi vuoti).

## 07 Lista aggiornata delle voci da ricolorare

### 07.1 Annualità vecchie (regola (a): la mail del coordinatore) — 2INF e 3INF

Tutte le righe evidenziate (verde) del blocco «Regge» nelle annualità precedenti, **etichette «Regge» comprese** (erano già verdi nel file 2025-26: sono righe di Regge e la mail chiede di togliere le evidenziazioni). Le righe di altri docenti nelle stesse annualità non si toccano. 4 e 5 della 3INF non sono di Regge. Elenchi di input, uno per annualità (lo strumento v1.0 accetta una sola annualità per elenco), con il testo di ogni riga:

| Classe | Annualità | Comp. | Righe da togliere | di cui voci | di cui etichetta | Prima voce | Ultima voce |
|---|---|---|---|---|---|---|---|
| 2INF | I | 8 | 15 | 14 | 1 | Presentazione corso | Rischi in rete |
| 2INF | I | 13 | 6 | 5 | 1 | Le parti fondamentali di un PC | Informazioni di base sulle reti |
| 2INF | I | 14 | 21 | 20 | 1 | Prevenzione e protezione | rischio agricoltura |
| 2INF | I | 15 | 31 | 30 | 1 | Architettura del PC | impostazione pagina e tabella |
| 2INF | I | 16 | 17 | 16 | 1 | Componenti PC (memoria di massa e cable) | Reti MAC address |
| 3INF | I | 12 | 21 | 20 | 1 | Presentazione corso | Progetto RAE |
| 3INF | II | 8 | 13 | 12 | 1 | L’ambiente Windows | Scheda di intervento e fatturazione |
| 3INF | II | 12 | 10 | 9 | 1 | Il mondo del lavoro: configurare, assemblare e riparare | Cartografia e Grafica Rappresentazione della terra e al |
| 3INF | II | 13 | 8 | 7 | 1 | Configurare, assemblare e riparare | Lazarus vs Delphi |
| 3INF | II | 14 | 22 | 21 | 1 | Concetti di rischio e danno | rischio agricoltura |
| 3INF | II | 15 | 5 | 4 | 1 | Windows | Prove di alcuni Software disponibili in rete |
| 3INF | II | 16 | 3 | 2 | 1 | Reti Hardware e software | Assemblare e riparare un PC |

Totali: 2INF 90 righe (85 voci + 5 etichette); 3INF 82 righe (75 voci + 7 etichette: I annualità 21, II annualità 61).

| File di input (pubblico, `programmi-ufficiali/2026-27/consegna/`) | Classe | Annualità | Righe | Righe con testo ripetuto nel blocco |
|---|---|---|---|---|
| `20261130_ATTESE-ANNUALITA-PRECEDENTI-2INF-I_v1.0.json` | 2INF | I | 90 | 6 |
| `20261130_ATTESE-ANNUALITA-PRECEDENTI-3INF-I_v1.0.json` | 3INF | I | 21 | 0 |
| `20261130_ATTESE-ANNUALITA-PRECEDENTI-3INF-II_v1.0.json` | 3INF | II | 61 | 0 |

**Testo ripetuto (2INF I annualità):** «Configuratore PC» e «Doc configurazione PC» (comp. 15) e «Pacchetti di rete» (comp. 16) compaiono due volte nello stesso blocco, tutte e due le volte verdi; `togli_evidenziatura_allegato_a.py` v1.0 le chiama «ambigue» e si ferma: serve la modifica indicata nel capitolo 08. **Prova:** su una copia del file della sera (scratchpad, non è un file della scuola) ho tolto l'evidenziazione con la funzione dello strumento a tutte le 90 righe del 2INF e 82 del 3INF: testo identico, cambi solo «verde -> senza evidenziazione» (90 e 82), nessuna riga fuori dai blocchi di Regge, verde residuo 0; restano le gialle di altri (2INF I: 26 +1 mista; 3INF II: 15 +2 miste), che non sono nostre.

### 07.2 Anno 2026-27: solo voci svolte e nel registro (classi A, B, C come nel rapporto delle 17:30)

**Che cosa ho verificato io, sui file della sera:** (1) le righe evidenziate di Regge nel 2026-27 sono 62 + 80 + 41 + 51 = 234 e coincidono una per una con le 234 della tabella del rapporto delle 17:30 (competenza e testo); (2) le 41 righe A sono trovate **una volta sola** nel blocco di Regge (competenza, annualità, testo) e sono evidenziate (`togli_evidenziatura_allegato_a.py --dry-run`: 19, 14, 2, 6); (3) le 104 citazioni «data + titolo» delle righe A e B esistono nelle intestazioni del registro v1.7 (foglio della classe, righe 5-7; 0 mancanti); (4) tutte le voci di Regge dei 4 file, vecchie e nuove (88 + 179 + 127 + 55), sono nell'archivio delle voci v1.0 con lo stesso colore (condizione (c) della regola). **Non rifatto:** il giudizio A/B/C voce per voce (titolo che «nomina» la voce): è del rapporto delle 17:30, che ho riletto per le A e le B.

#### 07.2.1 1INF — ALLEGATO A PFP 1°Operatore Informatico 2026-2027 — tolte 19; da decidere 13; restano 30

**A: da togliere (par nella copia della sera, competenza, voce, fonte: data, ora e titolo del registro v1.7)**

| par | Comp. | Voce | Fonte |
|---|---|---|---|
| 352 | 8 | – Codifica dei caratteri: ASCII e Unicode | 30/10/2026 h1 «Unicode, codice ASCII, interi e stringhe» (registro v1.7, foglio «1INF Tecnologia professionale», col. P; FIRMATA il 30/10 alle 08:42, FIRME-REGISTRO §03) |
| 669 | 13 | – Modello di Von Neumann: CPU, RAM, memorie di massa, scheda madre | 12/11/2026 h6 «Von Neumann: CPU, RAM, memorie di massa» (registro v1.7, foglio «1INF Tecnologia professionale», col. S; FIRMATA il 12/11 alle 13:49; ARGOMENTI riga 100) |
| 671 | 13 | – Configurazione di un PC a budget e documentazione tecnica | 18/11/2026 h1 «Configurazione di un PC a budget» e h2 «PC a budget: prove e documentazione» (registro v1.7, foglio «1INF Impresa simulata (LAB)», col. B e C; FIRMATE il 18/11 alle 08:28) |
| 673 | 13 | Reti locali domestiche e manutenzione ordinaria del PC | intestazione del modulo: le sue tre sotto-voci sono tutte A |
| 674 | 13 | – Dispositivi di rete: modem, router, access point Wi-Fi | 13/11/2026 h5 «Reti locali domestiche: modem e router» (registro v1.7, foglio «1INF Laboratorio professionale», col. AW; FIRMATA il 13/11 alle 12:19; ARGOMENTI riga 103) |
| 675 | 13 | – Manutenzione ordinaria e preventiva | 18/11/2026 h3 «Manutenzione ordinaria e preventiva» (registro v1.7, foglio «1INF Laboratorio professionale», col. AY; FIRMATA il 18/11 alle 08:29) |
| 676 | 13 | – Diagnosi dei guasti: metodo e fasi | 20/11/2026 h4 «Diagnosi dei guasti: metodo e fasi» (foglio «Ore 20-11 e 30-11», riga 5; FIRMA ✓ letta alle 10:45; ARGOMENTI riga 124) |
| 703 | 14 | – 1ª ora: concetti di rischio e danno | 22/10/2026 h6 «Sicurezza: pericolo, danno e rischio» (registro v1.7, foglio «1INF Sicurezza professionale», col. G; titolo della direzione; firma non provata, prima del 28/10) |
| 704 | 14 | – 2ª ora: prevenzione e protezione | 29/10/2026 h6 «Sicurezza ora 2 e 3 : prevenzione e protezione e ORG» (registro v1.7, foglio «1INF Sicurezza professionale», col. H; FIRMATA il 29/10 alle 10:33) |
| 705 | 14 | – 3ª ora: organizzazione della prevenzione aziendale | 29/10/2026 h6 «Sicurezza ora 2 e 3 : prevenzione e protezione e ORG» (col. H; ARGOMENTI riga 70: fatte la 2ª e la 3ª ora) |
| 747 | 15 | – Modello di Von Neumann: CPU, RAM, memorie di massa, scheda madre | 12/11/2026 h6 «Von Neumann: CPU, RAM, memorie di massa» (col. S della Tecnologia; FIRMATA il 12/11 alle 13:49) |
| 749 | 15 | – Configurazione di un PC a budget e documentazione tecnica | 18/11/2026 h1 e h2 «Configurazione di un PC a budget», «PC a budget: prove e documentazione» (Impresa simulata B e C; FIRMATE il 18/11) |
| 756 | 15 | – IDE Lazarus: form e componenti | 28/10/2026 h1 «IDE Lazarus: form e componenti» (registro v1.7, foglio «1INF Laboratorio professionale», col. AG; FIRMATA il 28/10, FIRME-REGISTRO §01; ARGOMENTI riga 78) |
| 764 | 15 | – Copia, spostamento, ridenominazione ed eliminazione dei file | 13/11/2026 h4 «File e cartelle: copia, sposta, elimina» (registro v1.7, foglio «1INF Laboratorio professionale», col. AV; FIRMATA il 13/11 alle 12:19; ARGOMENTI riga 102) |
| 790 | 16 | Reti locali domestiche e manutenzione ordinaria del PC | intestazione del modulo: le sue tre sotto-voci sono tutte A |
| 791 | 16 | – Dispositivi di rete: modem, router, access point Wi-Fi | 13/11/2026 h5 «Reti locali domestiche: modem e router» (col. AW; FIRMATA il 13/11 alle 12:19) |
| 792 | 16 | – Manutenzione ordinaria e preventiva | 18/11/2026 h3 «Manutenzione ordinaria e preventiva» (col. AY; FIRMATA il 18/11 alle 08:29) |
| 793 | 16 | – Diagnosi dei guasti: metodo e fasi | 20/11/2026 h4 «Diagnosi dei guasti: metodo e fasi» (foglio «Ore 20-11 e 30-11», riga 5; FIRMA ✓) |
| 823 | 17 | – Copia, spostamento, ridenominazione ed eliminazione dei file | 13/11/2026 h4 «File e cartelle: copia, sposta, elimina» (col. AV; FIRMATA il 13/11 alle 12:19) |

**B: da decidere (restano evidenziate)**

| par | Comp. | Voce | Fonte e motivo |
|---|---|---|---|
| 355 | 8 | – Deepfake di voce e volto: riconoscimento e prevenzione | 03/11/2026 h6 «Privacy e deepfake con l'intelligenza artificiale» (registro v1.7, foglio «1INF Tecnologia professionale», col. Q; ora 13-14 FIRMATA il 03/11) — ARGOMENTI-SVOLTI-2026-27.md riga 78 dice «previsto, da aggiornare a fine giornata» e non è mai stato aggiornato: il docente conferma che l'ora si è svolta |
| 356 | 8 | – Trattamento delle immagini e privacy | 03/11/2026 h6 «Privacy e deepfake con l'intelligenza artificiale» (col. Q) — il titolo dice privacy, ma il «trattamento delle immagini» non è nominato |
| 668 | 13 | Architettura del PC: componenti, configurazione a budget, assemblaggio e disasse | intestazione del modulo — dipende da «Assemblaggio e disassemblaggio di un PC» (B) |
| 672 | 13 | – Assemblaggio e disassemblaggio di un PC | 16/10/2026 h4, h5, h6 «Assemblaggio PC» (registro v1.7, foglio «1INF Laboratorio professionale», col. X, Y, Z) — il disassemblaggio non è nominato; ora prima del 28/10: firma non provata (FIRME-REGISTRO, audit); la lezione non ha riga in ARGOMENTI-SVOLTI |
| 706 | 14 | – 4ª ora: organi di vigilanza, controllo e assistenza | 04/11/2026 h6 «Rischi infortuni, incidenti e infortuni mancati» (registro v1.7, foglio «1INF Sicurezza professionale», col. I; FIRMATA il 04/11 alle 09:24; titolo della direzione) — il titolo della direzione non coincide con la voce: ARGOMENTI-SVOLTI cap. 4b dice che la lezione era la 4ª ora (organi di vigilanza); fa fede il registro (R5.2bis): decide il docente |
| 707 | 14 | – 5ª ora: rischio infortuni | 04/11/2026 h6 «Rischi infortuni, incidenti e infortuni mancati» (col. I) — il titolo parla di rischio infortuni, ma ARGOMENTI-SVOLTI cap. 4b dice che quella lezione era la 4ª ora e che la 5ª «non risulta svolta in nessun documento» |
| 708 | 14 | – 6ª ora: rischi meccanici ed elettrici generali | 11/11/2026 h6 «11 11 Ora 6: Rischi meccanici ed elettrici generali» (registro v1.7, foglio «1INF Sicurezza professionale», col. J; FIRMATA l'11/11 alle 12:46; scritto dal docente) — il titolo coincide, ma il 18/11 il docente aveva lasciato questa voce «da decidere» (fonti discordanti) e ARGOMENTI cap. 4b dice «da confermare» |
| 719 | 14 | – Sicurezza dei dati: password, account, lavoro salvato in modo sicuro | 16/09/2026 h5 «User e password» (registro v1.7, foglio «1INF Laboratorio professionale», col. C) — la password sì; account e lavoro salvato in modo sicuro non sono nominati |
| 750 | 15 | – Assemblaggio e disassemblaggio di un PC | 16/10/2026 h4-h6 «Assemblaggio PC» (Laboratorio X, Y, Z) — come la voce della competenza 13: il disassemblaggio non è nominato e la firma non è provata |
| 757 | 15 | – TButton, TEdit, TLabel e proprietà Caption | 28/10/2026 h2 «Lazarus: TEdit, TButton e OnClick» (col. AH) e 04/11/2026 h2 «Lazarus: Caption e OnClick, calcolatrice» (col. AN; FIRMATA il 04/11) — TLabel non nominato; ARGOMENTI riga 79 (04/11): «da confermare quanto svolto oltre al far girare l'exe» |
| 758 | 15 | – Gestore dell'evento OnClick | 28/10/2026 h2 «Lazarus: TEdit, TButton e OnClick» (col. AH), 04/11/2026 h2 e h3 «Lazarus: Caption e OnClick, calcolatrice», «Lazarus: OnClick, il cassiere» (col. AN, AO) — i titoli nominano OnClick, ma la voce era stata lasciata «da chiedere al docente» nella traccia del 23/11 |
| 762 | 15 | – Estensioni e tipi di file | 28/10/2026 h3 «Lazarus: file del progetto, consegna» (col. AI) — i file del progetto per estensione sì (ARGOMENTI riga 78); «estensioni e tipi di file» in generale non è nominato |
| 821 | 17 | – Estensioni e tipi di file | 28/10/2026 h3 «Lazarus: file del progetto, consegna» (col. AI) — come la voce «Estensioni e tipi di file» della competenza 15 |

**C: restano evidenziate (nessun titolo del registro le ricalca):** 30 righe; per competenza: comp. 8: 3, comp. 12: 10, comp. 14: 11, comp. 15: 4, comp. 17: 2. Elenco nel rapporto delle 17:30.

#### 07.2.2 2INF — ALLEGATO A PFP 2°Operatore Informatico 2026-2027 — tolte 14; da decidere 10; restano 56

**A: da togliere (par nella copia della sera, competenza, voce, fonte: data, ora e titolo del registro v1.7)**

| par | Comp. | Voce | Fonte |
|---|---|---|---|
| 862 | 13 | – Assemblaggio e smontaggio di un PC | 05/11/2026 h1 «Smontaggio PC: sicurezza e componenti» e h2 «Assemblaggio PC, BIOS e avvio da USB» (registro v1.7, foglio «2INF Laboratorio professionale», col. AL e AM; FIRMATE il 05/11, ore 08:21 e 10:47) |
| 917 | 14 | – 3ª ora: organizzazione della prevenzione aziendale | 16/10/2026 h1 «organizzazione della prevenzione aziendale» (registro v1.7, foglio «2INF Sicurezza professionale», col. E; ARGOMENTI riga 50; firma non provata, prima del 28/10) |
| 919 | 14 | – 5ª ora: rischio infortuni | 30/10/2026 h2 «Sicurezza 5: quinta ora e quiz» (registro v1.7, foglio «2INF Sicurezza professionale», col. H; FIRMATA il 30/10 alle 08:44) |
| 920 | 14 | – 6ª ora: rischi meccanici ed elettrici generali | 13/11/2026 h1 «Sicurezza rischi elettrici e meccanici» (registro v1.7, foglio «2INF Sicurezza professionale», col. J; FIRMATA il 13/11 alle 08:12; titolo della direzione; ARGOMENTI riga 101) |
| 1011 | 15 | – Cicli for e while | 15/10/2026 h2 e h3 «Cicli for e while» (registro v1.7, foglio «2INF Laboratorio professionale», col. U, V), 19/10 h4-h6 (col. W, X, Y), 22/10 h1-h3 (col. Z, AA, AB); firma non provata (prima del 28/10) |
| 1015 | 15 | – Installazione del sistema operativo | 05/11/2026 h3 «Installazione Windows 10, utenti e IP» (registro v1.7, foglio «2INF Laboratorio professionale», col. AN; FIRMATA il 05/11) |
| 1018 | 15 | – Pagine web del negozio | 17/11/2026 h1 «Pagine web: browser, server e HTML» e h2 «Pagine web: lo stile con il CSS» (registro v1.7, foglio «2INF Informatica», col. S e T; FIRMATE il 17/11, 08:15 e 09:18) e 20/11/2026 h1 «Pagine web del negozio: il carrello» (foglio «Ore 20-11 e 30-11», riga 8; FIRMA ✓ alle 08:27) |
| 1020 | 15 | – Gestione degli ordini via e-mail | 20/11/2026 h2 «Ordini via e-mail: conferma simulata» (foglio «Ore 20-11 e 30-11», riga 9; FIRMA ✓ alle 08:27) |
| 1070 | 16 | – Indirizzo IP, indirizzo MAC, gateway | 02/11/2026 h4 «Reti di calcolatori: IP, MAC e gateway» (registro v1.7, foglio «2INF Laboratorio professionale», col. AI; la firma del 02/11 non è provata: FIRME-REGISTRO, audit; ARGOMENTI riga 72) |
| 1071 | 16 | – Servizi DHCP e DNS | 02/11/2026 h5 «Reti di calcolatori: servizi DHCP e DNS» (col. AJ; ARGOMENTI riga 73) e 03/11/2026 h1 «Servizi DHCP e DNS: verifica in 2 passaggi» (registro v1.7, foglio «2INF Informatica», col. O; FIRMATE il 03/11) |
| 1074 | 16 | – Assemblaggio e smontaggio di un PC | 05/11/2026 h1 e h2 «Smontaggio PC: sicurezza e componenti», «Assemblaggio PC, BIOS e avvio da USB» (col. AL, AM; FIRMATE il 05/11) |
| 1120 | 17 | – Cicli for e while | 15/10/2026 h2 e h3 «Cicli for e while» (col. U, V), 19/10 h4-h6 e 22/10 h1-h3 (col. W-AB); firma non provata (prima del 28/10) |
| 1124 | 17 | – Pagine web del negozio | 17/11/2026 h1 e h2 «Pagine web: …» (col. S, T della Informatica; FIRMATE) e 20/11/2026 h1 «Pagine web del negozio: il carrello» (riga 8; FIRMA ✓) |
| 1126 | 17 | – Gestione degli ordini via e-mail | 20/11/2026 h2 «Ordini via e-mail: conferma simulata» (riga 9; FIRMA ✓ alle 08:27) |

**B: da decidere (restano evidenziate)**

| par | Comp. | Voce | Fonte e motivo |
|---|---|---|---|
| 865 | 13 | – Scheda di intervento e preventivo per il cliente | 10/11/2026 h2 «Preventivo PC» (registro v1.7, foglio «2INF Informatica», col. R; FIRMATA il 10/11 alle 09:03) — il preventivo c'è, ma la «scheda di intervento» non è nominata; ARGOMENTI riga 91: voce da confermare |
| 918 | 14 | – 4ª ora: organi di vigilanza, controllo e assistenza | 21/10/2026 h4 «Sicurezza: organizzazione prevenzione» (registro v1.7, foglio «2INF Sicurezza professionale», col. F) — il titolo della direzione non nomina gli organi di vigilanza; ARGOMENTI riga 51 dice che la lezione era la 4ª ora (fa fede il registro, R5.2bis): decide il docente |
| 1005 | 15 | – Scene, nodi e segnali | 08/10/2026 h1 «Progettiamo un video gioco», h2 e h3 «Il Treno Blindato» (registro v1.7, foglio «2INF Laboratorio professionale», col. N, O, P) — il gioco è fatto con Godot (cartella treno-blindato-godot), ma i titoli non nominano scene, nodi e segnali; firma non provata (prima del 28/10) |
| 1006 | 15 | – GDScript: variabili e funzioni | 08/10/2026 h1-h3 «Progettiamo un video gioco», «Il Treno Blindato» (col. N, O, P) — come sopra: GDScript non nominato |
| 1007 | 15 | – Game loop: _process(delta) | 08/10/2026 h1-h3 «Progettiamo un video gioco», «Il Treno Blindato» (col. N, O, P) — come sopra: game loop non nominato |
| 1008 | 15 | – Ramo di sviluppo della classe e rilascio delle versioni | 12/10/2026 h4-h6 «Versioning e teoria Agile», «Pull Request sul gioco della classe», «Backlog, versioni e changelog» (registro v1.7, foglio «2INF Laboratorio professionale», col. Q, R, S) e 29/10/2026 h1-h3 «GitHub e versioning con LAzarus» (col. AF, AG, AH; FIRMATE il 29/10) — versioni e rilascio del gioco di classe sì, ma «ramo di sviluppo della classe» non è nominato |
| 1016 | 15 | – Configurazione di utenti, servizi e risorse condivise | 05/11/2026 h3 «Installazione Windows 10, utenti e IP» (col. AN), 09/11 h4-h6 «Win10 Admin» (col. AO, AP, AQ), 12/11 h1 «Win10: utenti, gruppi e recupero» (col. AR); tutte FIRMATE — gli utenti sì (ARGOMENTI riga 97 collega il 12/11 h1 a questa voce); servizi e risorse condivise non sono nominati |
| 1024 | 15 | – Preventivo | 10/11/2026 h2 «Preventivo PC» (col. R della Informatica; FIRMATA il 10/11 alle 09:03) — non è provato che il preventivo del PC sia quello «del foglio di calcolo»: ARGOMENTI riga 91, voce da confermare; la traccia l'aveva lasciata «da chiedere» |
| 1077 | 16 | – Scheda di intervento e preventivo per il cliente | 10/11/2026 h2 «Preventivo PC» (col. R della Informatica) — come la voce della competenza 13: la «scheda di intervento» non è nominata |
| 1130 | 17 | – Preventivo | 10/11/2026 h2 «Preventivo PC» (col. R della Informatica) — come la voce della competenza 15 |

**C: restano evidenziate (nessun titolo del registro le ricalca):** 56 righe; per competenza: comp. 8: 12, comp. 12: 3, comp. 13: 4, comp. 14: 11, comp. 15: 11, comp. 16: 6, comp. 17: 9. Elenco nel rapporto delle 17:30.

#### 07.2.3 3INF — ALLEGATO A PFP 3°Operatore Informatico 2026-2027 — tolte 2; da decidere 8; restano 31

**A: da togliere (par nella copia della sera, competenza, voce, fonte: data, ora e titolo del registro v1.7)**

| par | Comp. | Voce | Fonte |
|---|---|---|---|
| 1160 | 15 | Sviluppo web: HTML5, CSS3, pubblicazione su GitHub Pages, portfolio delle compet | intestazione del modulo: le sue sotto-voci sono tutte già senza evidenziazione o A |
| 1166 | 15 | – Portfolio delle competenze | 19/10/2026 h2 «Sviluppo web: portfolio delle competenze» (registro v1.7, foglio «3INF Laboratorio professionale», col. AA) e 16/11/2026 h3 «Sviluppo web: portfolio delle competenze» (col. BC; FIRMATA il 16/11 alle 09:41; ARGOMENTI riga 110) |

**B: da decidere (restano evidenziate)**

| par | Comp. | Voce | Fonte e motivo |
|---|---|---|---|
| 1032 | 13 | – Migrazione del progetto da HTML a Godot | 08/10/2026 h4 e h5 «Il Treno Blindato» (registro v1.7, foglio «3INF Laboratorio professionale», col. Q e R) — il gioco è fatto con Godot, ma il titolo non nomina la migrazione da HTML a Godot; firma non provata (prima del 28/10) |
| 1033 | 13 | – GDScript e game loop | 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R) — GDScript e game loop non sono nominati |
| 1034 | 13 | – Collisioni, aree e punteggio | 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R) — collisioni, aree e punteggio non sono nominati |
| 1168 | 15 | – Migrazione del progetto da HTML a Godot | 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R) — come la voce della competenza 13 |
| 1169 | 15 | – GDScript e game loop | 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R) — come la voce della competenza 13 |
| 1170 | 15 | – Collisioni, aree e punteggio | 08/10/2026 h4 e h5 «Il Treno Blindato» (col. Q, R) — come la voce della competenza 13 |
| 1174 | 15 | – Sito per un cliente su GitHub Pages | 19/10/2026 h3 «Pubblicazione su GitHub Pages e verifica» (col. AB) e 16/11/2026 h1 «Sviluppo web: HTML5 e GitHub Pages» (col. BA; FIRMATA il 16/11 alle 09:16) — GitHub Pages sì; il sito «per un cliente» non è nominato |
| 1229 | 16 | – Indirizzamento IP | 02/11/2026 h3 «Mastermind in rete: client e server», 04/11 h4-h5, 11/11 h4 «Comunicazione client server» (col. AP, AQ, AR, AY) — ARGOMENTI riga 80 collega il Mastermind in rete a questa competenza, ma i titoli non nominano l'indirizzamento IP |

**C: restano evidenziate (nessun titolo del registro le ricalca):** 31 righe; per competenza: comp. 8: 4, comp. 12: 9, comp. 13: 2, comp. 14: 3, comp. 15: 4, comp. 16: 4, comp. 17: 5. Elenco nel rapporto delle 17:30.

#### 07.2.4 4TI — ALLEGATO A PFP 4°Tecnico Informatico 2026-2027 — tolte 6; da decidere 7; restano 38

**A: da togliere (par nella copia della sera, competenza, voce, fonte: data, ora e titolo del registro v1.7)**

| par | Comp. | Voce | Fonte |
|---|---|---|---|
| 552 | 13 | – Presentazione del progetto | 17/11/2026 h5 «Presentazione del progetto individuale» (registro v1.7, foglio «4TI Laboratorio professionale», col. AA; FIRMATA il 17/11 alle 11:19; ARGOMENTI riga 115) |
| 659 | 16 | – I 7 livelli ISO/OSI | 06/10/2026 h5 «Modello ISO OSI: i sette livelli. QUIZ» (registro v1.7, foglio «4TI Laboratorio professionale», col. J), 20/10 h3 «Modello ISO OSI: ripasso dei 7 livelli» (col. N), 17/11 h3 «ISO OSI, IPv4 e subnetting: ripasso e quiz» (col. Y; FIRMATA il 17/11 alle 11:21); firma di ottobre non provata |
| 661 | 16 | – Incapsulamento: il viaggio di un pacchetto, livello per livello | 20/10/2026 h4 «ISO OSI: verifica e incapsulamento» (registro v1.7, foglio «4TI Laboratorio professionale», col. O; firma non provata) e 17/11 h3 (col. Y; FIRMATA) |
| 670 | 16 | – Indirizzo IPv4 e maschera di rete | 03/11/2026 h3 «Indirizzamento IPv4: rete e host» e h4 «IPv4 e subnetting: maschera e gateway» (registro v1.7, foglio «4TI Laboratorio professionale», col. T e U; FIRMATE il 03/11) e 10/11 h4 e h5 «Indirizzamento IPv4 e subnetting» (col. W, X; FIRMATE il 10/11 alle 10:25) |
| 671 | 16 | – Subnetting | 03/11/2026 h4 «IPv4 e subnetting: maschera e gateway» (col. U), 10/11 h4 e h5 «Indirizzamento IPv4 e subnetting» (col. W, X), 17/11 h3 «ISO OSI, IPv4 e subnetting: ripasso e quiz» (col. Y); FIRMATE |
| 681 | 16 | – Analisi dei requisiti e scelta del progetto | 20/10/2026 h5 «Progetto individuale: analisi requisiti» (registro v1.7, foglio «4TI Laboratorio professionale», col. P) e 06/10 h3 «Definizione del progetto individuale» (col. H); firma non provata (prima del 28/10) |

**B: da decidere (restano evidenziate)**

| par | Comp. | Voce | Fonte e motivo |
|---|---|---|---|
| 547 | 13 | – Controllo di versione con Git | 03/11/2026 h5 «Sviluppo collaborativo con GitHub» (registro v1.7, foglio «4TI Laboratorio professionale», col. V; FIRMATA il 03/11) — Git sì (29/09 «Git e AI»), ma «controllo di versione con Git» come voce del progetto individuale non è nominata |
| 550 | 13 | – Relazione tecnica | 17/11/2026 h4 «Documentazione tecnica del progetto» (registro v1.7, foglio «4TI Laboratorio professionale», col. Z; FIRMATA il 17/11 alle 11:18) — il titolo nomina la documentazione tecnica in generale: ARGOMENTI riga 114, voce esatta da confermare |
| 660 | 16 | – Il modello TCP/IP | 27/10/2026 h3 «Protocolli di rete» (col. Q) — TCP/IP non è nominato (solo ISO/OSI); firma non provata (prima del 28/10) |
| 662 | 16 | – Dispositivi di rete e livello di lavoro: hub, switch, access point, router, fi | 27/10/2026 h4 «Reti e architettura di rete» (col. R) — i dispositivi di rete e il livello di lavoro non sono nominati; firma non provata (prima del 28/10) |
| 672 | 16 | – Gateway, DHCP e DNS | 03/11/2026 h4 «IPv4 e subnetting: maschera e gateway» (col. U; FIRMATA) — il gateway sì; DHCP e DNS non sono nominati |
| 683 | 16 | – Controllo di versione con Git | 03/11/2026 h5 «Sviluppo collaborativo con GitHub» (col. V) — come la voce della competenza 13 |
| 583 | 14 | – Controllo di versione con Git | 03/11/2026 h5 «Sviluppo collaborativo con GitHub» (col. V) — come la voce della competenza 13 |

**C: restano evidenziate (nessun titolo del registro le ricalca):** 38 righe; per competenza: comp. 13: 5, comp. 14: 7, comp. 15: 8, comp. 16: 18. Elenco nel rapporto delle 17:30.

### 07.3 Che cosa deve risultare per file dopo il lavoro (evidenziate voci di Regge)

| Classe | Annualità vecchie (verde, regola (a)) | 2026-27 (regola (b), solo A) | Etichette «Regge» che restano evidenziate |
|---|---|---|---|
| 1INF | - | I annualità: 62 -> 43 | 7 |
| 2INF | I annualità: 85 -> 0 | II annualità: 80 -> 66 | 7 |
| 3INF | II annualità: 55 -> 0, I annualità: 20 -> 0 | III annualità: 41 -> 39 | 7 |
| 4TI | - | IV annualità: 51 -> 45 | 3 |

## 08 Checklist operativa aggiornata, input dello strumento e coordinamento

### 08.1 Checklist per file (un file e una classe per volta; account PIAMARTA per Drive; Claude lavora sull'account PERSONALE)

1. **Docente, copia fresca (regola (d)):** Account PIAMARTA, Drive della scuola, cartella PFP: apre il file della classe, **scrive in chat l'ora dell'ultima modifica e chi l'ha fatta**, lo scarica come Word e lo manda subito. (I link ai 4 file non sono in `LINK-UTILI.md`: da chiedere una volta e salvare, R4 3quater.)
2. **Claude, controllo di partenza:** `python3 strumenti/confronto_allegato_a.py --riferimento programmi-ufficiali/2026-27/nuovi-20261130-sera/20261130_sera_ALLEGATO_A__PFP_N_….docx FRESCA.docx`. Il riferimento ora è il file della sera (questo audit), non più il 02/11. «NESSUNA modifica di altri»: si va avanti; altrimenti si rifà la classificazione delle righe toccate.
3. **Claude, elaborazione in due passaggi (2INF e 3INF; 1INF e 4TI solo il secondo):** (i) annualità vecchie con gli elenchi `20261130_ATTESE-ANNUALITA-PRECEDENTI-<CLASSE>-<ANNO>_v1.0.json` (una annualità per volta, ognuna sul file prodotto dal passaggio prima); (ii) 2026-27 con `20261130_ATTESE-<CLASSE>_v1.0.json` (classe A). Ogni passaggio scrive un file NUOVO e si controlla da solo (`confronto_allegato_a.py --attese`).
4. **Claude rimanda il file** con SendUserFile e una riga: «tolte N righe, testo identico, nessun'altra riga cambiata» e l'ora annotata dal docente.
5. **Docente, controllo e caricamento:** riguarda l'ora dell'ultima modifica; se è cambiata NON carica e riparte dal punto 1; se è uguale carica il file come NUOVA VERSIONE dello stesso file (tasto destro, Gestisci versioni, Carica nuova versione), poi lo riscarica e lo manda.
6. **Claude, rilettura:** `confronto_allegato_a.py --attese … FRESCA.docx RICARICATA.docx` deve dire «OK»; solo allora scrive «fatto», con l'ora del dato (R7.1). Per le annualità vecchie si rilegge anche con `annualita_pfp.py` (verde 0).
7. **Risposta al coordinatore (bozza, non inviata, decisione del docente):** dopo i caricamenti si può dire che in 2INF e 3INF le voci di Regge evidenziate nel «1 anno» sono state tolte; restano da sistemare, e non sono di Regge: comp. 4 e 5 della 3INF (giallo di altri), comp. 2 (1INF e 2INF), comp. 4 (1INF e 3INF) e comp. 6 e 10 della 4TI (senza argomenti). Il passaggio «solo in terza» per comp. 2 è una decisione del docente.

### 08.2 Coordinamento con l'altro lavoro (agente `ab15dd008eb6772e4`): che cosa ho letto e che cosa NON ho toccato

Letti (non modificati): `programmi-ufficiali/2026-27/consegna/20261130_ATTESE-{1INF,2INF,3INF,4TI}_v1.0.json` (aggiornati alle 15:50 UTC alla copia della sera), `20261130_TOGLIERE-VERDE-SOLO-VOCI-SVOLTE_v1.0.md`, `strumenti/togli_evidenziatura_allegato_a.py` v1.0, `strumenti/confronto_allegato_a.py` v1.1, `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.7, `ALLEGATO-A-REGOLE-SINTESI-v1.1.md`, `ALLEGATI-A-VOCI-SVOLTE-DA-TOGLIERE-v1.0.md` (riservato). Non toccati i file dell'agente `ad193f0933ef3cb53` (archivio delle voci): letti solo `ARCHIVIO-VOCI-PROGRAMMA-v1.0.json` (per la condizione (c)) e lanciato `archivio_voci_controllo.py prima-di-togliere` con uscita nella cartella di lavoro.

**Concordanza:** gli ATTESE v1.0 (62, 80, 41, 51 righe; A 19, 14, 2, 6) coincidono con le mie righe evidenziate di Regge nei file della sera. **Da correggere o decidere (per l'agente `ab15…` e per il docente):**

1. **Annualità vecchie:** `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.7 (01.10, 02.1 punto 2) e il docstring di `togli_evidenziatura_allegato_a.py` dicono «il verde degli anni scorsi resta com'è»; la regola (a) concordata oggi dice il contrario per 2INF e 3INF (mail del 27/11). Serve una v1.8 e un'estensione dello strumento: annualità diversa dalla corrente e riga-etichetta «Regge». Gli elenchi di input sono pronti (capitolo 07.1).
2. **Testo ripetuto nello stesso blocco** (2INF I annualità, 6 righe): lo strumento si ferma («ambigua»). Proposta: accettare tutte le occorrenze quando il numero trovato è uguale a `occorrenze_nel_blocco` (campo già nei miei JSON).
3. **Bianco esplicito:** `confronto_allegato_a.py` mette l'highlight white in `NOMI` come «altro» e `evidenziata("altro")` è vero: una riga con highlight bianco (nei file della sera: 19 paragrafi in 1INF, 80 in 2INF, 139 in 3INF, 3 in 4TI, tutti di altri docenti) conta come evidenziata. Nelle righe di Regge non ce n'è (verificato), quindi oggi non cambia niente; ma per la regola «conta solo evidenziato o no» il bianco esplicito è visivamente non evidenziato. **Da decidere** (R7.6): lo tratto come non evidenziato in questo audit.
4. **Etichette «Regge» della 4TI:** il rapporto delle 17:30 dice 2 etichette che restano evidenziate, la checklist pubblica dice 4. Sui file della sera sono 4, di cui **3 evidenziate** (comp. 13, 14, 16) e 1 senza (comp. 15).
5. **4TI comp. 13:** la riga «1» in fondo al blocco è dentro il blocco di Regge ma non è una voce: gli strumenti la vedono come voce non evidenziata (il rapporto delle 17:30 conta 11 voci).
6. **Riferimento per `--riferimento`:** dopo questo audit il riferimento giusto per i conti è la copia della sera, non il Word del 02/11.

## 09 Sorprese e punti da decidere

1. Nessuna riga di Regge è stata toccata dagli altri docenti in 1INF, 2INF, 3INF: tutta la differenza dal 02/11 è dei colleghi e del coordinatore.
2. Il coordinatore ha messo in giallo 51 righe in comp. 6 e 7 (non nostre): ora si vede nel file, non solo nella mail.
3. Il verde vecchio di Regge c'è ancora tutto (90 in 2INF, 82 in 3INF); il giallo di altri nelle annualità vecchie (2INF 27 righe, 3INF 17) non si toglie con questo lavoro: la mail resta in parte aperta per comp. 4, 5 e per il giallo di comp. 8 e 13 della 2INF (non di Regge).
4. Un docente di Scienze ha aggiunto un blocco in comp. 5 in tutti e tre i file Operatore.
5. 4TI: «Etica professionale» è dove l'ha messa il docente il 18/11 (comp. 15); il file coincide col Google Doc di quel giorno, meno un blocco duplicato di inglese tolto da altri. Resta il «1» isolato in comp. 13 e i doppioni «Progetto individuale…» in comp. 13, 14, 16 e «Packet Tracer» in 14 e 16 (segnalati il 18/11, non toccati).
6. Decisioni che servono al docente (una domanda per volta, R7.6): a) le 38 righe B; b) se le etichette «Regge» delle annualità vecchie si tolgono insieme alle voci (qui sì, proposto); c) il bianco esplicito.

## 10 Non provato

1. L'ora di ultima modifica dei 4 file a scuola e chi li ha modificati: non nei file (il docx ha solo «creato 2024-10-28 14:28 UTC»); l'ora di scarico (circa 17:50) è detta dal docente.
1. Chi ha fatto ogni modifica: il docx non ha autori. Il «coordinatore» per il giallo di comp. 6 e 7 è dedotto dalla mail del 27/11 (non letta su Gmail: l'account collegato è quello personale); gli altri docenti dalle etichette del Word; dove non c'è etichetta, «non provato».
1. Che le righe imbiancate e cancellate in 2INF comp. 12 I annualità siano dello stesso docente del blocco «altro docente di laboratorio» della II annualità: probabile, non provato.
1. Il colore del Google Doc del 18/11 (il testo incollato non lo mostra); l'ora in cui è stato tolto il blocco duplicato di inglese nella 4TI.
1. Che dopo le 15:00 UTC del 30/11 non ci siano altre lezioni segnate sul registro: il registro è la v1.7 (file del 30/11 15:00 UTC) e `FIRME-REGISTRO` v3.18; le firme delle lezioni dal 15/09 al 27/10 e del 02/11 non sono provate (audit del 30/11).
1. Il giudizio A/B/C voce per voce non è stato rifatto da me (capitolo 07.2); le B restano evidenziate finché il docente non decide.
1. I nomi dei menu di Google Drive della procedura («Gestisci versioni», «Carica nuova versione»): non provati sul Drive della scuola (nota di COME-SI-AGGIORNA 02.5).
1. L'archivio delle voci v1.0 è in costruzione (agente `ad193f0933ef3cb53`): la verifica (c) vale per il file del 30/11 15:48 UTC.
1. Che togliere il verde vecchio sia anche ciò che il coordinatore vuole per le etichette «Regge» delle annualità vecchie: la mail dice «voci evidenziate»; le etichette sono incluse per scelta mia, da confermare.
1. Controllo nomi (R1): sul pubblico (questo file, i 3 elenchi JSON, lo strumento, il PDF) un solo allarme, nell'elenco 3INF II annualità, comp. 13: una voce del testo ufficiale dell'Allegato A che contiene una parola di 8 lettere («RO…, nel riservato c'è per esteso»), già presente in altri file pubblici (per esempio `MIE-PARTI-ALLEGATO-A.md` e l'archivio delle voci): la tratto come falso allarme, non so se sia anche un cognome; non ho toccato `parole_comuni`. Il controllo dei push guarda i messaggi dei commit e i file di testo cambiati (fino a 1,5 MB).
1. Nessuna prova su un file della scuola: la prova di rimozione è su una copia di lavoro del file della sera (scratchpad), non caricata.

## 11 Registro delle versioni

1. v1.0 (30/11/2026, ore 16:06 UTC): prima versione, su richiesta del docente. Strumento nuovo `strumenti/audit_allegato_a_file_nuovi.py` v1.0; elenchi di input per le annualità precedenti `consegna/20261130_ATTESE-ANNUALITA-PRECEDENTI-*_v1.0.json`.
