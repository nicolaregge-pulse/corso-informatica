# Archivio delle voci dei programmi (Allegati A e PFP della scuola)

**Versione 1.0** — 30/11/2026 — Area Docente (nessun nome di allievo). Ordine del docente del 30/11/2026: prima di togliere le evidenziazioni dai file della scuola si tiene un ARCHIVIO di tutte le voci del programma. Dati per gli strumenti: `ARCHIVIO-VOCI-PROGRAMMA-v1.0.json` (stessa cartella). Solo lettura dei Word (R5.2: nessuna voce aggiunta, nessun file della scuola toccato).

## 00 Registro delle versioni

1. v1.0 (30/11/2026): prima versione. Fonti: stato attuale (Drive, 30/11 sera), riferimento storico (Word del 02/11), originali 2025-26. Elenco dei file con le voci dei programmi (capitolo 07). Controllo prima di togliere nel riservato: `report/2026-11-30/ARCHIVIO-VOCI-CONTROLLO-PRIMA-DI-TOGLIERE-v1.0.md`.

## 01 Come si legge

1. Ogni voce è un paragrafo della casella «Argomenti» di un Word della scuola, con il testo esatto (spazi in più tolti), la competenza, l'annualità e l'anno scolastico (A.F.), l'etichetta del docente (Regge, Meles, Panaccione, Erba; «senza etichetta» = prima di ogni etichetta della casella) e il colore dell'evidenziazione.
2. Il colore è quello del testo evidenziato nel Word. Per il docente qualunque colore (giallo, verde, ...) vale come «evidenziata»; qui il nome del colore è registrato com'è: giallo, verde, bianco (evidenziazione bianca), nessuna.
3. Tre ruoli per i file: **attuale** = i 4 file scaricati dal Drive il 30/11/2026 sera (~17:50), stato attuale delle voci evidenziate; **storico** = i Word del 02/11/2026, tenuti come riferimento; **precedente** = gli originali 2025-26 per le annualità precedenti.
4. Una voce con la riga «–» davanti è una sotto-voce (campo `sub` nel JSON). Le etichette («Regge», ...) sono registrate a parte (campo `etichette`) e non contano come voci.
5. Dove il registro 2025-26 o precedente manca la scritta è «stato non verificabile» (R7): vedi il DIARIO in `ARGOMENTI-SVOLTI-2026-27.md`.

## 02 File archiviati (fonti)

| Id | Ruolo | File | Data file | Corso | Annualità (A.F.) | Voci | Etichette | md5 (8) |
|---|---|---|---|---|---|---|---|---|
| S1 | attuale | `programmi-ufficiali/2026-27/nuovi-20261130-sera/20261130_sera_ALLEGATO_A__PFP_1_Operatore_Informatico_2026-2027.docx` | 2026-11-30 | 64486 | I 2026-2027; II 2027-2028; III 2028-2029 | 308 | 8 | fa7a845a |
| S2 | attuale | `programmi-ufficiali/2026-27/nuovi-20261130-sera/20261130_sera_ALLEGATO_A__PFP_2_Operatore_Informatico_2026-2027.docx` | 2026-11-30 | 55328 | I 2025-2026; II 2026-2027; III 2027-2028 | 547 | 15 | 349e87ae |
| S3 | attuale | `programmi-ufficiali/2026-27/nuovi-20261130-sera/20261130_sera_ALLEGATO_A__PFP_3_Operatore_Informatico_2026-2027.docx` | 2026-11-30 | 45316 | I 2024-2025; II 2025-2026; III 2026-2027 | 681 | 17 | 0b9f8722 |
| S4 | attuale | `programmi-ufficiali/2026-27/nuovi-20261130-sera/20261130_sera_ALLEGATO_A__PFP_4_Tecnico_Informatico_2026-2027.docx` | 2026-11-30 | 63474 | IV 2026-2027 | 231 | 4 | 234b37f9 |
| F1 | storico | `programmi-ufficiali/2026-27/20261102_ALLEGATO_A__PFP_1_Operatore_Informatico_2026-2027.docx` | 2026-11-20 | 64486 | I 2026-2027; II 2027-2028; III 2028-2029 | 292 | 8 | e50fe933 |
| F2 | storico | `programmi-ufficiali/2026-27/20261102_ALLEGATO_A__PFP_2_Operatore_Informatico_2026-2027.docx` | 2026-11-20 | 55328 | I 2025-2026; II 2026-2027; III 2027-2028 | 542 | 14 | 2cdcfa4b |
| F3 | storico | `programmi-ufficiali/2026-27/20261102_ALLEGATO_A__PFP_3_Operatore_Informatico_2026-2027.docx` | 2026-11-20 | 45316 | I 2024-2025; II 2025-2026; III 2026-2027 | 649 | 16 | 5ade874a |
| F4 | storico | `programmi-ufficiali/2026-27/20261102_ALLEGATO_A__PFP_4_Tecnico_Informatico_2026-2027.docx` | 2026-11-20 | 63474 | IV 2026-2027 | 212 | 5 | e53fed9b |
| D1 | precedente | `programmi-ufficiali/2026-27/nuovi-20261130/20261130_ALLEGATO_A__PFP_1_Operatore_Informatico_2025-2026_DRIVE.docx` | 2026-11-30 | 55328 | I 2025-2026; II 2026-2027; III 2027-2028 | 310 | 7 | b82e8965 |
| D2 | precedente | `programmi-ufficiali/ALLEGATO-A_PFP2_Operatore_2025-26.docx` | 2026-11-20 | 45316 | I 2024-2025; II 2025-2026; III 2026-2027 | 512 | 9 | 65f134cd |
| D3 | precedente | `programmi-ufficiali/ALLEGATO-A_PFP3_Operatore_2025-26.docx` | 2026-11-20 | 35402 | I 2023-2024; II 2024-2025; III 2025-2026 | 600 | 8 | 5d27639b |
| D4 | precedente | `programmi-ufficiali/ALLEGATO-A_PFP4_Tecnico_2025-26.docx` | 2026-11-20 | 55415 | IV 2025-2026 | 145 | 1 | 1d867f58 |
| R1 | precedente | `programmi-ufficiali/ALLEGATO-A_PFP1_Operatore_2025-26.docx` | 2026-11-20 | 55328 | I 2025-2026; II 2026-2027; III 2027-2028 | 354 | 7 | 4281a9cd |

1. Copie identiche (md5 uguale) di file già archiviati, solo elencate:
   1. `programmi-ufficiali/2026-27/nuovi-20261130/20261130_ALLEGATO_A__PFP_2_Operatore_Informatico_2025-2026_DRIVE.docx` = D2 (md5 uguale: sì)
   1. `programmi-ufficiali/2026-27/nuovi-20261130/20261130_ALLEGATO_A__PFP_3_Operatore_Informatico_2025-2026_DRIVE.docx` = D3 (md5 uguale: sì)
   1. `programmi-ufficiali/2026-27/nuovi-20261130/20261130_ALLEGATO_A__PFP_4_Tecnico_Informatico_2025-2026_DRIVE.docx` = D4 (md5 uguale: sì)
2. Non archiviati voce per voce:
   1. `programmi-ufficiali/2026-27/originali-20261014`: Word della scuola del 14/10/2026 (prima del verde nostro): non riletti voce per voce, non provato che il testo sia identico al 02/11.
   1. `programmi-ufficiali/2026-27/consegna`: file derivati nostri (_DA-CONTROLLARE, _v2, _Regge): NON sono fonti, non si caricano.

## 03 Classi, coorti e file

1. Il corso è un triennio (più la quarta a sé): il file PFP della scuola porta più annualità. La classe del 2026-27 e la coorte (README di `programma-svolto/_fonti-registro-2025-26/`):

| Classe 2026-27 | File attuale (Drive 30/11 sera) | Corso | Annualità e anno scolastico | Nell'anno scolastico era |
|---|---|---|---|---|
| 1INF | S1 (PFP 1) | 64486 | I 2026-27 | 1INF |
| 2INF | S2 (PFP 2) | 55328 | I 2025-26, II 2026-27 | 1INF nel 2025-26 |
| 3INF | S3 (PFP 3) | 45316 | I 2024-25, II 2025-26, III 2026-27 | 1INF nel 2024-25, 2INF nel 2025-26 |
| 4TI | S4 (PFP 4) per il IV 2026-27; D3 (originale 2025-26 PFP 3, corso 35402) per gli anni prima | 63474 / 35402 | I 2023-24, II 2024-25, III 2025-26 (D3), IV 2026-27 (S4) | 3INF nel 2025-26 (registro `classe-4.xlsx`) |
| (coorte 4TI 2025-26, già uscita) | D4 | 55415 | IV 2025-26 | 4TI nel 2025-26 |

2. Non provato: che il corso 35402 (D3) sia davvero la coorte della 4TI di quest'anno; lo dice solo il README della cartella dei registri 2025-26 (`classe-4.xlsx` = 3INF 2025-26 «diventa il 4° anno»).

## 04 Differenze tra riferimento storico (02/11) e stato attuale (30/11 sera)

| Confronto | Paragrafi uguali (testo e colore) | Colore cambiato | Solo nel 02/11 | Solo nell'attuale |
|---|---|---|---|---|
| F1->S1 | 279 | 20 | 1 | 17 |
| F2->S2 | 491 | 26 | 39 | 45 |
| F3->S3 | 647 | 14 | 4 | 37 |
| F4->S4 | 206 | 1 | 10 | 28 |

1. Per Regge il testo e il colore sono uguali nel 02/11 e nell'attuale in tutti i file, tranne la 4TI: «Etica professionale» (4 righe e l'etichetta «Regge») è passata dalla competenza 7 alla 15 (spostamento già deciso il 18/11/2026) e l'etichetta «Regge» della competenza 15 è tornata senza colore.
2. Le altre differenze sono righe di altri docenti (testo aggiunto o cambiato, evidenziazioni messe o tolte): sono nel JSON, voce per voce (confrontare i campi `fonte` S e F).

## 05 Conteggio delle voci di Regge per classe, anno e competenza

Fonte per riga: S (attuale) dove c'è, D3/D4 (originali 2025-26) per la 4TI degli anni prima. «Colore» = evidenziazione attuale.

| Classe | Anno | Annualità | Comp. | Voci di Regge | Colore | File |
|---|---|---|---|---|---|---|
| 1INF | 2026-2027 | I | 8 | 24 | giallo 21, nessuna 3 | S1 |
| 1INF | 2026-2027 | I | 12 | 19 | giallo 10, nessuna 9 | S1 |
| 1INF | 2026-2027 | I | 13 | 13 | giallo 8, nessuna 5 | S1 |
| 1INF | 2026-2027 | I | 14 | 18 | giallo 18 | S1 |
| 1INF | 2026-2027 | I | 15 | 19 | giallo 12, nessuna 7 | S1 |
| 1INF | 2026-2027 | I | 16 | 4 | giallo 4 | S1 |
| 1INF | 2026-2027 | I | 17 | 6 | giallo 4, nessuna 2 | S1 |
| 2INF | 2025-2026 | I | 8 | 14 | verde 14 | S2 |
| 2INF | 2025-2026 | I | 13 | 5 | verde 5 | S2 |
| 2INF | 2025-2026 | I | 14 | 20 | verde 20 | S2 |
| 2INF | 2025-2026 | I | 15 | 30 | verde 30 | S2 |
| 2INF | 2025-2026 | I | 16 | 16 | verde 16 | S2 |
| 2INF | 2026-2027 | II | 8 | 13 | giallo 12, nessuna 1 | S2 |
| 2INF | 2026-2027 | II | 12 | 9 | nessuna 6, giallo 3 | S2 |
| 2INF | 2026-2027 | II | 13 | 6 | giallo 6 | S2 |
| 2INF | 2026-2027 | II | 14 | 17 | giallo 15, nessuna 2 | S2 |
| 2INF | 2026-2027 | II | 15 | 26 | giallo 21, nessuna 5 | S2 |
| 2INF | 2026-2027 | II | 16 | 10 | giallo 10 | S2 |
| 2INF | 2026-2027 | II | 17 | 13 | giallo 13 | S2 |
| 3INF | 2024-2025 | I | 12 | 20 | verde 20 | S3 |
| 3INF | 2025-2026 | II | 8 | 12 | verde 12 | S3 |
| 3INF | 2025-2026 | II | 12 | 9 | verde 9 | S3 |
| 3INF | 2025-2026 | II | 13 | 7 | verde 7 | S3 |
| 3INF | 2025-2026 | II | 14 | 21 | verde 21 | S3 |
| 3INF | 2025-2026 | II | 15 | 4 | verde 4 | S3 |
| 3INF | 2025-2026 | II | 16 | 2 | verde 2 | S3 |
| 3INF | 2026-2027 | III | 8 | 16 | giallo 16 | S3 |
| 3INF | 2026-2027 | III | 12 | 15 | giallo 9, nessuna 6 | S3 |
| 3INF | 2026-2027 | III | 13 | 5 | giallo 5 | S3 |
| 3INF | 2026-2027 | III | 14 | 3 | giallo 3 | S3 |
| 3INF | 2026-2027 | III | 15 | 15 | giallo 10, nessuna 5 | S3 |
| 3INF | 2026-2027 | III | 16 | 5 | giallo 5 | S3 |
| 3INF | 2026-2027 | III | 17 | 5 | giallo 5 | S3 |
| 4TI | 2024-2025 | II | 12 | 33 | nessuna 33 | D3 |
| 4TI | 2025-2026 | III | 8 | 12 | nessuna 12 | D3 |
| 4TI | 2025-2026 | III | 12 | 2 | nessuna 2 | D3 |
| 4TI | 2025-2026 | III | 13 | 2 | nessuna 2 | D3 |
| 4TI | 2025-2026 | III | 15 | 2 | nessuna 2 | D3 |
| 4TI | 2025-2026 | III | 16 | 2 | nessuna 2 | D3 |
| 4TI | 2026-2027 | IV | 13 | 11 | giallo 8, nessuna 3 | S4 |
| 4TI | 2026-2027 | IV | 14 | 9 | giallo 8, nessuna 1 | S4 |
| 4TI | 2026-2027 | IV | 15 | 8 | giallo 8 | S4 |
| 4TI | 2026-2027 | IV | 16 | 27 | giallo 27 | S4 |
| (coorte 2025-26 uscita) | 2025-2026 | IV | 7 | 5 | nessuna 5 | D4 |

