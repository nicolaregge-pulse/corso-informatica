<!--
SCHEMA (il sorgente in chiaro sta SOLO nel riservato: bacheca/bacheca-sorgente.json; nel pubblico c'e solo bacheca.enc.json cifrato)
{ "cartella": "link cartella Drive", "aggiornato": "ISO Europe/Rome",
  "attivita": [ {"id","priorita":1..n,"titolo","classe","stato":"in-corso|risposta-pronta|sospesa|aspetta-nicola|in-coda|progetto-pronto","punto","url","serve","ora"} ],
  "consegne": [ {"id","classe":"1INF|2INF|3INF|4TI","tipo":"voti|valutazioni|dispense|compiti|kit|mail","titolo","stato":"pronto|in-attesa","ora","url","md"} ] }
-->
# Bacheca del docente (v0.1)

Pagina `docs/bacheca/index.html`; dati cifrati `docs/bacheca/bacheca.enc.json` (AES-GCM, PBKDF2-SHA256 600000 iterazioni). In chiaro c'e solo la pagina di login.

1. Modifica il sorgente nel riservato (a mano, oppure `python3 strumenti/bacheca_aggiungi.py ID CLASSE TIPO "Titolo" STATO URL [file.md]` per le consegne).
2. Cifra: `BACHECA_PWD=... python3 strumenti/bacheca_cifra.py` (la password non sta in nessun file).
3. Commit e push: la pagina rilegge il file ogni 60 secondi e ridecifra se la password e gia in questa scheda (sessionStorage).

4. v1.2 (03/12/2026): chiave `kit_classroom` del sorgente (sezione «Kit Classroom» in cima); si aggiunge con `python3 strumenti/bacheca_kit_aggiungi.py` (v1.0). `bacheca_cifra.py` imposta «aggiornato» all ora vera (Europe/Rome) a ogni cifratura.

5. v1.4 (04/12/2026): pagina con le sezioni «Attività di oggi» (chiave `attivita_giorno`, con le cose bloccanti), «Algoritmi definiti» e «Registri definiti» (tab nella stessa sezione: chiavi `algoritmi_definiti` e `registri_definiti`); nei kit di oggi la classe con la prima lezione sta per prima (errore n. 455: ordine da `attivita_giorno.classi`, altrimenti dall'ora più bassa dei kit di oggi). Scelta privacy: i dati delle nuove sezioni stanno nei dati CIFRATI (come il resto), non in chiaro in `index.html`. Le chiavi sono già nel sorgente del riservato. **Un solo comando per pubblicare i dati** (la password si scrive al posto di `LA-PASSWORD`, non in un file):

   `cd /home/user/corso-informatica && BACHECA_PWD='LA-PASSWORD' python3 strumenti/bacheca_cifra.py && git add docs/bacheca && git commit -m "Bacheca: dati v1.4 cifrati" && git pull --rebase --autostash && git push`

   Finché i dati non sono ricifrati, le nuove sezioni mostrano «non ancora nei dati».
