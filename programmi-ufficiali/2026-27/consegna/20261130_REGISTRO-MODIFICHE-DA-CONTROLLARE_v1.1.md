# Registro delle modifiche: Allegati A «DA CONTROLLARE» del 30/11/2026

**Versione 1.1** — 30/11/2026 — Area Docente (nessun nome di allievo). Regola R5.2: SOLO TOGLIERE o ricolorare, nessun testo aggiunto, nessuna voce di altri docenti toccata. Nessun file caricato su Drive. La v1.0 diceva che i file Drive erano «dell'anno scorso»: era sbagliato (errore #421, `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.5 punto 01.9); il primo file 4TI caricato (`cc75c668-...`) era sbagliato ed è stato tolto, il giusto è `b25635a2-...`.

## 01 Come sono fatti i 4 file Drive (letti con `strumenti/annualita_pfp.py`, tabelle «Annualità»)

1. Le annualità precedenti e il nome «2025-2026» sono normali: il file porta più annualità.
2. `..._PFP_1_..._DRIVE.docx`: corso 55328 (la 2INF di oggi); I 2025-2026 (sezione 145031), **II 2026-2027 con codici vuoti** (il 2026-27), III 2027-2028. Casella «II Anno»: 0 righe.
3. `..._PFP_2_..._DRIVE.docx`: corso 45316 (la 3INF di oggi); I 2024-2025, II 2025-2026, **III 2026-2027 con codici vuoti**. Casella «III Anno»: 0 righe.
4. `..._PFP_3_..._DRIVE.docx`: corso 35402; I 2023-2024, II 2024-2025, III 2025-2026; nessuna riga 2026-27.
5. `..._PFP_4_..._DRIVE.docx` (b25635a2, giusto per il docente): corso 55415, solo IV 2025-2026; nessuna riga 2026-27.
6. Nelle colonne 2026-27 dei file Drive non c'è nessun contenuto: né la parte di Regge, né quella dei colleghi, né giallo. Il 02/11 la casella 2026-27 aveva, per esempio, 195 righe (151 gialle) nel PFP 2 della 2INF. Non provato se il file Drive è l'ultimo della scuola o una copia precedente (nessun autore né modifica tracciata nei docx).

## 02 Confronto dei colori (annualità precedenti), file Drive contro Word del 02/11

1. PFP 1 Drive contro PFP 2 del 02/11 (2INF): 85 voci di Regge senza colore nel Drive, verdi il 02/11 (comp. 8: 14, 13: 5, 14: 20, 15: 30, 16: 16). Comp. 10.a, I Anno: 17 righe gialle nel Drive, senza colore il 02/11 e nel Word del 12/10. Comp. 12, I Anno: 3 righe di Meles bianche nel Drive, gialle il 02/11.
2. PFP 2 Drive contro PFP 3 del 02/11 (3INF): 80 voci di Regge senza colore nel Drive, verdi il 02/11 (comp. 8, II Anno: 13; comp. 12: 20 nel I e 9 nel II; 13: 8; 14: 22; 15: 5; 16: 3). Comp. 10.a: 19 righe gialle nel Drive, senza colore il 02/11.
3. Nessuna altra differenza di colore o di testo nelle annualità precedenti (controllato con script, `cmp` per competenza e annualità).
4. 4TI: il file Drive è un'altra coorte (corso 55415): non confrontabile riga per riga. Competenza 6: 6 righe (2 gialle, di un altro docente); competenza 10: vuota; «Etica professionale»: assente sia in comp. 7 sia in comp. 15; l'unico «Regge» (verde) è in comp. 7 con le voci dell'anno scorso.

## 03 File prodotti

1. `consegna/20261130_Allegato-A-2INF-2026-27_Regge_DA-CONTROLLARE.docx`: base `20261123-0849_...2INF...` (il file con la parte di Regge 2026-27), 85 righe tolte dal verde; nei file Drive questo verde non c'è (le stesse voci sono senza colore).
2. `consegna/20261130_Allegato-A-3INF-2026-27_Regge_DA-CONTROLLARE.docx`: base `20261123-0849_...3INF...`, 80 righe tolte dal verde.
3. Copie sui file Drive: **non fatte, perché non c'è niente da togliere o ricolorare** (verde assente, colonna 2026-27 vuota). Per rimettere la parte di Regge 2026-27 nel Drive servirebbe AGGIUNGERE voci dopo il 30/10 (R5.2): serve la decisione del docente.
4. 1INF (corso 64486) e 4TI (corso 63474): non sono nei file Drive; nessun file nuovo.

## 04 Righe cambiate, una per una (verde → senza colore)
Numero = posizione del paragrafo nella casella «Argomenti» dell'annualità (1 = «I Anno»/«II Anno»).


### 2INF (PFP 2)


