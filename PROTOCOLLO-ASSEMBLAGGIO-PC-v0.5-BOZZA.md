# Protocollo assemblaggio PC (1INF e 2INF)

**Versione 0.5 BOZZA** — 03/12/2026 (v0.1, v0.2, v0.3 e v0.4 intatte nella stessa cartella). Raccoglie ciò che Nicola ha detto finora; nulla è inventato. Dove manca il dato c'è «DA CONFERMARE» (R7.6). Pubblico: nessun cognome di allievo, nessun indirizzo di rete, nessun nome reale di PC.

## 1. Regole date da Nicola (2/12/2026)

1. Si lavora soprattutto con le prime e le seconde (1INF e 2INF) sull'assemblaggio dei PC.
2. **Tutta la parte di assemblaggio hardware si fa su macchine rotte** (PC guasti): dove non c'è il rischio di rompere qualcosa.
3. **Sui PC funzionanti si fa solo l'installazione del sistema operativo.** Niente smontaggio, niente estrazione di dischi, niente interventi hardware sui PC funzionanti.
4. **Obiettivo 2INF (Nicola, 2/12/2026):** rendere gli allievi AUTONOMI su tutta questa parte, sia assemblaggio hardware sia installazione del sistema operativo, **entro metà febbraio 2027**. Quindi da adesso «ci diamo dentro» con tanto lavoro pratico di assemblaggio e installazione. Nelle proposte della routine mattutina per la 2INF hanno la precedenza le attività pratiche di assemblaggio (su PC guasti) e di installazione (sui PC funzionanti), salvo diversa scelta di Nicola. DA CONFERMARE: che cosa significa «autonomi» (prova finale? checklist firmata? tempo massimo?), la data esatta (metà febbraio = 15/02/2027?), quante ore settimanali ha la 2INF su questo.

5. **Singolo o in coppia (Nicola, 2/12/2026, testo suo):** «le esperienze fisiche, sia di installazione che di configurazione, quindi tutta la parte di hardware, smontaggio e rimontaggio, deve essere fatta SINGOLO. Eventualmente in coppia possiamo fare la parte di sistema operativo e di installazione.»
   1. **Hardware (PC rotti, smontaggio, rimontaggio, componenti, configurazione hardware): SEMPRE individuale.** 8 allievi singoli sugli 8 PC al centro; gli altri lavorano al PC fisso.
   2. **Sistema operativo (installazione, strumenti di amministrazione, prova sui PC): singoli oppure in coppia.** In coppia 8 PC = 16 allievi; ogni allievo ha comunque la sua prova e il suo punteggio. DA CONFERMARE: la coppia è per scelta del docente ora per ora o sempre.
6. **Coppie nelle ore di sistema operativo (Nicola, 2/12/2026): «di volta in volta».** La coppia la decide il docente ora per ora; non è mai obbligatoria. Per l'hardware resta sempre singolo.
7. **Tracciamento (Nicola, 2/12/2026, testo suo): «DA DOMANI LEZIONI HARDWARE: MONITORARE TUTTO, COME DIAMO I COMPUTER A CHI E COME LI RILASCIAMO; TENERE TRACCIA DI ID CONSEGNA E COME VIENE RICONSEGNATO: FONDAMENTALE.»**
   1. **Regola: tutte le consegne e riconsegne dei PC sono tracciate con un ID consegna.** Nessun PC esce o rientra senza ID consegna.
   2. Il PC ha un ID fisso (01-09) scritto sull'etichetta; la consegna ha l'ID `C-AAAAMMGG-NNN` (data e progressivo del giorno, mai riusato; una consegna sbagliata si annulla con il motivo e non si cancella).
   3. Per ogni consegna si registrano: PC, allievo, classe, postazione dove lavora, ora, condizione del PC (case, scheda madre, alimentatore, torrette, viti, cavi, danni), foto facoltativa. Alla riconsegna la stessa checklist: il confronto mostra le differenze (viti mancanti, parti non rimontate, danni nuovi).
8. **Monitoraggio dei PC con i ragazzi (Nicola, 2/12/2026, testo suo): «stiamo implementando un nuovo modello che inizierà ad utilizzare i PC e dovremo vedere se i PC tengono con i ragazzi. Quindi dobbiamo monitorare, vedere quanti funzionano e alla fine controllare quanti ce ne sono che funzionano ancora alla fine dell'ora. E va tenuta traccia anche dell'ID di ogni singolo PC e di dove si mettono a lavorare.»**
   1. A inizio e a fine di ogni ora si segna, PC per PC, se funziona, non funziona o non è verificato.
   2. Si contano i PC funzionanti a inizio ora, a fine ora e quelli persi nell'ora, con l'ID e chi li aveva.
   3. L'ID del PC e la postazione compaiono in consegne, riepiloghi, esportazioni e schede di valutazione.

## 2. Documento di base

`Checklist_Operativa_Laboratorio_Hardware_V9_Sintetica.docx` (mandato da Nicola il 2/12/2026; copia di lavoro nel riservato, non nel pubblico). Contiene 4 passi:

| Passo | Contenuto | Su che macchina |
|---|---|---|
| 1 | Struttura base: apertura e svuotamento, motherboard, alimentatore | PC guasto |
| 2 | Pasta termica e dissipatore, RAM, dischi su slitte e M.2 | PC guasto (pasta anche su CPU sciolta a banco) |
| 3 | Cablaggio interno (24-pin, 4+4 pin CPU, SATA), pannello frontale e chiusura | PC guasto |
| 4 | Installazione del sistema operativo da USB e collaudo | PC funzionante |

