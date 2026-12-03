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