**Comp. 8, I Anno**

- r. 24: Presentazione corso
- r. 25: Creazione Area Logica
- r. 26: Norme comuni
- r. 27: Cosa faremo quest'anno.
- r. 28: Memorie di massa e RAM
- r. 29: Video di Jobs
- r. 30: Introduzione Glossario informatico
- r. 32: Creazione Glossario
- r. 34: Architettura del PC
- r. 36: Utilizzo della Suite Google
- r. 38: La rete: Hardware e software
- r. 39: Reti e cittadinanza digitale Tipologie di reti LAN e WAN, protocolli di rete e funzionamen
- r. 41: Social e comunicazione sulla rete
- r. 42: Rischi in rete

**Comp. 13, I Anno**

- r. 5: Le parti fondamentali di un PC
- r. 6: Hardware e architettura Architettura di Von Neumann, componenti della CPU, memorie RAM e R
- r. 7: Rappresentazione delle informazioni Sistemi di numerazione binario decimale ed esadecimale
- r. 9: Assemblare un PC
- r. 12: Informazioni di base sulle reti

**Comp. 14, I Anno**

- r. 4: Prevenzione e protezione
- r. 5: Organizzazione della prevenzione aziendale
- r. 6: rischio-infortuni
- r. 7: Meccanici e elettrici generali
- r. 8: Macchine attrezzature
- r. 9: Etichettatura rischi biologici e nucleari
- r. 10: Rischi fisici vibrazioni rumore e radiazioni
- r. 11: Microclima illuminazione videoterminali
- r. 12: dpi
- r. 13: organizzazione del lavoro
- r. 14: ambiente di lavoro
- r. 15: stress da lavoro correlato
- r. 16: Movimentazione manuali carichi
- r. 17: Movimentazione merci
- r. 18: Segnaletica e emergenza
- r. 19: rischio incendi e procedure di esodo
- r. 20: procedure di sicurezza in base al profilo di rischio
- r. 21: Rischio procedure organizzative primo soccorso
- r. 22: incendi e infortuni mancati
- r. 23: rischio agricoltura

**Comp. 15, I Anno**

- r. 5: Architettura del PC
- r. 6: Utilizzo della Suite Google
- r. 7: Applicativi di produttività Elaborazione testi, fogli di calcolo con formule e funzioni, c
- r. 9: La rete: Hardware e software
- r. 10: Social e comunicazione sulla rete
- r. 11: Rischi in rete
- r. 13: Windows
- r. 14: Il Web
- r. 16: Strumenti Google
- r. 17: Configuratore PC
- r. 19: Doc configurazione PC
- r. 23: Accesso a Classroom
- r. 24: Case, Ram, VGA
- r. 25: Google chat - Piantina di classe
- r. 27: Impostazioni lavori in Document, Classroom, creazione grafici in Fogli
- r. 28: Document e Classroom
- r. 29: Inserimento immagini - Grafico con Fogli
- r. 30: Motherboard
- r. 31: Motherboard - Compito Slot - Socket
- r. 32: Assegnamento compito sugli Hard Disk e inizio lavori in classe
- r. 33: Smontaggio e assemblaggio PC
- r. 34: Assemblaggio PC
- r. 36: Cookies
- r. 37: I cookies tecnici (sessione, generici, persistenti), stat,profil
- r. 38: Video Cookies
- r. 40: Configuratore PC
- r. 41: Creazione presentazione CONFIGURATORE
- r. 42: Doc configurazione PC
- r. 43: Realizzazione e prova configuratore
- r. 44: impostazione pagina e tabella

**Comp. 16, I Anno**

- r. 5: Componenti PC (memoria di massa e cable)
- r. 6: Glossario rete
- r. 7: Continuazione reti WLAN e pacchetti
- r. 8: Velocità 2.4 Ghz, 5 Ghz, cavo e Speed Test
- r. 9: Router switch, Hub Powerline, Data extender
- r. 10: La rete in casa
- r. 11: Stampanti laser e Jet
- r. 12: Lavoro in classe: doc stampante laser
- r. 13: Scheda di ritiro PC
- r. 14: Configurazione PC
- r. 15: Pacchetti di rete
- r. 16: Pacchetti di rete
- r. 17: Rete a pacchetti
- r. 18: Modem e  Voip
- r. 19: Le reti, GPS
- r. 20: Reti MAC address

### 3INF (PFP 3)


**Comp. 8, II Anno**