## 3. Conseguenze da applicare (proposte, DA CONFERMARE)

1. Passo 4.1 e 4.2 della checklist dicono di scollegare cavi e periferiche dal PC di laboratorio e di ripristinare la postazione: con la regola di Nicola sui PC funzionanti si fa solo l'installazione del sistema operativo. DA CONFERMARE se scollegare e ricollegare cavi (VGA, USB, rete, alimentazione) resta nel passo 4 o si toglie.
2. La tabella dei rischi della checklist (cavi VGA, porte USB, clip RJ45 su postazioni funzionanti) si riduce di molto se i PC funzionanti non si toccano: DA CONFERMARE se va aggiornata.
3. Le previsioni di rottura della checklist (per esempio 4-7 cavi VGA, 20-30% di viti) non hanno una fonte: da scrivere come stime.
4. Il dato sui PC guasti disponibili (quanti, di che tipo, con quali parti): sono 9 i PC a disposizione (Nicola, 2/12/2026); tipo e stato dei componenti vanno scritti nell'anagrafica PC del cruscotto. DA CONFERMARE se si accendono.

## 4. Come si collega alla lezione standard

Il protocollo è un caso della `FRAMEWORK-LEZIONE-STANDARD-v0.3-BOZZA.md`: i passi 1-3 della checklist sono la parte pratica della lezione, il passo 4 è una lezione separata di installazione del sistema operativo. Dettagli (PDF lavagna, dispensa, kit, quiz o compito) da dettagliare con Nicola quando manda il resto del protocollo.

## 5. Consegna e riconsegna dei PC: procedimento in 6 passi per il docente (nuovo, v0.5)

Strumento: il cruscotto della valutazione pratica v0.4, scheda «Consegne PC» (file nel riservato; sul telefono funziona anche senza rete). Se il telefono non va: scheda di emergenza stampata (pagina 2 del foglio etichette).

1. **Guarda lo stato.** Apri la scheda «Stato PC»: i PC liberi sono verdi, quelli consegnati blu, quelli in ritardo o da controllare rossi o gialli.
2. **Scegli il PC e leggi il suo ID** (01-09) sull'etichetta attaccata al PC. Un solo PC per allievo e un solo allievo per PC.
3. **Registra la consegna.** Tocca «Consegna»: scegli classe, allievo (COGNOME), PC e postazione; segna la condizione (case, scheda madre, alimentatore, torrette, cavi, danni), conta le viti e, se vuoi, scatta una foto; tocca «Registra consegna». Scrivi l'ID consegna (`C-AAAAMMGG-NNN`) dove l'allievo lo vede.
4. **Controlla durante l'ora.** Se compare un avviso rosso (PC o postazione doppia, PC non riconsegnato a fine ora o a fine turno) sistemalo subito.
5. **Registra la riconsegna.** Tocca «Riconsegna», scegli la consegna dall'ID, segna la condizione con la stessa checklist: le differenze con la consegna sono in rosso (viti mancanti, parti non rimontate, danni nuovi). Scegli l'esito: «OK» (non ammesso con differenze rosse), «OK con note» o «DA CONTROLLARE», e scrivi chi ha controllato.
6. **Chiudi.** Un PC «DA CONTROLLARE» non si consegna a un altro allievo finché non lo controlli e tocchi «Controllato: torna libero». A fine ora e a fine giornata tocca «Salva copia» e sposta il file nel riservato.

## 6. Inizio e fine ora: procedimento in 5 passi (nuovo, v0.5)

1. **Prima di consegnare i PC:** apri la scheda «Ora», scegli l'ora (1-6) e la classe.
2. **Inizio ora:** tocca ogni PC nella sezione «Inizio ora» finché mostra «funziona» o «non funziona» (un tocco cambia lo stato: non verificato, funziona, non funziona).
3. **Durante l'ora:** consegna e riconsegna con il procedimento della sezione 5; la postazione di ogni allievo è registrata nella consegna.
4. **Fine ora:** quando i PC sono rientrati, tocca ogni PC nella sezione «Fine ora» con lo stesso metodo.
5. **Leggi e salva:** guarda i contatori («funzionanti a inizio ora», «funzionanti a fine ora», «persi in quest'ora») e l'elenco dei PC persi con chi li aveva; stampa il riepilogo di fine ora o esportalo in CSV. Il riepilogo «PC nel tempo» (scheda «Storico») dice quante ore ha retto ogni PC, con quanti allievi e con quanti guasti nuovi.

DA CONFERMARE: se i controlli di inizio e fine ora riguardano sempre tutti i PC o solo quelli consegnati; chi li fa (docente o assistente); la durata del turno (nel cruscotto è 60 minuti di default).

## 7. Changelog

0. v0.5 (03/12/2026): regole 1.7 (tracciamento con ID consegna) e 1.8 (monitoraggio dei PC con i ragazzi); sezioni 5 (consegna e riconsegna in 6 passi) e 6 (inizio e fine ora in 5 passi); nove PC a disposizione.
1. v0.4 (02/12/2026): coppie nelle ore di sistema operativo decise dal docente di volta in volta.
2. v0.3 (02/12/2026): regola singolo/coppia (punto 1.5): hardware sempre singolo, coppia ammessa solo per sistema operativo e installazione.
3. v0.2 (02/12/2026): aggiunto l'obiettivo 2INF di autonomia entro metà febbraio.
4. v0.1 (02/12/2026): prima bozza dalle due indicazioni di Nicola e dalla checklist V9.