**Totale per classe e anno** (voci di Regge nell'archivio):

| Classe | Anno | Annualità | File | Voci di Regge |
|---|---|---|---|---|
| 1INF | 2026-2027 | I | S1 | 103 |
| 2INF | 2025-2026 | I | S2 | 85 |
| 2INF | 2026-2027 | II | S2 | 94 |
| 3INF | 2024-2025 | I | S3 | 20 |
| 3INF | 2025-2026 | II | S3 | 55 |
| 3INF | 2026-2027 | III | S3 | 64 |
| 4TI | 2024-2025 | II | D3 | 33 |
| 4TI | 2025-2026 | III | D3 | 20 |
| 4TI | 2026-2027 | IV | S4 | 55 |
| (coorte 2025-26 uscita) | 2025-2026 | IV | D4 | 5 |
| | | | **Totale** | **534** |

Anche le voci degli altri docenti sono tutte nel JSON (5383 paragrafi in totale in 13 file, etichette escluse).

## 06 Tutte le voci di Regge (testo esatto, colore attuale, fonte)

Formato: numero, [colore], testo (id nel JSON; tabella, riga, paragrafo del Word). Le sotto-voci cominciano con «–».

### 1INF, 2026/27, annualità I (file S1)

**Competenza 8.** Utilizzare le tecnologie informatiche per la comunicazione e la ricezione di informazioni

1. [giallo] Rappresentazione dell'informazione: bit, byte, sistemi di numerazione binario, decimale ed esadecimale, codifica dei caratteri (S1-C8-I-001; tabella 8, riga 7, paragrafo 3)
2. [nessuna] – Bit, byte e multipli (KB, MB, GB) (S1-C8-I-002; tabella 8, riga 7, paragrafo 4)
3. [nessuna] – Conversioni tra le basi 2 e 10 (S1-C8-I-003; tabella 8, riga 7, paragrafo 5)
4. [giallo] – Sistema esadecimale (S1-C8-I-004; tabella 8, riga 7, paragrafo 6)
5. [giallo] – Codifica dei caratteri: ASCII e Unicode (S1-C8-I-005; tabella 8, riga 7, paragrafo 7)
6. [giallo] Sicurezza informatica e privacy: regolamento degli strumenti digitali, intelligenza artificiale generativa, deepfake (S1-C8-I-006; tabella 8, riga 7, paragrafo 8)
7. [nessuna] – Regolamento strumenti digitali e intelligenza artificiale (S1-C8-I-007; tabella 8, riga 7, paragrafo 9)
8. [giallo] – Deepfake di voce e volto: riconoscimento e prevenzione (S1-C8-I-008; tabella 8, riga 7, paragrafo 10)
9. [giallo] – Trattamento delle immagini e privacy (S1-C8-I-009; tabella 8, riga 7, paragrafo 11)
10. [giallo] - Esposizione delle regole aula informatica. Presentazione del corso con l’impostazione e-mail, area logica studenti. Sincronizzazione PC e altri device (smartphone) (S1-C8-I-010; tabella 8, riga 7, paragrafo 13)
11. [giallo] - Introduzione all’informatica, utilizzo consapevole della tecnologia: definizione, focus, algoritmi. Applicazione pratica: Netiquette su Google Presentazioni. (S1-C8-I-011; tabella 8, riga 7, paragrafo 14)
12. [giallo] - Google Drive - creazione e/o suddivisione in cartelle/sottocartelle. Creazione e/o condivisione file. (S1-C8-I-012; tabella 8, riga 7, paragrafo 15)
13. [giallo] - Tecniche e strumenti per la gestione del tempo e delle scadenze: ambiente di studio. ergonomia, Google Calendar. Applicazione pratica: Ergonomia su Google Presentazioni. (S1-C8-I-013; tabella 8, riga 7, paragrafo 16)
14. [giallo] - Introduzione hardware del PC: scheda madre, CPU, RAM, Hard Drive, chipset, ecc. (S1-C8-I-014; tabella 8, riga 7, paragrafo 17)
15. [giallo] - Utilizzo dei motori di ricerca. Applicazioni pratiche. (S1-C8-I-015; tabella 8, riga 7, paragrafo 18)
16. [giallo] - Google Documenti: formattazione testi, font, allineamenti, bordi, sfondi, estensione dei file. Applicazione pratica: ricerca tematiche di settore. (S1-C8-I-016; tabella 8, riga 7, paragrafo 19)
17. [giallo] - Google Fogli: formattazione fogli: modifica celle, colonne, righe, creazione di serie, formule basi, grafici (somma, media, min, max, ecc.). Applicazione pratica: traduzioni testi, operazioni su tabelle. (S1-C8-I-017; tabella 8, riga 7, paragrafo 20)
18. [giallo] - Google Presentazioni: creazione di presentazioni efficaci, utilizzo di modelli e temi, inserimento di immagini, video e grafici. (S1-C8-I-018; tabella 8, riga 7, paragrafo 21)
19. [giallo] - Bullismo e Cyberbullismo (definizioni, fattori di rischio, conseguenze, prevenzione). Applicazione pratica: ricerca su Google Presentazioni. (S1-C8-I-019; tabella 8, riga 7, paragrafo 22)
20. [giallo] - Elementi di sicurezza informatica. I malware: phishing, ransomware, rootkit, spyware (definizioni, tipologie, ecc.). Applicazione pratica: ricerca su Google Presentazioni. (S1-C8-I-020; tabella 8, riga 7, paragrafo 23)
21. [giallo] - Gmail: ambiente, invio e ricezione e-mail, gestione contatti. (S1-C8-I-021; tabella 8, riga 7, paragrafo 24)
22. [giallo] - Introduzione al SO Windows 10 / 11: il desktop, le finestre, la gestione di file e cartelle. (S1-C8-I-022; tabella 8, riga 7, paragrafo 25)
23. [giallo] - Introduzione a Google Sites. (S1-C8-I-023; tabella 8, riga 7, paragrafo 26)
24. [giallo] - Canva: guida all’utilizzo di Canva, per elaborare immagini, locandine, loghi, ritaglio immagini, utilizzo elementi, modelli, rimozione sfondo. (S1-C8-I-024; tabella 8, riga 7, paragrafo 27)

**Competenza 12.** Definire e pianificare fasi delle operazioni da compiere, nel rispetto della normativa su…

1. [nessuna] Organizzazione del laboratorio: accesso alla postazione, regole, archiviazione del lavoro, consegna digitale (S1-C12-I-001; tabella 13, riga 5, paragrafo 3)
2. [nessuna] – Autenticazione, logout e blocco della sessione (Ctrl+Alt+Canc) (S1-C12-I-002; tabella 13, riga 5, paragrafo 4)
3. [nessuna] – Consegna digitale degli elaborati su Classroom (S1-C12-I-003; tabella 13, riga 5, paragrafo 5)
4. [nessuna] – Regolamento del laboratorio (S1-C12-I-004; tabella 13, riga 5, paragrafo 6)
5. [nessuna] Ciclo di vita del software: richieste di modifica, backlog, sviluppo iterativo Agile, versioni (S1-C12-I-005; tabella 13, riga 5, paragrafo 7)
6. [nessuna] – Requisiti e richiesta di modifica (S1-C12-I-006; tabella 13, riga 5, paragrafo 8)
7. [nessuna] – Product backlog e priorità (S1-C12-I-007; tabella 13, riga 5, paragrafo 9)
8. [nessuna] – Sviluppo iterativo e incrementale (Agile) (S1-C12-I-008; tabella 13, riga 5, paragrafo 10)
9. [nessuna] – Versioni del software e changelog (S1-C12-I-009; tabella 13, riga 5, paragrafo 11)
10. [giallo] Algoritmi e logica: diagrammi di flusso, programmazione visuale a blocchi, algebra di Boole (S1-C12-I-010; tabella 13, riga 5, paragrafo 12)
11. [giallo] – Diagrammi di flusso (S1-C12-I-011; tabella 13, riga 5, paragrafo 13)
12. [giallo] – Programmazione visuale a blocchi (S1-C12-I-012; tabella 13, riga 5, paragrafo 14)
13. [giallo] – Porte logiche AND, OR, NOT (S1-C12-I-013; tabella 13, riga 5, paragrafo 15)
14. [giallo] Terminologia tecnica di settore: glossario multilingue (S1-C12-I-014; tabella 13, riga 5, paragrafo 16)
15. [giallo] – Glossario tecnico personale (almeno 50 termini) (S1-C12-I-015; tabella 13, riga 5, paragrafo 17)
16. [giallo] – Terminologia inglese dell'informatica (S1-C12-I-016; tabella 13, riga 5, paragrafo 18)
17. [giallo] Figure professionali e processi del settore ICT (S1-C12-I-017; tabella 13, riga 5, paragrafo 19)
18. [giallo] – Profili professionali dell'informatica (S1-C12-I-018; tabella 13, riga 5, paragrafo 20)
19. [giallo] – Competenze richieste all'operatore informatico (S1-C12-I-019; tabella 13, riga 5, paragrafo 21)

**Competenza 13.** Approntare, monitorare e curare la manutenzione ordinaria di strumenti, utensili, attrezz…

1. [nessuna] Organizzazione del laboratorio: accesso alla postazione, regole, archiviazione del lavoro, consegna digitale (S1-C13-I-001; tabella 14, riga 5, paragrafo 3)
2. [nessuna] – Autenticazione, logout e blocco della sessione (Ctrl+Alt+Canc) (S1-C13-I-002; tabella 14, riga 5, paragrafo 4)
3. [nessuna] – Consegna digitale degli elaborati su Classroom (S1-C13-I-003; tabella 14, riga 5, paragrafo 5)
4. [nessuna] – Regolamento del laboratorio (S1-C13-I-004; tabella 14, riga 5, paragrafo 6)
5. [giallo] Architettura del PC: componenti, configurazione a budget, assemblaggio e disassemblaggio (S1-C13-I-005; tabella 14, riga 5, paragrafo 7)
6. [giallo] – Modello di Von Neumann: CPU, RAM, memorie di massa, scheda madre (S1-C13-I-006; tabella 14, riga 5, paragrafo 8)
7. [nessuna] – Standard hardware: form factor, socket, slot PCIe, RAM DDR (S1-C13-I-007; tabella 14, riga 5, paragrafo 9)
8. [giallo] – Configurazione di un PC a budget e documentazione tecnica (S1-C13-I-008; tabella 14, riga 5, paragrafo 10)
9. [giallo] – Assemblaggio e disassemblaggio di un PC (S1-C13-I-009; tabella 14, riga 5, paragrafo 11)
10. [giallo] Reti locali domestiche e manutenzione ordinaria del PC (S1-C13-I-010; tabella 14, riga 5, paragrafo 12)
11. [giallo] – Dispositivi di rete: modem, router, access point Wi-Fi (S1-C13-I-011; tabella 14, riga 5, paragrafo 13)
12. [giallo] – Manutenzione ordinaria e preventiva (S1-C13-I-012; tabella 14, riga 5, paragrafo 14)
13. [giallo] – Diagnosi dei guasti: metodo e fasi (S1-C13-I-013; tabella 14, riga 5, paragrafo 15)

**Competenza 14.** Operare in sicurezza e nel rispetto delle norme di igiene e di salvaguardia ambientale, i…

1. [giallo] Sicurezza sul lavoro: le 16 lezioni del corso ufficiale; sicurezza dei dati e degli account (S1-C14-I-001; tabella 15, riga 5, paragrafo 3)
2. [giallo] – 1ª ora: concetti di rischio e danno (S1-C14-I-002; tabella 15, riga 5, paragrafo 4)
3. [giallo] – 2ª ora: prevenzione e protezione (S1-C14-I-003; tabella 15, riga 5, paragrafo 5)
4. [giallo] – 3ª ora: organizzazione della prevenzione aziendale (S1-C14-I-004; tabella 15, riga 5, paragrafo 6)
5. [giallo] – 4ª ora: organi di vigilanza, controllo e assistenza (S1-C14-I-005; tabella 15, riga 5, paragrafo 7)
6. [giallo] – 5ª ora: rischio infortuni (S1-C14-I-006; tabella 15, riga 5, paragrafo 8)
7. [giallo] – 6ª ora: rischi meccanici ed elettrici generali (S1-C14-I-007; tabella 15, riga 5, paragrafo 9)
8. [giallo] – 7ª ora: macchine e attrezzature (S1-C14-I-008; tabella 15, riga 5, paragrafo 10)
9. [giallo] – 8ª ora: cadute dall'alto, esplosione, rischi chimici, nebbie, oli, fumi, vapori, polveri (S1-C14-I-009; tabella 15, riga 5, paragrafo 11)
10. [giallo] – 9ª ora: rischi cancerogeni e biologici (S1-C14-I-010; tabella 15, riga 5, paragrafo 12)
11. [giallo] – 10ª ora: radiazioni e rischi fisici, rumore, vibrazioni (S1-C14-I-011; tabella 15, riga 5, paragrafo 13)
12. [giallo] – 11ª ora: microclima, illuminazione, videoterminali (S1-C14-I-012; tabella 15, riga 5, paragrafo 14)
13. [giallo] – 12ª ora: DPI, organizzazione e ambiente di lavoro, stress lavoro-correlato (S1-C14-I-013; tabella 15, riga 5, paragrafo 15)
14. [giallo] – 13ª ora: movimentazione manuale dei carichi e delle merci (S1-C14-I-014; tabella 15, riga 5, paragrafo 16)
15. [giallo] – 14ª ora: segnaletica ed emergenza (S1-C14-I-015; tabella 15, riga 5, paragrafo 17)
16. [giallo] – 15ª ora: rischio incendi, procedure di esodo, procedure di sicurezza (S1-C14-I-016; tabella 15, riga 5, paragrafo 18)
17. [giallo] – 16ª ora: primo soccorso, incendi e infortuni mancati (S1-C14-I-017; tabella 15, riga 5, paragrafo 19)
18. [giallo] – Sicurezza dei dati: password, account, lavoro salvato in modo sicuro (S1-C14-I-018; tabella 15, riga 5, paragrafo 20)

**Competenza 15.** Installare, configurare e utilizzare supporti informatici hardware e software tipici dell…

1. [giallo] Architettura del PC: componenti, configurazione a budget, assemblaggio e disassemblaggio (S1-C15-I-001; tabella 16, riga 5, paragrafo 3)
2. [giallo] – Modello di Von Neumann: CPU, RAM, memorie di massa, scheda madre (S1-C15-I-002; tabella 16, riga 5, paragrafo 4)
3. [nessuna] – Standard hardware: form factor, socket, slot PCIe, RAM DDR (S1-C15-I-003; tabella 16, riga 5, paragrafo 5)
4. [giallo] – Configurazione di un PC a budget e documentazione tecnica (S1-C15-I-004; tabella 16, riga 5, paragrafo 6)
5. [giallo] – Assemblaggio e disassemblaggio di un PC (S1-C15-I-005; tabella 16, riga 5, paragrafo 7)
6. [nessuna] Sviluppo di un videogioco 2D con Godot Engine: scene, nodi, risorse grafiche, esportazione per browser e smartphone (S1-C15-I-006; tabella 16, riga 5, paragrafo 8)
7. [nessuna] – Editor Godot: scena, nodi, Ispettore (S1-C15-I-007; tabella 16, riga 5, paragrafo 9)
8. [nessuna] – Importazione di risorse grafiche (S1-C15-I-008; tabella 16, riga 5, paragrafo 10)
9. [nessuna] – Esportazione per browser e smartphone (S1-C15-I-009; tabella 16, riga 5, paragrafo 11)
10. [giallo] Programmazione a eventi con Lazarus (Free Pascal): form, componenti, proprietà, gestori di evento (S1-C15-I-010; tabella 16, riga 5, paragrafo 12)
11. [giallo] – IDE Lazarus: form e componenti (S1-C15-I-011; tabella 16, riga 5, paragrafo 13)
12. [giallo] – TButton, TEdit, TLabel e proprietà Caption (S1-C15-I-012; tabella 16, riga 5, paragrafo 14)
13. [giallo] – Gestore dell'evento OnClick (S1-C15-I-013; tabella 16, riga 5, paragrafo 15)
14. [giallo] File e file system: struttura ad albero delle cartelle, percorsi, estensioni, archiviazione locale, in rete e in cloud (S1-C15-I-014; tabella 16, riga 5, paragrafo 16)
15. [nessuna] – File, cartelle e struttura ad albero (S1-C15-I-015; tabella 16, riga 5, paragrafo 17)
16. [giallo] – Percorso assoluto e relativo (S1-C15-I-016; tabella 16, riga 5, paragrafo 18)
17. [giallo] – Estensioni e tipi di file (S1-C15-I-017; tabella 16, riga 5, paragrafo 19)
18. [nessuna] – Archiviazione locale, in rete e in cloud (S1-C15-I-018; tabella 16, riga 5, paragrafo 20)
19. [giallo] – Copia, spostamento, ridenominazione ed eliminazione dei file (S1-C15-I-019; tabella 16, riga 5, paragrafo 21)

**Competenza 16.** Eseguire la manutenzione ordinaria e straordinaria di sistemi, reti, dispositivi e termin…

1. [giallo] Reti locali domestiche e manutenzione ordinaria del PC (S1-C16-I-001; tabella 17, riga 5, paragrafo 3)
2. [giallo] – Dispositivi di rete: modem, router, access point Wi-Fi (S1-C16-I-002; tabella 17, riga 5, paragrafo 4)
3. [giallo] – Manutenzione ordinaria e preventiva (S1-C16-I-003; tabella 17, riga 5, paragrafo 5)
4. [giallo] – Diagnosi dei guasti: metodo e fasi (S1-C16-I-004; tabella 17, riga 5, paragrafo 6)

**Competenza 17.** Effettuare l’elaborazione, manutenzione e trasmissione di dati gestiti da archivi digitali

1. [giallo] File e file system: struttura ad albero delle cartelle, percorsi, estensioni, archiviazione locale, in rete e in cloud (S1-C17-I-001; tabella 18, riga 5, paragrafo 3)
2. [nessuna] – File, cartelle e struttura ad albero (S1-C17-I-002; tabella 18, riga 5, paragrafo 4)
3. [giallo] – Percorso assoluto e relativo (S1-C17-I-003; tabella 18, riga 5, paragrafo 5)
4. [giallo] – Estensioni e tipi di file (S1-C17-I-004; tabella 18, riga 5, paragrafo 6)
5. [nessuna] – Archiviazione locale, in rete e in cloud (S1-C17-I-005; tabella 18, riga 5, paragrafo 7)
6. [giallo] – Copia, spostamento, ridenominazione ed eliminazione dei file (S1-C17-I-006; tabella 18, riga 5, paragrafo 8)

### 2INF, 2025/26, annualità I (file S2)

**Competenza 8.** Utilizzare le tecnologie informatiche per la comunicazione e la ricezione di informazioni

19. [verde] Presentazione corso (S2-C8-I-019; tabella 8, riga 7, paragrafo 24)
20. [verde] Creazione Area Logica (S2-C8-I-020; tabella 8, riga 7, paragrafo 25)
21. [verde] Norme comuni (S2-C8-I-021; tabella 8, riga 7, paragrafo 26)
22. [verde] Cosa faremo quest'anno. (S2-C8-I-022; tabella 8, riga 7, paragrafo 27)
23. [verde] Memorie di massa e RAM (S2-C8-I-023; tabella 8, riga 7, paragrafo 28)
24. [verde] Video di Jobs (S2-C8-I-024; tabella 8, riga 7, paragrafo 29)
25. [verde] Introduzione Glossario informatico (S2-C8-I-025; tabella 8, riga 7, paragrafo 30)
26. [verde] Creazione Glossario (S2-C8-I-026; tabella 8, riga 7, paragrafo 32)
27. [verde] Architettura del PC (S2-C8-I-027; tabella 8, riga 7, paragrafo 34)
28. [verde] Utilizzo della Suite Google (S2-C8-I-028; tabella 8, riga 7, paragrafo 36)
29. [verde] La rete: Hardware e software (S2-C8-I-029; tabella 8, riga 7, paragrafo 38)
30. [verde] Reti e cittadinanza digitale Tipologie di reti LAN e WAN, protocolli di rete e funzionamento del web, sicurezza informatica, privacy e uso consapevole della tecnologia. (S2-C8-I-030; tabella 8, riga 7, paragrafo 39)
31. [verde] Social e comunicazione sulla rete (S2-C8-I-031; tabella 8, riga 7, paragrafo 41)
32. [verde] Rischi in rete (S2-C8-I-032; tabella 8, riga 7, paragrafo 42)

**Competenza 13.** Approntare, monitorare e curare la manutenzione ordinaria di strumenti, utensili, attrezz…

1. [verde] Le parti fondamentali di un PC (S2-C13-I-001; tabella 14, riga 5, paragrafo 5)
2. [verde] Hardware e architettura Architettura di Von Neumann, componenti della CPU, memorie RAM e ROM, memorie di massa, periferiche di input e output, evoluzione storica dei calcolatori. (S2-C13-I-002; tabella 14, riga 5, paragrafo 6)
3. [verde] Rappresentazione delle informazioni Sistemi di numerazione binario decimale ed esadecimale, codifica del testo ASCII e Unicode, digitalizzazione di immagini e suoni, bit byte e unità di misura. (S2-C13-I-003; tabella 14, riga 5, paragrafo 7)
4. [verde] Assemblare un PC (S2-C13-I-004; tabella 14, riga 5, paragrafo 9)
5. [verde] Informazioni di base sulle reti (S2-C13-I-005; tabella 14, riga 5, paragrafo 12)

**Competenza 14.** Operare in sicurezza e nel rispetto delle norme di igiene e di salvaguardia ambientale, i…

1. [verde] Prevenzione e protezione (S2-C14-I-001; tabella 15, riga 5, paragrafo 4)
2. [verde] Organizzazione della prevenzione aziendale (S2-C14-I-002; tabella 15, riga 5, paragrafo 5)
3. [verde] rischio-infortuni (S2-C14-I-003; tabella 15, riga 5, paragrafo 6)
4. [verde] Meccanici e elettrici generali (S2-C14-I-004; tabella 15, riga 5, paragrafo 7)
5. [verde] Macchine attrezzature (S2-C14-I-005; tabella 15, riga 5, paragrafo 8)
6. [verde] Etichettatura rischi biologici e nucleari (S2-C14-I-006; tabella 15, riga 5, paragrafo 9)
7. [verde] Rischi fisici vibrazioni rumore e radiazioni (S2-C14-I-007; tabella 15, riga 5, paragrafo 10)
8. [verde] Microclima illuminazione videoterminali (S2-C14-I-008; tabella 15, riga 5, paragrafo 11)
9. [verde] dpi (S2-C14-I-009; tabella 15, riga 5, paragrafo 12)
10. [verde] organizzazione del lavoro (S2-C14-I-010; tabella 15, riga 5, paragrafo 13)
11. [verde] ambiente di lavoro (S2-C14-I-011; tabella 15, riga 5, paragrafo 14)
12. [verde] stress da lavoro correlato (S2-C14-I-012; tabella 15, riga 5, paragrafo 15)
13. [verde] Movimentazione manuali carichi (S2-C14-I-013; tabella 15, riga 5, paragrafo 16)
14. [verde] Movimentazione merci (S2-C14-I-014; tabella 15, riga 5, paragrafo 17)
15. [verde] Segnaletica e emergenza (S2-C14-I-015; tabella 15, riga 5, paragrafo 18)
16. [verde] rischio incendi e procedure di esodo (S2-C14-I-016; tabella 15, riga 5, paragrafo 19)
17. [verde] procedure di sicurezza in base al profilo di rischio (S2-C14-I-017; tabella 15, riga 5, paragrafo 20)
18. [verde] Rischio procedure organizzative primo soccorso (S2-C14-I-018; tabella 15, riga 5, paragrafo 21)
19. [verde] incendi e infortuni mancati (S2-C14-I-019; tabella 15, riga 5, paragrafo 22)
20. [verde] rischio agricoltura (S2-C14-I-020; tabella 15, riga 5, paragrafo 23)

**Competenza 15.** Installare, configurare e utilizzare supporti informatici hardware e software tipici dell…

1. [verde] Architettura del PC (S2-C15-I-001; tabella 16, riga 5, paragrafo 5)
2. [verde] Utilizzo della Suite Google (S2-C15-I-002; tabella 16, riga 5, paragrafo 6)
3. [verde] Applicativi di produttività Elaborazione testi, fogli di calcolo con formule e funzioni, creazione di grafici, sviluppo di presentazioni multimediali. (S2-C15-I-003; tabella 16, riga 5, paragrafo 7)
4. [verde] La rete: Hardware e software (S2-C15-I-004; tabella 16, riga 5, paragrafo 9)
5. [verde] Social e comunicazione sulla rete (S2-C15-I-005; tabella 16, riga 5, paragrafo 10)
6. [verde] Rischi in rete (S2-C15-I-006; tabella 16, riga 5, paragrafo 11)
7. [verde] Windows (S2-C15-I-007; tabella 16, riga 5, paragrafo 13)
8. [verde] Il Web (S2-C15-I-008; tabella 16, riga 5, paragrafo 14)
9. [verde] Strumenti Google (S2-C15-I-009; tabella 16, riga 5, paragrafo 16)
10. [verde] Configuratore PC (S2-C15-I-010; tabella 16, riga 5, paragrafo 17)
11. [verde] Doc configurazione PC (S2-C15-I-011; tabella 16, riga 5, paragrafo 19)
12. [verde] Accesso a Classroom (S2-C15-I-012; tabella 16, riga 5, paragrafo 23)
13. [verde] Case, Ram, VGA (S2-C15-I-013; tabella 16, riga 5, paragrafo 24)
14. [verde] Google chat - Piantina di classe (S2-C15-I-014; tabella 16, riga 5, paragrafo 25)
15. [verde] Impostazioni lavori in Document, Classroom, creazione grafici in Fogli (S2-C15-I-015; tabella 16, riga 5, paragrafo 27)
16. [verde] Document e Classroom (S2-C15-I-016; tabella 16, riga 5, paragrafo 28)
17. [verde] Inserimento immagini - Grafico con Fogli (S2-C15-I-017; tabella 16, riga 5, paragrafo 29)
18. [verde] Motherboard (S2-C15-I-018; tabella 16, riga 5, paragrafo 30)
19. [verde] Motherboard - Compito Slot - Socket (S2-C15-I-019; tabella 16, riga 5, paragrafo 31)
20. [verde] Assegnamento compito sugli Hard Disk e inizio lavori in classe (S2-C15-I-020; tabella 16, riga 5, paragrafo 32)
21. [verde] Smontaggio e assemblaggio PC (S2-C15-I-021; tabella 16, riga 5, paragrafo 33)
22. [verde] Assemblaggio PC (S2-C15-I-022; tabella 16, riga 5, paragrafo 34)
23. [verde] Cookies (S2-C15-I-023; tabella 16, riga 5, paragrafo 36)
24. [verde] I cookies tecnici (sessione, generici, persistenti), stat,profil (S2-C15-I-024; tabella 16, riga 5, paragrafo 37)
25. [verde] Video Cookies (S2-C15-I-025; tabella 16, riga 5, paragrafo 38)
26. [verde] Configuratore PC (S2-C15-I-026; tabella 16, riga 5, paragrafo 40)
27. [verde] Creazione presentazione CONFIGURATORE (S2-C15-I-027; tabella 16, riga 5, paragrafo 41)
28. [verde] Doc configurazione PC (S2-C15-I-028; tabella 16, riga 5, paragrafo 42)
29. [verde] Realizzazione e prova configuratore (S2-C15-I-029; tabella 16, riga 5, paragrafo 43)
30. [verde] impostazione pagina e tabella (S2-C15-I-030; tabella 16, riga 5, paragrafo 44)

**Competenza 16.** Eseguire la manutenzione ordinaria e straordinaria di sistemi, reti, dispositivi e termin…

1. [verde] Componenti PC (memoria di massa e cable) (S2-C16-I-001; tabella 17, riga 5, paragrafo 5)
2. [verde] Glossario rete (S2-C16-I-002; tabella 17, riga 5, paragrafo 6)
3. [verde] Continuazione reti WLAN e pacchetti (S2-C16-I-003; tabella 17, riga 5, paragrafo 7)
4. [verde] Velocità 2.4 Ghz, 5 Ghz, cavo e Speed Test (S2-C16-I-004; tabella 17, riga 5, paragrafo 8)
5. [verde] Router switch, Hub Powerline, Data extender (S2-C16-I-005; tabella 17, riga 5, paragrafo 9)
6. [verde] La rete in casa (S2-C16-I-006; tabella 17, riga 5, paragrafo 10)
7. [verde] Stampanti laser e Jet (S2-C16-I-007; tabella 17, riga 5, paragrafo 11)
8. [verde] Lavoro in classe: doc stampante laser (S2-C16-I-008; tabella 17, riga 5, paragrafo 12)
9. [verde] Scheda di ritiro PC (S2-C16-I-009; tabella 17, riga 5, paragrafo 13)
10. [verde] Configurazione PC (S2-C16-I-010; tabella 17, riga 5, paragrafo 14)
11. [verde] Pacchetti di rete (S2-C16-I-011; tabella 17, riga 5, paragrafo 15)
12. [verde] Pacchetti di rete (S2-C16-I-012; tabella 17, riga 5, paragrafo 16)
13. [verde] Rete a pacchetti (S2-C16-I-013; tabella 17, riga 5, paragrafo 17)
14. [verde] Modem e  Voip (S2-C16-I-014; tabella 17, riga 5, paragrafo 18)
15. [verde] Le reti, GPS (S2-C16-I-015; tabella 17, riga 5, paragrafo 19)
16. [verde] Reti MAC address (S2-C16-I-016; tabella 17, riga 5, paragrafo 20)

### 2INF, 2026/27, annualità II (file S2)

**Competenza 8.** Utilizzare le tecnologie informatiche per la comunicazione e la ricezione di informazioni

1. [giallo] Intelligenza artificiale generativa nello studio e nel lavoro: base documentale, prompt, limiti (S2-C8-II-001; tabella 8, riga 8, paragrafo 3)
2. [giallo] – Base documentale in Markdown per l'assistente AI (S2-C8-II-002; tabella 8, riga 8, paragrafo 4)
3. [giallo] – Progettazione dei prompt (S2-C8-II-003; tabella 8, riga 8, paragrafo 5)
4. [giallo] – Limiti, errori e regole d'uso (S2-C8-II-004; tabella 8, riga 8, paragrafo 6)
5. [giallo] Produzione multimediale: fotoritocco, montaggio video, presentazione tecnica di un progetto (S2-C8-II-005; tabella 8, riga 8, paragrafo 7)
6. [giallo] – Fotoritocco e scontorno (S2-C8-II-006; tabella 8, riga 8, paragrafo 8)
7. [giallo] – Montaggio video (S2-C8-II-007; tabella 8, riga 8, paragrafo 9)
8. [giallo] – Presentazione tecnica di un progetto (S2-C8-II-008; tabella 8, riga 8, paragrafo 10)
9. [giallo] Sicurezza informatica: phishing, deepfake, profilazione sui social, privacy (S2-C8-II-009; tabella 8, riga 8, paragrafo 11)
10. [nessuna] – Phishing e ingegneria sociale (S2-C8-II-010; tabella 8, riga 8, paragrafo 12)
11. [giallo] – Deepfake (S2-C8-II-011; tabella 8, riga 8, paragrafo 13)
12. [giallo] – Algoritmi di profilazione dei social (S2-C8-II-012; tabella 8, riga 8, paragrafo 14)
13. [giallo] – Privacy (S2-C8-II-013; tabella 8, riga 8, paragrafo 15)

**Competenza 12.** Definire e pianificare fasi delle operazioni da compiere, nel rispetto della normativa su…

1. [nessuna] Controllo di versione e metodologia Agile: Manifesto, backlog, Pull Request, versionamento, changelog (S2-C12-II-001; tabella 13, riga 6, paragrafo 3)
2. [nessuna] – Manifesto Agile e principi (S2-C12-II-002; tabella 13, riga 6, paragrafo 4)
3. [nessuna] – Product backlog con stima a punti (S2-C12-II-003; tabella 13, riga 6, paragrafo 5)
4. [nessuna] – Pull Request: struttura e revisione (S2-C12-II-004; tabella 13, riga 6, paragrafo 6)
5. [nessuna] – Versionamento, changelog e grafo dei commit (S2-C12-II-005; tabella 13, riga 6, paragrafo 7)
6. [nessuna] – Verifica di fine modulo (S2-C12-II-006; tabella 13, riga 6, paragrafo 8)
7. [giallo] Lavoro in un team di sviluppo e profili professionali ICT (S2-C12-II-007; tabella 13, riga 6, paragrafo 9)
8. [giallo] – Ruoli in un team di sviluppo (S2-C12-II-008; tabella 13, riga 6, paragrafo 10)
9. [giallo] – Profili professionali ICT (S2-C12-II-009; tabella 13, riga 6, paragrafo 11)

**Competenza 13.** Approntare, monitorare e curare la manutenzione ordinaria di strumenti, utensili, attrezz…

1. [giallo] Assemblaggio, riparazione e manutenzione del PC: diagnosi dei guasti, sostituzione dei componenti, scheda di intervento (S2-C13-II-001; tabella 14, riga 6, paragrafo 3)
2. [giallo] – Assemblaggio e smontaggio di un PC (S2-C13-II-002; tabella 14, riga 6, paragrafo 4)
3. [giallo] – Diagnosi dei guasti hardware e software (S2-C13-II-003; tabella 14, riga 6, paragrafo 5)
4. [giallo] – Sostituzione e aggiornamento dei componenti (S2-C13-II-004; tabella 14, riga 6, paragrafo 6)
5. [giallo] – Scheda di intervento e preventivo per il cliente (S2-C13-II-005; tabella 14, riga 6, paragrafo 7)
6. [giallo] – Individuazione e correzione degli errori nei programmi (debug) (S2-C13-II-006; tabella 14, riga 6, paragrafo 8)

**Competenza 14.** Operare in sicurezza e nel rispetto delle norme di igiene e di salvaguardia ambientale, i…

1. [giallo] Sicurezza sul lavoro: le 16 lezioni del corso ufficiale (S2-C14-II-001; tabella 15, riga 6, paragrafo 3)
2. [nessuna] – 1ª ora: concetti di rischio e danno (S2-C14-II-002; tabella 15, riga 6, paragrafo 4)
3. [nessuna] – 2ª ora: prevenzione e protezione (S2-C14-II-003; tabella 15, riga 6, paragrafo 5)
4. [giallo] – 3ª ora: organizzazione della prevenzione aziendale (S2-C14-II-004; tabella 15, riga 6, paragrafo 6)
5. [giallo] – 4ª ora: organi di vigilanza, controllo e assistenza (S2-C14-II-005; tabella 15, riga 6, paragrafo 7)
6. [giallo] – 5ª ora: rischio infortuni (S2-C14-II-006; tabella 15, riga 6, paragrafo 8)
7. [giallo] – 6ª ora: rischi meccanici ed elettrici generali (S2-C14-II-007; tabella 15, riga 6, paragrafo 9)
8. [giallo] – 7ª ora: macchine e attrezzature (S2-C14-II-008; tabella 15, riga 6, paragrafo 10)
9. [giallo] – 8ª ora: cadute dall'alto, esplosione, rischi chimici, nebbie, oli, fumi, vapori, polveri (S2-C14-II-009; tabella 15, riga 6, paragrafo 11)
10. [giallo] – 9ª ora: rischi cancerogeni e biologici (S2-C14-II-010; tabella 15, riga 6, paragrafo 12)
11. [giallo] – 10ª ora: radiazioni e rischi fisici, rumore, vibrazioni (S2-C14-II-011; tabella 15, riga 6, paragrafo 13)
12. [giallo] – 11ª ora: microclima, illuminazione, videoterminali (S2-C14-II-012; tabella 15, riga 6, paragrafo 14)
13. [giallo] – 12ª ora: DPI, organizzazione e ambiente di lavoro, stress lavoro-correlato (S2-C14-II-013; tabella 15, riga 6, paragrafo 15)
14. [giallo] – 13ª ora: movimentazione manuale dei carichi e delle merci (S2-C14-II-014; tabella 15, riga 6, paragrafo 16)
15. [giallo] – 14ª ora: segnaletica ed emergenza (S2-C14-II-015; tabella 15, riga 6, paragrafo 17)
16. [giallo] – 15ª ora: rischio incendi, procedure di esodo, procedure di sicurezza (S2-C14-II-016; tabella 15, riga 6, paragrafo 18)
17. [giallo] – 16ª ora: primo soccorso, incendi e infortuni mancati (S2-C14-II-017; tabella 15, riga 6, paragrafo 19)

**Competenza 15.** Installare, configurare e utilizzare supporti informatici hardware e software tipici dell…

1. [nessuna] Programmazione in Lazarus: strutture di selezione if/then/else e selezioni annidate (S2-C15-II-001; tabella 16, riga 6, paragrafo 3)
2. [nessuna] – Struttura di selezione if/then/else (S2-C15-II-002; tabella 16, riga 6, paragrafo 4)
3. [nessuna] – Selezioni annidate e indentazione del codice (S2-C15-II-003; tabella 16, riga 6, paragrafo 5)
4. [nessuna] – Applicazioni di conversione: mph e km/h, °C e °F (S2-C15-II-004; tabella 16, riga 6, paragrafo 6)
5. [nessuna] – Esercitazioni: Indovina il numero, Cassa del cinema (S2-C15-II-005; tabella 16, riga 6, paragrafo 7)
6. [giallo] Sviluppo di videogiochi con Godot Engine: scene, nodi, segnali, GDScript, game loop (S2-C15-II-006; tabella 16, riga 6, paragrafo 8)
7. [giallo] – Scene, nodi e segnali (S2-C15-II-007; tabella 16, riga 6, paragrafo 9)
8. [giallo] – GDScript: variabili e funzioni (S2-C15-II-008; tabella 16, riga 6, paragrafo 10)
9. [giallo] – Game loop: _process(delta) (S2-C15-II-009; tabella 16, riga 6, paragrafo 11)
10. [giallo] – Ramo di sviluppo della classe e rilascio delle versioni (S2-C15-II-010; tabella 16, riga 6, paragrafo 12)
11. [giallo] Programmazione in Lazarus: componenti avanzati, cicli, array e stringhe (S2-C15-II-011; tabella 16, riga 6, paragrafo 13)
12. [giallo] – RadioButton, ComboBox, PageControl (S2-C15-II-012; tabella 16, riga 6, paragrafo 14)
13. [giallo] – Cicli for e while (S2-C15-II-013; tabella 16, riga 6, paragrafo 15)
14. [giallo] – Array e stringhe (S2-C15-II-014; tabella 16, riga 6, paragrafo 16)
15. [giallo] – Progetto MasterMind (S2-C15-II-015; tabella 16, riga 6, paragrafo 17)
16. [giallo] Sistema operativo: installazione, configurazione, utenti e risorse condivise (S2-C15-II-016; tabella 16, riga 6, paragrafo 18)
17. [giallo] – Installazione del sistema operativo (S2-C15-II-017; tabella 16, riga 6, paragrafo 19)
18. [giallo] – Configurazione di utenti, servizi e risorse condivise (S2-C15-II-018; tabella 16, riga 6, paragrafo 20)
19. [giallo] Applicazione di e-commerce: sito, archivio prodotti, gestione degli ordini (S2-C15-II-019; tabella 16, riga 6, paragrafo 21)
20. [giallo] – Pagine web del negozio (S2-C15-II-020; tabella 16, riga 6, paragrafo 22)
21. [giallo] – Archivio dei prodotti (S2-C15-II-021; tabella 16, riga 6, paragrafo 23)
22. [giallo] – Gestione degli ordini via e-mail (S2-C15-II-022; tabella 16, riga 6, paragrafo 24)
23. [giallo] Foglio di calcolo: formule, formattazione condizionale, grafici, preventivi (S2-C15-II-023; tabella 16, riga 6, paragrafo 25)
24. [giallo] – Formule e formattazione condizionale (S2-C15-II-024; tabella 16, riga 6, paragrafo 26)
25. [giallo] – Grafici (S2-C15-II-025; tabella 16, riga 6, paragrafo 27)
26. [giallo] – Preventivo (S2-C15-II-026; tabella 16, riga 6, paragrafo 28)

**Competenza 16.** Eseguire la manutenzione ordinaria e straordinaria di sistemi, reti, dispositivi e termin…

1. [giallo] Reti di calcolatori: indirizzamento IP, MAC, DHCP, DNS, gateway; simulazione con Cisco Packet Tracer (S2-C16-II-001; tabella 17, riga 6, paragrafo 3)
2. [giallo] – Indirizzo IP, indirizzo MAC, gateway (S2-C16-II-002; tabella 17, riga 6, paragrafo 4)
3. [giallo] – Servizi DHCP e DNS (S2-C16-II-003; tabella 17, riga 6, paragrafo 5)
4. [giallo] – Simulazione di una rete con Packet Tracer (S2-C16-II-004; tabella 17, riga 6, paragrafo 6)
5. [giallo] Assemblaggio, riparazione e manutenzione del PC: diagnosi dei guasti, sostituzione dei componenti, scheda di intervento (S2-C16-II-005; tabella 17, riga 6, paragrafo 7)
6. [giallo] – Assemblaggio e smontaggio di un PC (S2-C16-II-006; tabella 17, riga 6, paragrafo 8)
7. [giallo] – Diagnosi dei guasti hardware e software (S2-C16-II-007; tabella 17, riga 6, paragrafo 9)
8. [giallo] – Sostituzione e aggiornamento dei componenti (S2-C16-II-008; tabella 17, riga 6, paragrafo 10)
9. [giallo] – Scheda di intervento e preventivo per il cliente (S2-C16-II-009; tabella 17, riga 6, paragrafo 11)
10. [giallo] – Individuazione e correzione degli errori nei programmi (debug) (S2-C16-II-010; tabella 17, riga 6, paragrafo 12)

**Competenza 17.** Effettuare l’elaborazione, manutenzione e trasmissione di dati gestiti da archivi digitali

1. [giallo] Programmazione in Lazarus: componenti avanzati, cicli, array e stringhe (S2-C17-II-001; tabella 18, riga 6, paragrafo 3)
2. [giallo] – RadioButton, ComboBox, PageControl (S2-C17-II-002; tabella 18, riga 6, paragrafo 4)
3. [giallo] – Cicli for e while (S2-C17-II-003; tabella 18, riga 6, paragrafo 5)
4. [giallo] – Array e stringhe (S2-C17-II-004; tabella 18, riga 6, paragrafo 6)
5. [giallo] – Progetto MasterMind (S2-C17-II-005; tabella 18, riga 6, paragrafo 7)
6. [giallo] Applicazione di e-commerce: sito, archivio prodotti, gestione degli ordini (S2-C17-II-006; tabella 18, riga 6, paragrafo 8)
7. [giallo] – Pagine web del negozio (S2-C17-II-007; tabella 18, riga 6, paragrafo 9)
8. [giallo] – Archivio dei prodotti (S2-C17-II-008; tabella 18, riga 6, paragrafo 10)
9. [giallo] – Gestione degli ordini via e-mail (S2-C17-II-009; tabella 18, riga 6, paragrafo 11)
10. [giallo] Foglio di calcolo: formule, formattazione condizionale, grafici, preventivi (S2-C17-II-010; tabella 18, riga 6, paragrafo 12)
11. [giallo] – Formule e formattazione condizionale (S2-C17-II-011; tabella 18, riga 6, paragrafo 13)
12. [giallo] – Grafici (S2-C17-II-012; tabella 18, riga 6, paragrafo 14)
13. [giallo] – Preventivo (S2-C17-II-013; tabella 18, riga 6, paragrafo 15)

### 3INF, 2024/25, annualità I (file S3)

**Competenza 12.** Definire e pianificare fasi delle operazioni da compiere, nel rispetto della normativa su…

31. [verde] Presentazione corso (S3-C12-I-031; tabella 13, riga 5, paragrafo 42)
32. [verde] Creazione Area Logica (S3-C12-I-032; tabella 13, riga 5, paragrafo 43)
33. [verde] Norme comuni (S3-C12-I-033; tabella 13, riga 5, paragrafo 44)
34. [verde] Inizializzazione Log book, regole e regolamento. (S3-C12-I-034; tabella 13, riga 5, paragrafo 45)
35. [verde] "Cosa faremo quest'anno. (S3-C12-I-035; tabella 13, riga 5, paragrafo 46)
36. [verde] Memorie di massa e RAM in biblioteca JOBS" (S3-C12-I-036; tabella 13, riga 5, paragrafo 47)
37. [verde] Interrogazione su video di Jobs (S3-C12-I-037; tabella 13, riga 5, paragrafo 48)
38. [verde] Introduzione Glossario informatico (S3-C12-I-038; tabella 13, riga 5, paragrafo 49)
39. [verde] Intervento Policy Fumo (S3-C12-I-039; tabella 13, riga 5, paragrafo 50)
40. [verde] Interrogazione Steve Jobs (S3-C12-I-040; tabella 13, riga 5, paragrafo 51)
41. [verde] INTERVENTO SUL BULLISMO DA PARTE DELLA REFERENTE MAZZOLA (S3-C12-I-041; tabella 13, riga 5, paragrafo 52)
42. [verde] The Great Hack (S3-C12-I-042; tabella 13, riga 5, paragrafo 53)
43. [verde] NVIDIA analisi azienda (S3-C12-I-043; tabella 13, riga 5, paragrafo 54)
44. [verde] Computer Graphic (S3-C12-I-044; tabella 13, riga 5, paragrafo 55)
45. [verde] Supplenza, visione del film The Imitation game (S3-C12-I-045; tabella 13, riga 5, paragrafo 56)
46. [verde] Creazione Glossario (S3-C12-I-046; tabella 13, riga 5, paragrafo 57)
47. [verde] Curriculum Vitae (S3-C12-I-047; tabella 13, riga 5, paragrafo 58)
48. [verde] RAE brainstorm (S3-C12-I-048; tabella 13, riga 5, paragrafo 59)
49. [verde] Monitor LCD (S3-C12-I-049; tabella 13, riga 5, paragrafo 60)
50. [verde] Progetto RAE (S3-C12-I-050; tabella 13, riga 5, paragrafo 61)

### 3INF, 2025/26, annualità II (file S3)

**Competenza 8.** Utilizzare le tecnologie informatiche per la comunicazione e la ricezione di informazioni

1. [verde] L’ambiente Windows (S3-C8-II-001; tabella 8, riga 8, paragrafo 4)
2. [verde] Creazioni di applicazioni con Lazarus (S3-C8-II-002; tabella 8, riga 8, paragrafo 5)
3. [verde] Programmazione e Sviluppo Software Lazarus;  funzioni, progetto, tipi di file, (S3-C8-II-003; tabella 8, riga 8, paragrafo 7)
4. [verde] Esercizi: Master Mind e Slide Show (S3-C8-II-004; tabella 8, riga 8, paragrafo 9)
5. [verde] Componenti UI Lazarus: RadioButton RadioGroup CheckGroup ComboBox PageControl (S3-C8-II-005; tabella 8, riga 8, paragrafo 10)
6. [verde] Logica e Algoritmi generazione numeri casuali random risolutore prodotti notevoli (S3-C8-II-006; tabella 8, riga 8, paragrafo 12)
7. [verde] Gestione dati stringhe array di caratteri variabili intere numeri (S3-C8-II-007; tabella 8, riga 8, paragrafo 14)
8. [verde] Confronto ambienti Delphi vs Lazarus Rad Studio 12 (S3-C8-II-008; tabella 8, riga 8, paragrafo 16)
9. [verde] Conversione coordinate polari e rettangolari con Lazarus Software App Web Legacy Cookie e Project Management Check Code stringa e Informatica Path Lazarus calcolatrice somme e moltiplicazioni (S3-C8-II-009; tabella 8, riga 8, paragrafo 17)
10. [verde] Il mondo del lavoro: configurare, assemblare e riparare (S3-C8-II-010; tabella 8, riga 8, paragrafo 19)
11. [verde] Hardware e Architettura Assemblaggio e componenti del PC inclusi modelli economici Configurazione PC e interrogazione stampante Dischi RAID e partizione Internet hardware e software Switch di rete Bus e cicli di clock Analogia Biblioteca PC (S3-C8-II-011; tabella 8, riga 8, paragrafo 21)
12. [verde] Scheda di intervento e fatturazione (S3-C8-II-012; tabella 8, riga 8, paragrafo 23)

**Competenza 12.** Definire e pianificare fasi delle operazioni da compiere, nel rispetto della normativa su…

1. [verde] Il mondo del lavoro: configurare, assemblare e riparare (S3-C12-II-001; tabella 13, riga 6, paragrafo 6)
2. [verde] Scheda di intervento e fatturazione (S3-C12-II-002; tabella 13, riga 6, paragrafo 7)
3. [verde] Rapporto col cliente (S3-C12-II-003; tabella 13, riga 6, paragrafo 8)
4. [verde] Cittadinanza Digitale e Web Gestione contenuti Ban Spam UK Apple Fake news e pubblicità sul Web (S3-C12-II-004; tabella 13, riga 6, paragrafo 11)
5. [verde] Google Sites Moduli (S3-C12-II-005; tabella 13, riga 6, paragrafo 12)
6. [verde] Documents e Classroom (S3-C12-II-006; tabella 13, riga 6, paragrafo 13)
7. [verde] Mobilità e informatica (S3-C12-II-007; tabella 13, riga 6, paragrafo 14)
8. [verde] Algoritmo CRC su mail e codice fiscale Edit e caption su immagini Simulazione ufficio acquisti per acquisto stampante Simulazione moderatore per BAN e BOT sui social Cisco PT YouTube (S3-C12-II-008; tabella 13, riga 6, paragrafo 15)
9. [verde] Cartografia e Grafica Rappresentazione della terra e algoritmi Coordinate Google Windows e vari portali Misure e algoritmi dei continenti Grafica 2D e 3D Creazione personale computer graphic Map Earth misure sulla terra La terra non è piatta algoritmi (S3-C12-II-009; tabella 13, riga 6, paragrafo 17)

**Competenza 13.** Approntare, monitorare e curare la manutenzione ordinaria di strumenti, utensili, attrezz…

1. [verde] Configurare, assemblare e riparare (S3-C13-II-001; tabella 14, riga 6, paragrafo 4)
2. [verde] Scheda di intervento e fatturazione (S3-C13-II-002; tabella 14, riga 6, paragrafo 5)
3. [verde] Attività Didattiche e Orientamento Accoglienza presentazione classe e programma secondo anno Regolamento laboratorio e conoscenza classe Ripasso correzione verifiche e preparazione PanQuiz informatica e lavori di gruppo tavola rotonda (S3-C13-II-003; tabella 14, riga 6, paragrafo 7)
4. [verde] Visione film Yesterday Alien (S3-C13-II-004; tabella 14, riga 6, paragrafo 9)
5. [verde] Robinson Marcatore e discorso di Steve Jobs Glossario di informatica e formattazione Bit e byte (S3-C13-II-005; tabella 14, riga 6, paragrafo 10)
6. [verde] Individuare malfunzionamenti su applicativi. Debug e risoluzioni problemi con Lazarus (S3-C13-II-006; tabella 14, riga 6, paragrafo 12)
7. [verde] Lazarus vs Delphi (S3-C13-II-007; tabella 14, riga 6, paragrafo 13)

**Competenza 14.** Operare in sicurezza e nel rispetto delle norme di igiene e di salvaguardia ambientale, i…

1. [verde] Concetti di rischio e danno (S3-C14-II-001; tabella 15, riga 6, paragrafo 5)
2. [verde] Prevenzione e protezione (S3-C14-II-002; tabella 15, riga 6, paragrafo 6)
3. [verde] Organizzazione della prevenzione aziendale (S3-C14-II-003; tabella 15, riga 6, paragrafo 7)
4. [verde] rischio-infortuni (S3-C14-II-004; tabella 15, riga 6, paragrafo 8)
5. [verde] Meccanici e elettrici generali (S3-C14-II-005; tabella 15, riga 6, paragrafo 9)
6. [verde] Macchine attrezzature (S3-C14-II-006; tabella 15, riga 6, paragrafo 10)
7. [verde] Etichettatura rischi biologici e nucleari (S3-C14-II-007; tabella 15, riga 6, paragrafo 11)
8. [verde] Rischi fisici vibrazioni rumore e radiazioni (S3-C14-II-008; tabella 15, riga 6, paragrafo 12)
9. [verde] Microclima illuminazione videoterminali (S3-C14-II-009; tabella 15, riga 6, paragrafo 13)
10. [verde] dpi (S3-C14-II-010; tabella 15, riga 6, paragrafo 14)
11. [verde] organizzazione del lavoro (S3-C14-II-011; tabella 15, riga 6, paragrafo 15)
12. [verde] ambiente di lavoro (S3-C14-II-012; tabella 15, riga 6, paragrafo 16)
13. [verde] stress da lavoro correlato (S3-C14-II-013; tabella 15, riga 6, paragrafo 17)
14. [verde] Movimentazione manuali carichi (S3-C14-II-014; tabella 15, riga 6, paragrafo 18)
15. [verde] Movimentazione merci (S3-C14-II-015; tabella 15, riga 6, paragrafo 19)
16. [verde] Segnaletica e emergenza (S3-C14-II-016; tabella 15, riga 6, paragrafo 20)
17. [verde] rischio incendi e procedure di esodo (S3-C14-II-017; tabella 15, riga 6, paragrafo 21)
18. [verde] procedure di sicurezza in base al profilo di rischio (S3-C14-II-018; tabella 15, riga 6, paragrafo 22)
19. [verde] Rischio procedure organizzative primo soccorso (S3-C14-II-019; tabella 15, riga 6, paragrafo 23)
20. [verde] incendi e infortuni mancati (S3-C14-II-020; tabella 15, riga 6, paragrafo 24)
21. [verde] rischio agricoltura (S3-C14-II-021; tabella 15, riga 6, paragrafo 25)

**Competenza 15.** Installare, configurare e utilizzare supporti informatici hardware e software tipici dell…

1. [verde] Windows (S3-C15-II-001; tabella 16, riga 6, paragrafo 5)
2. [verde] Creazioni di applicazioni semplici con Lazarus (S3-C15-II-002; tabella 16, riga 6, paragrafo 6)
3. [verde] Il mondo del lavoro: configurare, assemblare e riparare (S3-C15-II-003; tabella 16, riga 6, paragrafo 7)
4. [verde] Prove di alcuni Software disponibili in rete (S3-C15-II-004; tabella 16, riga 6, paragrafo 8)

**Competenza 16.** Eseguire la manutenzione ordinaria e straordinaria di sistemi, reti, dispositivi e termin…

1. [verde] Reti Hardware e software (S3-C16-II-001; tabella 17, riga 6, paragrafo 5)
2. [verde] Assemblare e riparare un PC (S3-C16-II-002; tabella 17, riga 6, paragrafo 6)

### 3INF, 2026/27, annualità III (file S3)

**Competenza 8.** Utilizzare le tecnologie informatiche per la comunicazione e la ricezione di informazioni

1. [giallo] Sicurezza informatica e privacy: dati personali, diritto d'autore, licenze (S3-C8-III-001; tabella 8, riga 9, paragrafo 3)
2. [giallo] – Dati personali e GDPR (S3-C8-III-002; tabella 8, riga 9, paragrafo 4)
3. [giallo] – Diritto d'autore e licenze dei contenuti (S3-C8-III-003; tabella 8, riga 9, paragrafo 5)
4. [giallo] – Rispetto del lavoro altrui nel progetto condiviso (S3-C8-III-004; tabella 8, riga 9, paragrafo 6)
5. [giallo] Esposizione regole di laboratorio. Presentazione corso. (S3-C8-III-005; tabella 8, riga 9, paragrafo 8)
6. [giallo] Utilizzo dell’area logica studenti, sincronizzazione e gestione degli account su diversi dispositivi (PC, smartphone). (S3-C8-III-006; tabella 8, riga 9, paragrafo 9)
7. [giallo] Introduzione al SO Windows 10/11: il desktop, le finestre, la gestione di file e cartelle. (S3-C8-III-007; tabella 8, riga 9, paragrafo 10)
8. [giallo] Creazione aggiornamento CV formato Europass. (S3-C8-III-008; tabella 8, riga 9, paragrafo 11)
9. [giallo] I motori di ricerca: principi di funzionamento dei motori di ricerca, tecniche di ricerca avanzata: operatori booleani e filtri, valutazione dell’affidabilità delle fonti: criteri e strumenti, motori di ricerca specializzati. (S3-C8-III-009; tabella 8, riga 9, paragrafo 12)
10. [giallo] Redazione del Portfolio e relazione finale del tirocinio. (S3-C8-III-010; tabella 8, riga 9, paragrafo 13)
11. [giallo] Google Sites: pianificazione del contenuto, layout e personalizzazione, creazione delle pagine, aggiunta di contenuti multimediali, pubblicazione, manutenzione, ecc. (S3-C8-III-011; tabella 8, riga 9, paragrafo 14)
12. [giallo] Elementi di Sicurezza Informatica (Cybersicurezza o Cybersecurity): principi di sicurezza informatica, tecniche di protezione e prevenzione (antivirus, firewall, backup), esempi pratici e casi di studio. (S3-C8-III-012; tabella 8, riga 9, paragrafo 15)
13. [giallo] Invio mail formali / informali con riferimento al destinatario, all’oggetto e al corpo del testo della mail. (S3-C8-III-013; tabella 8, riga 9, paragrafo 16)
14. [giallo] Introduzione al SO Windows 10/11: il desktop, le finestre, la gestione di file e cartelle. (S3-C8-III-014; tabella 8, riga 9, paragrafo 17)
15. [giallo] Google Drive e l’organizzazione del materiale didattico in cartelle e sottocartelle. (S3-C8-III-015; tabella 8, riga 9, paragrafo 18)
16. [giallo] Canva: guida all’utilizzo di Canva, per elaborare immagini, locandine, loghi, ritaglio immagini, utilizzo elementi, modelli, rimozione sfondo. (S3-C8-III-016; tabella 8, riga 9, paragrafo 19)

**Competenza 12.** Definire e pianificare fasi delle operazioni da compiere, nel rispetto della normativa su…

1. [nessuna] Sviluppo collaborativo: fork, branch, Pull Request, merge, release; metodologia Agile e Scrum (S3-C12-III-001; tabella 13, riga 7, paragrafo 3)
2. [nessuna] – Fork e branch (S3-C12-III-002; tabella 13, riga 7, paragrafo 4)
3. [nessuna] – Pull Request, merge e risoluzione dei conflitti (S3-C12-III-003; tabella 13, riga 7, paragrafo 5)
4. [nessuna] – Release e changelog (S3-C12-III-004; tabella 13, riga 7, paragrafo 6)
5. [nessuna] – Backlog, sprint, review e retrospettiva (S3-C12-III-005; tabella 13, riga 7, paragrafo 7)
6. [nessuna] – Verifica e recupero (S3-C12-III-006; tabella 13, riga 7, paragrafo 8)
7. [giallo] Documentazione tecnica: manuale utente, relazione tecnica, note di rilascio, presentazione del progetto (S3-C12-III-007; tabella 13, riga 7, paragrafo 9)
8. [giallo] – Manuale utente (S3-C12-III-008; tabella 13, riga 7, paragrafo 10)
9. [giallo] – Relazione tecnica (S3-C12-III-009; tabella 13, riga 7, paragrafo 11)
10. [giallo] – Changelog e note di rilascio (S3-C12-III-010; tabella 13, riga 7, paragrafo 12)
11. [giallo] – Presentazione del progetto (S3-C12-III-011; tabella 13, riga 7, paragrafo 13)
12. [giallo] Esame di qualifica: prova tecnica e presentazione del proprio lavoro (S3-C12-III-012; tabella 13, riga 7, paragrafo 14)
13. [giallo] – Prova di qualifica (S3-C12-III-013; tabella 13, riga 7, paragrafo 15)
14. [giallo] – Presentazione tecnica del progetto (S3-C12-III-014; tabella 13, riga 7, paragrafo 16)
15. [giallo] – Colloquio tecnico con un'azienda (S3-C12-III-015; tabella 13, riga 7, paragrafo 17)

**Competenza 13.** Approntare, monitorare e curare la manutenzione ordinaria di strumenti, utensili, attrezz…

1. [giallo] Sviluppo di videogiochi con Godot Engine: GDScript, game loop, collisioni, dati in JSON (S3-C13-III-001; tabella 14, riga 7, paragrafo 3)
2. [giallo] – Migrazione del progetto da HTML a Godot (S3-C13-III-002; tabella 14, riga 7, paragrafo 4)
3. [giallo] – GDScript e game loop (S3-C13-III-003; tabella 14, riga 7, paragrafo 5)
4. [giallo] – Collisioni, aree e punteggio (S3-C13-III-004; tabella 14, riga 7, paragrafo 6)
5. [giallo] – Dati di configurazione in JSON (S3-C13-III-005; tabella 14, riga 7, paragrafo 7)

**Competenza 14.** Operare in sicurezza e nel rispetto delle norme di igiene e di salvaguardia ambientale, i…

1. [giallo] Sicurezza in laboratorio: postazione al videoterminale, protezione dei dati e degli account (S3-C14-III-001; tabella 15, riga 7, paragrafo 3)
2. [giallo] – Ergonomia della postazione al videoterminale (S3-C14-III-002; tabella 15, riga 7, paragrafo 4)
3. [giallo] – Protezione dei dati e degli account (S3-C14-III-003; tabella 15, riga 7, paragrafo 5)

**Competenza 15.** Installare, configurare e utilizzare supporti informatici hardware e software tipici dell…

1. [giallo] Sviluppo web: HTML5, CSS3, pubblicazione su GitHub Pages, portfolio delle competenze (S3-C15-III-001; tabella 16, riga 7, paragrafo 3)
2. [nessuna] – Struttura della pagina in HTML5 (S3-C15-III-002; tabella 16, riga 7, paragrafo 4)
3. [nessuna] – Fogli di stile CSS3 (S3-C15-III-003; tabella 16, riga 7, paragrafo 5)
4. [nessuna] – Pubblicazione su GitHub Pages (S3-C15-III-004; tabella 16, riga 7, paragrafo 6)
5. [nessuna] – Commit e cronologia delle modifiche (S3-C15-III-005; tabella 16, riga 7, paragrafo 7)
6. [nessuna] – Navigazione multipagina e menu (S3-C15-III-006; tabella 16, riga 7, paragrafo 8)
7. [giallo] – Portfolio delle competenze (S3-C15-III-007; tabella 16, riga 7, paragrafo 9)
8. [giallo] Sviluppo di videogiochi con Godot Engine: GDScript, game loop, collisioni, dati in JSON (S3-C15-III-008; tabella 16, riga 7, paragrafo 10)
9. [giallo] – Migrazione del progetto da HTML a Godot (S3-C15-III-009; tabella 16, riga 7, paragrafo 11)
10. [giallo] – GDScript e game loop (S3-C15-III-010; tabella 16, riga 7, paragrafo 12)
11. [giallo] – Collisioni, aree e punteggio (S3-C15-III-011; tabella 16, riga 7, paragrafo 13)
12. [giallo] – Dati di configurazione in JSON (S3-C15-III-012; tabella 16, riga 7, paragrafo 14)
13. [giallo] Comunicazione digitale per il cliente: contenuti web e sito su GitHub Pages (S3-C15-III-013; tabella 16, riga 7, paragrafo 15)
14. [giallo] – Contenuti per il web (S3-C15-III-014; tabella 16, riga 7, paragrafo 16)
15. [giallo] – Sito per un cliente su GitHub Pages (S3-C15-III-015; tabella 16, riga 7, paragrafo 17)

**Competenza 16.** Eseguire la manutenzione ordinaria e straordinaria di sistemi, reti, dispositivi e termin…

1. [giallo] Reti locali: cablaggio RJ45, indirizzamento IP, simulazione con Cisco Packet Tracer (S3-C16-III-001; tabella 17, riga 7, paragrafo 3)
2. [giallo] – Cavo RJ45, standard T568B (S3-C16-III-002; tabella 17, riga 7, paragrafo 4)
3. [giallo] – Realizzazione e collaudo di una LAN con il ping (S3-C16-III-003; tabella 17, riga 7, paragrafo 5)
4. [giallo] – Indirizzamento IP (S3-C16-III-004; tabella 17, riga 7, paragrafo 6)
5. [giallo] – Simulazione con Packet Tracer (S3-C16-III-005; tabella 17, riga 7, paragrafo 7)

**Competenza 17.** Effettuare l’elaborazione, manutenzione e trasmissione di dati gestiti da archivi digitali

1. [giallo] Basi di dati: modello relazionale, tabelle, linguaggio SQL, analisi dei dati (S3-C17-III-001; tabella 18, riga 7, paragrafo 3)
2. [giallo] – Concetto di database (S3-C17-III-002; tabella 18, riga 7, paragrafo 4)
3. [giallo] – Tabelle, campi e chiavi (S3-C17-III-003; tabella 18, riga 7, paragrafo 5)
4. [giallo] – Interrogazioni SQL (S3-C17-III-004; tabella 18, riga 7, paragrafo 6)
5. [giallo] – Raccolta e analisi dei dati (S3-C17-III-005; tabella 18, riga 7, paragrafo 7)

### 4TI, 2024/25, annualità II (file D3)

**Competenza 12.** Definire e pianificare fasi delle operazioni da compiere, nel rispetto della normativa su…

28. [nessuna] Analogico Digitale (D3-C12-II-028; tabella 13, riga 6, paragrafo 42)
29. [nessuna] arduino display (D3-C12-II-029; tabella 13, riga 6, paragrafo 43)
30. [nessuna] arduino sensori: rilevatore di gas (D3-C12-II-030; tabella 13, riga 6, paragrafo 44)
31. [nessuna] Bullismo (D3-C12-II-031; tabella 13, riga 6, paragrafo 45)
32. [nessuna] Censimento competenze (D3-C12-II-032; tabella 13, riga 6, paragrafo 46)
33. [nessuna] "Cerca, Definisci e informati... (D3-C12-II-033; tabella 13, riga 6, paragrafo 47)
34. [nessuna] Compito assegnato su Classroom" (D3-C12-II-034; tabella 13, riga 6, paragrafo 48)
35. [nessuna] Compiti estivi - Glossario (D3-C12-II-035; tabella 13, riga 6, paragrafo 49)
36. [nessuna] Computer graphics Death, Love, Robot (D3-C12-II-036; tabella 13, riga 6, paragrafo 50)
37. [nessuna] Creazione guida HOW-TO (D3-C12-II-037; tabella 13, riga 6, paragrafo 51)
38. [nessuna] Creazione indice programma svolto (D3-C12-II-038; tabella 13, riga 6, paragrafo 52)
39. [nessuna] Excel (D3-C12-II-039; tabella 13, riga 6, paragrafo 53)
40. [nessuna] Film su Hacking (D3-C12-II-040; tabella 13, riga 6, paragrafo 54)
41. [nessuna] Finalizzazione lavoro NVIDIA (D3-C12-II-041; tabella 13, riga 6, paragrafo 55)
42. [nessuna] Genio ribelle (D3-C12-II-042; tabella 13, riga 6, paragrafo 56)
43. [nessuna] Glossario correzione e miglioramento (D3-C12-II-043; tabella 13, riga 6, paragrafo 57)
44. [nessuna] Hard Disk - meccanica e proble - recupero dati- chkdsk - Disk Recovery (D3-C12-II-044; tabella 13, riga 6, paragrafo 58)
45. [nessuna] https://scratch.mit.edu/ (D3-C12-II-045; tabella 13, riga 6, paragrafo 59)
46. [nessuna] Lavoro su auto a guida autonoma (D3-C12-II-046; tabella 13, riga 6, paragrafo 60)
47. [nessuna] Materiale bullismo (D3-C12-II-047; tabella 13, riga 6, paragrafo 61)
48. [nessuna] Organizzazione stage (D3-C12-II-048; tabella 13, riga 6, paragrafo 62)
49. [nessuna] Preparazione stage (D3-C12-II-049; tabella 13, riga 6, paragrafo 63)
50. [nessuna] Realizzazione materiale Bullismo (D3-C12-II-050; tabella 13, riga 6, paragrafo 64)
51. [nessuna] Resoconto Stage (D3-C12-II-051; tabella 13, riga 6, paragrafo 65)
52. [nessuna] Sistemi di numerazione (D3-C12-II-052; tabella 13, riga 6, paragrafo 66)
53. [nessuna] Spedizioni materiale informatico e costi. Amazon vs Temu (D3-C12-II-053; tabella 13, riga 6, paragrafo 67)
54. [nessuna] The Great Hack (D3-C12-II-054; tabella 13, riga 6, paragrafo 68)
55. [nessuna] Tinkercad (D3-C12-II-055; tabella 13, riga 6, paragrafo 69)
56. [nessuna] Tinkercad Blocchi (D3-C12-II-056; tabella 13, riga 6, paragrafo 70)
57. [nessuna] Tirocinio analisi aziende (D3-C12-II-057; tabella 13, riga 6, paragrafo 71)
58. [nessuna] Valutazione competenze personali (D3-C12-II-058; tabella 13, riga 6, paragrafo 72)
59. [nessuna] Video sui cookies (D3-C12-II-059; tabella 13, riga 6, paragrafo 73)
60. [nessuna] Lazarus/Object PAscal: Esempi di programmazione in ambiente visuale Windows (D3-C12-II-060; tabella 13, riga 6, paragrafo 74)

### 4TI, 2025/26, annualità III (file D3)

**Competenza 8.** Utilizzare le tecnologie informatiche per la comunicazione e la ricezione di informazioni

6. [nessuna] I Social (D3-C8-III-006; tabella 8, riga 9, paragrafo 14)
7. [nessuna] Privacy (D3-C8-III-007; tabella 8, riga 9, paragrafo 15)
8. [nessuna] Sicurezza (D3-C8-III-008; tabella 8, riga 9, paragrafo 16)
9. [nessuna] La comunicazione sul Web (D3-C8-III-009; tabella 8, riga 9, paragrafo 17)
10. [nessuna] Netiquette (D3-C8-III-010; tabella 8, riga 9, paragrafo 18)
11. [nessuna] Progetto finale (D3-C8-III-011; tabella 8, riga 9, paragrafo 20)
12. [nessuna] Suddivisione del progetto in parti (D3-C8-III-012; tabella 8, riga 9, paragrafo 21)
13. [nessuna] meccanica (D3-C8-III-013; tabella 8, riga 9, paragrafo 22)
14. [nessuna] elettronica (D3-C8-III-014; tabella 8, riga 9, paragrafo 23)
15. [nessuna] informatica/codice (D3-C8-III-015; tabella 8, riga 9, paragrafo 24)
16. [nessuna] Creazione tesina individuale (D3-C8-III-016; tabella 8, riga 9, paragrafo 25)
17. [nessuna] Introduzione Cisco Packet Tracer: esercitazione su semplici reti (D3-C8-III-017; tabella 8, riga 9, paragrafo 27)

**Competenza 12.** Definire e pianificare fasi delle operazioni da compiere, nel rispetto della normativa su…

1. [nessuna] Ideazione, pianificazione, realizzazione e presentazione di un progetto complesso (D3-C12-III-001; tabella 13, riga 7, paragrafo 5)
2. [nessuna] Ideazione del progetto, analisi difficoltà. Spike (D3-C12-III-002; tabella 13, riga 7, paragrafo 6)

**Competenza 13.** Approntare, monitorare e curare la manutenzione ordinaria di strumenti, utensili, attrezz…

1. [nessuna] Riparazione di PC (D3-C13-III-001; tabella 14, riga 7, paragrafo 4)
2. [nessuna] Ottenere un PC funzionante da alcuni non funzionanti (D3-C13-III-002; tabella 14, riga 7, paragrafo 5)

**Competenza 15.** Installare, configurare e utilizzare supporti informatici hardware e software tipici dell…

1. [nessuna] Tuning del PC (D3-C15-III-001; tabella 16, riga 7, paragrafo 5)
2. [nessuna] Programmazione con Lazarus (D3-C15-III-002; tabella 16, riga 7, paragrafo 6)

**Competenza 16.** Eseguire la manutenzione ordinaria e straordinaria di sistemi, reti, dispositivi e termin…

1. [nessuna] Protocolli di rete (D3-C16-III-001; tabella 17, riga 7, paragrafo 5)
2. [nessuna] TCP/IP porte (D3-C16-III-002; tabella 17, riga 7, paragrafo 6)

### 4TI, 2026/27, annualità IV (file S4)

**Competenza 13.** Elaborare prodotti di comunicazione che descrivono prodotti, servizi, componenti o applic…

1. [giallo] Progetto individuale: applicazione in Lazarus o architettura di rete, dall'analisi al rilascio, con controllo di versione (S4-C13-IV-001; tabella 12, riga 5, paragrafo 3)
2. [nessuna] – Analisi dei requisiti e scelta del progetto (S4-C13-IV-002; tabella 12, riga 5, paragrafo 4)
3. [giallo] – Sviluppo in Lazarus o progettazione della rete (S4-C13-IV-003; tabella 12, riga 5, paragrafo 5)
4. [giallo] – Controllo di versione con Git (S4-C13-IV-004; tabella 12, riga 5, paragrafo 6)
5. [giallo] – Collaudo e rilascio (S4-C13-IV-005; tabella 12, riga 5, paragrafo 7)
6. [giallo] Documentazione tecnica: relazione, manuale utente, presentazione; Git e NotebookLM (S4-C13-IV-006; tabella 12, riga 5, paragrafo 8)
7. [giallo] – Relazione tecnica (S4-C13-IV-007; tabella 12, riga 5, paragrafo 9)
8. [giallo] – Manuale utente (S4-C13-IV-008; tabella 12, riga 5, paragrafo 10)
9. [giallo] – Presentazione del progetto (S4-C13-IV-009; tabella 12, riga 5, paragrafo 11)
10. [nessuna] – Git e intelligenza artificiale con NotebookLM (S4-C13-IV-010; tabella 12, riga 5, paragrafo 12)
11. [nessuna] 1 (S4-C13-IV-011; tabella 12, riga 5, paragrafo 13)

**Competenza 14.** Curare gli interventi necessari pianificati per implementare la soluzione, tra cui l’inst…

1. [giallo] Progettazione di una rete in Cisco Packet Tracer: switch, router, VLAN, collaudo (si tiene se la classe ci arriva) (S4-C14-IV-001; tabella 13, riga 5, paragrafo 2)
2. [giallo] – Progetto logico della rete (S4-C14-IV-002; tabella 13, riga 5, paragrafo 3)
3. [giallo] – Configurazione di switch, router e VLAN (S4-C14-IV-003; tabella 13, riga 5, paragrafo 4)
4. [giallo] – Collaudo con il ping e documentazione (S4-C14-IV-004; tabella 13, riga 5, paragrafo 5)
5. [giallo] Progetto individuale: applicazione in Lazarus o architettura di rete, dall'analisi al rilascio, con controllo di versione (S4-C14-IV-005; tabella 13, riga 5, paragrafo 6)
6. [nessuna] – Analisi dei requisiti e scelta del progetto (S4-C14-IV-006; tabella 13, riga 5, paragrafo 7)
7. [giallo] – Sviluppo in Lazarus o progettazione della rete (S4-C14-IV-007; tabella 13, riga 5, paragrafo 8)
8. [giallo] – Controllo di versione con Git (S4-C14-IV-008; tabella 13, riga 5, paragrafo 9)
9. [giallo] – Collaudo e rilascio (S4-C14-IV-009; tabella 13, riga 5, paragrafo 10)

**Competenza 15.** Collaborare all’implementazione delle politiche della sicurezza dell’informazione, contro…

1. [giallo] Sicurezza dell'informazione: firewall, segmentazione, autenticazione, backup, phishing, intrusioni (S4-C15-IV-001; tabella 14, riga 5, paragrafo 3)
2. [giallo] – Firewall e segmentazione della rete (S4-C15-IV-002; tabella 14, riga 5, paragrafo 4)
3. [giallo] – Autenticazione, password e backup (S4-C15-IV-003; tabella 14, riga 5, paragrafo 5)
4. [giallo] – Phishing e intrusioni: rilevamento e contromisure (S4-C15-IV-004; tabella 14, riga 5, paragrafo 6)
5. [giallo] Etica professionale: protezione dei dati, normativa, intelligenza artificiale nel lavoro (S4-C15-IV-005; tabella 14, riga 5, paragrafo 8)
6. [giallo] – Protezione dei dati e GDPR (S4-C15-IV-006; tabella 14, riga 5, paragrafo 9)
7. [giallo] – Normativa e codice etico (S4-C15-IV-007; tabella 14, riga 5, paragrafo 10)
8. [giallo] – Intelligenza artificiale: usi e limiti nel lavoro (S4-C15-IV-008; tabella 14, riga 5, paragrafo 11)

**Competenza 16.** Installare hardware, software o componenti di sottosistema in un sistema esistente o prop…

1. [giallo] Modelli di riferimento ISO/OSI e TCP/IP: livelli, incapsulamento, viaggio di un pacchetto (S4-C16-IV-001; tabella 15, riga 5, paragrafo 3)
2. [giallo] – I 7 livelli ISO/OSI (S4-C16-IV-002; tabella 15, riga 5, paragrafo 4)
3. [giallo] – Il modello TCP/IP (S4-C16-IV-003; tabella 15, riga 5, paragrafo 5)
4. [giallo] – Incapsulamento: il viaggio di un pacchetto, livello per livello (S4-C16-IV-004; tabella 15, riga 5, paragrafo 6)
5. [giallo] – Dispositivi di rete e livello di lavoro: hub, switch, access point, router, firewall (S4-C16-IV-005; tabella 15, riga 5, paragrafo 7)
6. [giallo] – Indirizzo MAC e indirizzo IP (S4-C16-IV-006; tabella 15, riga 5, paragrafo 8)
7. [giallo] – Trasporto: TCP e UDP, le porte dei servizi (S4-C16-IV-007; tabella 15, riga 5, paragrafo 9)
8. [giallo] Mezzi di trasmissione: cavo in rame, fibra ottica, Wi-Fi (S4-C16-IV-008; tabella 15, riga 5, paragrafo 10)
9. [giallo] – Cavi Cat 5e e Cat 6, connettore RJ45, fibra ottica (S4-C16-IV-009; tabella 15, riga 5, paragrafo 11)
10. [giallo] – Standard Wi-Fi e bande 2,4 e 5 GHz (S4-C16-IV-010; tabella 15, riga 5, paragrafo 12)
11. [giallo] – Velocità di trasmissione, banda e latenza (S4-C16-IV-011; tabella 15, riga 5, paragrafo 13)
12. [giallo] Indirizzamento IPv4 e subnetting: maschera, gateway, DHCP, DNS (S4-C16-IV-012; tabella 15, riga 5, paragrafo 14)
13. [giallo] – Indirizzo IPv4 e maschera di rete (S4-C16-IV-013; tabella 15, riga 5, paragrafo 15)
14. [giallo] – Subnetting (S4-C16-IV-014; tabella 15, riga 5, paragrafo 16)
15. [giallo] – Gateway, DHCP e DNS (S4-C16-IV-015; tabella 15, riga 5, paragrafo 17)
16. [giallo] Diagnosi dei guasti di rete: il metodo del tecnico, dal livello fisico all'applicazione (S4-C16-IV-016; tabella 15, riga 5, paragrafo 18)
17. [giallo] – Controlli per livello: cavo, collegamento, indirizzo IP, servizio (S4-C16-IV-017; tabella 15, riga 5, paragrafo 19)
18. [giallo] – Strumenti di diagnosi: ipconfig, ping, verifica del DNS (S4-C16-IV-018; tabella 15, riga 5, paragrafo 20)
19. [giallo] Progettazione di una rete in Cisco Packet Tracer: switch, router, VLAN, collaudo (S4-C16-IV-019; tabella 15, riga 5, paragrafo 21)
20. [giallo] – Progetto logico della rete (S4-C16-IV-020; tabella 15, riga 5, paragrafo 22)
21. [giallo] – Configurazione di switch, router e VLAN (S4-C16-IV-021; tabella 15, riga 5, paragrafo 23)
22. [giallo] – Collaudo con il ping e documentazione (S4-C16-IV-022; tabella 15, riga 5, paragrafo 24)
23. [giallo] Progetto individuale: applicazione in Lazarus o architettura di rete, dall'analisi al rilascio, con controllo di versione (S4-C16-IV-023; tabella 15, riga 5, paragrafo 25)
24. [giallo] – Analisi dei requisiti e scelta del progetto (S4-C16-IV-024; tabella 15, riga 5, paragrafo 26)
25. [giallo] – Sviluppo in Lazarus o progettazione della rete (S4-C16-IV-025; tabella 15, riga 5, paragrafo 27)
26. [giallo] – Controllo di versione con Git (S4-C16-IV-026; tabella 15, riga 5, paragrafo 28)
27. [giallo] – Collaudo e rilascio (S4-C16-IV-027; tabella 15, riga 5, paragrafo 29)

### (coorte 2025-26 uscita), 2025/26, annualità IV (file D4)

**Competenza 7.** Utilizzare le reti e gli strumenti informatici in maniera consapevole nelle attività di s…

17. [nessuna] Analisi del dominio e del sorgente delle mail (D4-C7-IV-017; tabella 7, riga 7, paragrafo 20)
18. [nessuna] Nas, RAID e cloud (D4-C7-IV-018; tabella 7, riga 7, paragrafo 21)
19. [nessuna] Computer graphic: il piano cartesiano e lo schermo del PC (D4-C7-IV-019; tabella 7, riga 7, paragrafo 22)
20. [nessuna] Strumenti in rete (D4-C7-IV-020; tabella 7, riga 7, paragrafo 23)
21. [nessuna] Reti e Architettura di Rete Cisco Packet Tracer esercitazioni e segmentazione rete Lazarus e Cisco Packet Tracer Router e Switch segmentazione Cisco Packet Tracer Architettura di rete e figure professionali Cablatura classe Firewall MAC address DHCP DNS e Tcp/IP Dal Dominio all'indirizzo IP Switch di rete Cisco PT YouTube (D4-C7-IV-021; tabella 7, riga 7, paragrafo 24)

## 07 File-fonte con le voci dei programmi (ricerca del 30/11/2026)

File che contengono voci di programma per classe, competenza o annualità, controllati contro questo archivio. Percorso, versione, data, voci, confronto (uguali = stessa voce, testo normalizzato). Il dettaglio delle differenze voce per voce è nel riservato (`ARCHIVIO-VOCI-CONTROLLO-PRIMA-DI-TOGLIERE-v1.0.md`).

| File | Dove | Versione | Data | Voci | Confronto con l'archivio |
|---|---|---|---|---|---|
| `MIE-PARTI-ALLEGATO-A.md` | pubblico | 0.3 | 13/11/2026 | 234 | S2: 82/82 uguali, 0 solo fonte, 0 solo archivio; S3: 75/75 uguali, 0 solo fonte, 0 solo archivio; S4a: 66/72 uguali, 6 solo fonte, 1 solo archivio; S4b: 5/5 uguali, 0 solo fonte, 0 solo archivio |
| `allegato-a-2026-27/allegato-a-classe-1.md` | pubblico | 0.1 | 17/09/2026 | 44 | C1: 1/44 uguali, 43 solo fonte, 76 solo archivio |
| `allegato-a-2026-27/allegato-a-classe-2.md` | pubblico | 0.1 | 17/09/2026 | 82 | C2: 82/82 uguali, 0 solo fonte, 0 solo archivio |
| `allegato-a-2026-27/allegato-a-classe-3.md` | pubblico | 0.1 | 17/09/2026 | 75 | C3: 75/75 uguali, 0 solo fonte, 0 solo archivio |
| `allegato-a-2026-27/allegato-a-classe-4.md` | pubblico | 0.1 | 17/09/2026 | 77 | C4: 71/77 uguali, 6 solo fonte, 5 solo archivio |
| `PROGRAMMA-PREVENTIVO-2026-27.md` | pubblico | 0.5 | 12/10/2026 | 223 | C1: 13/62 uguali, 49 solo fonte, 53 solo archivio; C2: 13/43 uguali, 30 solo fonte, 125 solo archivio; C3: 6/60 uguali, 54 solo fonte, 93 solo archivio; C4: 0/58 uguali, 58 solo fonte, 83 solo archivio |
| `programmi-ufficiali/2026-27/PROGRAMMI-DI-MASSIMA-2026-27.md` | pubblico | 1.2 | 18/11/2026 | 221 | C1: 66/69 uguali, 3 solo fonte, 20 solo archivio; C2: 72/75 uguali, 3 solo fonte, 88 solo archivio; C3: 43/47 uguali, 4 solo fonte, 90 solo archivio; C4: 29/30 uguali, 1 solo fonte, 72 solo archivio |
| `piano-di-studio-2026-27/piano-di-studio-classe-1.md` | pubblico | 0.1 | 14/10/2026 | 61 | C1: 1/61 uguali, 60 solo fonte, 101 solo archivio |
| `piano-di-studio-2026-27/piano-di-studio-classe-2.md` | pubblico | 0.1 | 14/10/2026 | 52 | C2: 2/52 uguali, 50 solo fonte, 174 solo archivio |
| `piano-di-studio-2026-27/piano-di-studio-classe-3.md` | pubblico | 0.1 | 14/10/2026 | 65 | C3: 1/65 uguali, 64 solo fonte, 137 solo archivio |
| `piano-di-studio-2026-27/piano-di-studio-classe-4.md` | pubblico | 0.1 | 14/10/2026 | 61 | C4: 4/61 uguali, 57 solo fonte, 79 solo archivio |
| `programmi-ufficiali/2026-27/registro-allegati.json` | pubblico | - | - | 278 | N1INF: 88/88 uguali, 0 solo fonte, 15 solo archivio; N2INF: 94/94 uguali, 0 solo fonte, 0 solo archivio; N3INF: 52/52 uguali, 0 solo fonte, 11 solo archivio; N4TI: 44/44 uguali, 0 solo fonte, 12 solo archivio |
| `allegato-a-stato/stato-allegato-a.json` | pubblico | 1.1 | 18/11/2026 ore 14:44 | 278 | N1INF: 88/88 uguali, 0 solo fonte, 15 solo archivio; N2INF: 94/94 uguali, 0 solo fonte, 0 solo archivio; N3INF: 52/52 uguali, 0 solo fonte, 11 solo archivio; N4TI: 44/44 uguali, 0 solo fonte, 12 solo archivio |
| `programmi-ufficiali/2026-27/svolto-2026-27.json` | pubblico | - | - | 58 | N1INF: 26/26 uguali, 0 solo fonte, 67 solo archivio; N2INF: 15/15 uguali, 0 solo fonte, 78 solo archivio; N3INF: 11/11 uguali, 0 solo fonte, 52 solo archivio; N4TI: 6/6 uguali, 0 solo fonte, 47 solo archivio |
| `corso-informatica-riservato/report/2026-11-18/ALLEGATI-A-RACCOLTA/1INF/Laboratorio-professionale/VOCI-1INF-Regge-escluso-Sicurezza-2026-27.md` | riservato | 1.0 | 18/11/2026 | 70 | N1INF: 70/70 uguali, 0 solo fonte, 15 solo archivio |
| `corso-informatica-riservato/report/2026-11-18/ALLEGATI-A-RACCOLTA/2INF/Laboratorio-professionale/VOCI-2INF-Regge-escluso-Sicurezza-2026-27.md` | riservato | 1.0 | 18/11/2026 | 77 | N2INF: 77/77 uguali, 0 solo fonte, 0 solo archivio |
| `corso-informatica-riservato/report/2026-11-18/ALLEGATI-A-RACCOLTA/3INF/Laboratorio-professionale/VOCI-3INF-Regge-escluso-Sicurezza-2026-27.md` | riservato | 1.0 | 18/11/2026 | 49 | N3INF: 49/49 uguali, 0 solo fonte, 11 solo archivio |
| `corso-informatica-riservato/dati/allegato-a-traccia/stato-traccia.json` | riservato | 1.1 | 20/11/2026 | 229 | N1INF: 74/74 uguali, 0 solo fonte, 32 solo archivio; N2INF: 79/79 uguali, 0 solo fonte, 18 solo archivio; N3INF: 41/41 uguali, 0 solo fonte, 22 solo archivio; N4TI: 35/35 uguali, 0 solo fonte, 21 solo archivio |

Altri file con programmi o argomenti, di struttura diversa (macro-aree, ore, argomenti svolti): non confrontabili voce per voce con l'archivio.

1. `classe-1/programma.md`: Programma classe 1 (v0.4, 26/07/2026).
1. `classe-2/programma.md`: Programma classe 2 (v0.3, 18/08/2026).
1. `GRIGLIA-ARGOMENTI.md`: Griglia degli argomenti per macro-area (v1.17, 23/09/2026).
1. `MAPPA-ARGOMENTI.md`: Mappa degli argomenti (v1.5, 15/09/2026).
1. `PIANO-ORE-LEZIONE.md`: Piano ore di lezione (v0.4, 18/08/2026).
1. `ARGOMENTI-SVOLTI.md`: Argomenti svolti 2025/26 ad albero per macro-argomento (v0.3, 02/09/2026).
1. `programmi-ufficiali/programma-ufficiale-prima.pdf`: PDF ufficiale primo anno.
1. `programmi-ufficiali/programma-ufficiale-seconda.pdf`: PDF ufficiale secondo anno.
1. `programmi-ufficiali/programma-ufficiale-terza.pdf`: PDF ufficiale terzo anno.
1. `programmi-ufficiali/programma-ufficiale-quarta.pdf`: PDF ufficiale quarto anno.

**Non trovati** (cercati in `corso-informatica` e `corso-informatica-riservato`, per nome file e per testo): i programmi 2025-26 delle classi in forma di elenco proprio (esistono solo come Word PFP 2025-26 e nell'estratto `MIE-PARTI-ALLEGATO-A.md`); le bobine di giugno-settembre 2026 (le bobine cominciano il 01/10/2026: `bobine/corso/`); la storia git di giugno-settembre (il repository pubblico ha 140 commit dal 18/11/2026, il riservato dal 20/11/2026); il registro 2024-25 e il registro 2023-24 (nessun file); `registro-allievi/` del pubblico (non esiste; nel riservato ci sono solo i registri 2026-27 delle presenze e la traccia degli argomenti); una cartella `programmi/` e `programmi-ufficiali/_build/` ha solo script (nessuna voce).

## 08 Come si rigenera

1. `python3 strumenti/archivio_voci_programma.py costruisci` riscrive il JSON dai Word (solo lettura).
2. `python3 strumenti/archivio_voci_controllo.py prima-di-togliere|fonti-estate|diario --json FILE` fa i controlli (legge anche il riservato, non scrive nomi).
3. `python3 strumenti/archivio_voci_documenti.py --controlli DIR` riscrive questo documento e il controllo del riservato.
4. Mai riusare il numero di versione: un cambio = v1.1 (R11).