- r. 3: Regge
- r. 4: L’ambiente Windows
- r. 5: Creazioni di applicazioni con Lazarus
- r. 7: Programmazione e Sviluppo Software Lazarus;  funzioni, progetto, tipi di file,
- r. 9: Esercizi: Master Mind e Slide Show
- r. 10: Componenti UI Lazarus: RadioButton RadioGroup CheckGroup ComboBox PageControl
- r. 12: Logica e Algoritmi generazione numeri casuali random risolutore prodotti notevoli
- r. 14: Gestione dati stringhe array di caratteri variabili intere numeri
- r. 16: Confronto ambienti Delphi vs Lazarus Rad Studio 12
- r. 17: Conversione coordinate polari e rettangolari con Lazarus Software App Web Legacy Cookie e 
- r. 19: Il mondo del lavoro: configurare, assemblare e riparare
- r. 21: Hardware e Architettura Assemblaggio e componenti del PC inclusi modelli economici Configu
- r. 23: Scheda di intervento e fatturazione

**Comp. 12, I Anno**

- r. 42: Presentazione corso
- r. 43: Creazione Area Logica
- r. 44: Norme comuni
- r. 45: Inizializzazione Log book, regole e regolamento.
- r. 46: "Cosa faremo quest'anno.
- r. 47: Memorie di massa e RAM in biblioteca JOBS"
- r. 48: Interrogazione su video di Jobs
- r. 49: Introduzione Glossario informatico
- r. 50: Intervento Policy Fumo
- r. 51: Interrogazione Steve Jobs
- r. 52: INTERVENTO SUL BULLISMO DA PARTE DELLA REFERENTE MAZZOLA
- r. 53: The Great Hack
- r. 54: NVIDIA analisi azienda
- r. 55: Computer Graphic
- r. 56: Supplenza, visione del film The Imitation game
- r. 57: Creazione Glossario
- r. 58: Curriculum Vitae
- r. 59: RAE brainstorm
- r. 60: Monitor LCD
- r. 61: Progetto RAE

**Comp. 12, II Anno**

- r. 6: Il mondo del lavoro: configurare, assemblare e riparare
- r. 7: Scheda di intervento e fatturazione
- r. 8: Rapporto col cliente
- r. 11: Cittadinanza Digitale e Web Gestione contenuti Ban Spam UK Apple Fake news e pubblicità su
- r. 12: Google Sites Moduli
- r. 13: Documents e Classroom
- r. 14: Mobilità e informatica
- r. 15: Algoritmo CRC su mail e codice fiscale Edit e caption su immagini Simulazione ufficio acqu
- r. 17: Cartografia e Grafica Rappresentazione della terra e algoritmi Coordinate Google Windows e

**Comp. 13, II Anno**

- r. 3: Regge
- r. 4: Configurare, assemblare e riparare
- r. 5: Scheda di intervento e fatturazione
- r. 7: Attività Didattiche e Orientamento Accoglienza presentazione classe e programma secondo an
- r. 9: Visione film Yesterday Alien
- r. 10: Robinson Marcatore e discorso di Steve Jobs Glossario di informatica e formattazione Bit e
- r. 12: Individuare malfunzionamenti su applicativi. Debug e risoluzioni problemi con Lazarus
- r. 13: Lazarus vs Delphi

**Comp. 14, II Anno**

- r. 3: Regge
- r. 5: Concetti di rischio e danno
- r. 6: Prevenzione e protezione
- r. 7: Organizzazione della prevenzione aziendale
- r. 8: rischio-infortuni
- r. 9: Meccanici e elettrici generali
- r. 10: Macchine attrezzature
- r. 11: Etichettatura rischi biologici e nucleari
- r. 12: Rischi fisici vibrazioni rumore e radiazioni
- r. 13: Microclima illuminazione videoterminali
- r. 14: dpi
- r. 15: organizzazione del lavoro
- r. 16: ambiente di lavoro
- r. 17: stress da lavoro correlato
- r. 18: Movimentazione manuali carichi
- r. 19: Movimentazione merci
- r. 20: Segnaletica e emergenza
- r. 21: rischio incendi e procedure di esodo
- r. 22: procedure di sicurezza in base al profilo di rischio
- r. 23: Rischio procedure organizzative primo soccorso
- r. 24: incendi e infortuni mancati
- r. 25: rischio agricoltura

**Comp. 15, II Anno**

- r. 3: Regge
- r. 5: Windows
- r. 6: Creazioni di applicazioni semplici con Lazarus
- r. 7: Il mondo del lavoro: configurare, assemblare e riparare
- r. 8: Prove di alcuni Software disponibili in rete

**Comp. 16, II Anno**

- r. 3: Regge
- r. 5: Reti Hardware e software
- r. 6: Assemblare e riparare un PC


## 05 Registro delle versioni

1. v1.1 (30/11/2026): riscritto dopo la correzione del docente (annualità precedenti normali, errore #421); l'elenco delle righe del punto 04 è quello della v1.0.
2. v1.0 (30/11/2026): sostituita, conteneva la conclusione sbagliata «file dell'anno scorso».
