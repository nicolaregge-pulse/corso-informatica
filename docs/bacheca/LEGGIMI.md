<!--
SCHEMA (il sorgente in chiaro sta SOLO nel riservato: bacheca/bacheca-sorgente.json; nel pubblico c'e solo bacheca.enc.json cifrato)
{ "cartella": "link cartella Drive", "aggiornato": "ISO Europe/Rome",
  "attivita": [ {"id","priorita":1..n,"titolo","classe","stato":"in-corso|risposta-pronta|sospesa|aspetta-nicola|in-coda|progetto-pronto","punto","url","serve","ora"} ],
  "consegne": [ {"id","classe":"1INF|2INF|3INF|4TI","tipo":"voti|valutazioni|dispense|compiti|kit|mail","titolo","stato":"pronto|in-attesa","ora","url","md"} ] }
-->
# Bacheca del docente (v2.0)

Pagina `docs/bacheca/index.html`; dati cifrati `docs/bacheca/bacheca.enc.json` (AES-GCM, PBKDF2-SHA256 600000 iterazioni). In chiaro c'e solo la pagina (login e le 6 pagine vuote).

**Changelog:** v2.0 (04/12/2026, ordine del docente): la bacheca ha 6 pagine (Task in esecuzione ordinabile per priorita o per data, Registri definiti, Definizione algoritmi noti, Kit Classroom della giornata con SOLO i kit di oggi, Task schedulati, Allegati A; la sesta approvata dal docente il 4/12/2026); in ogni pagina prima «Oggi» poi «Storico» ripiegato; sorgente svuotato (il vecchio e in `bacheca/ARCHIVIO-prima-dello-svuotamento-04-12.json` nel riservato). Fino alla ricifratura la pagina mostra «IN COSTRUZIONE (dati non ancora pubblicati)» e ignora i dati vecchi: i dati nuovi sono validi solo con `versione_dati: 2`. Prima: v1.4, v1.3, v1.2 (storico in git).

## Schema del sorgente v2 (solo nel riservato: `bacheca/bacheca-sorgente.json`)

`versione_dati: 2`; `aggiornato` (messo da `bacheca_cifra.py`); `task`: [{num, titolo, priorita 1-4 (1 bloccante, 2 attivita del giorno, 3 PRI, 4 altro), data, stato, classe, fonte, nota}]; `registri_definiti`: {nota, elenco: [{nome, serve, url, account, stato, storico, nota}]}; `algoritmi_definiti`: {fonte, elenco: [{n, nome, nota, passi, extra}], storico}; `kit_giornata`: {fonte, kit: [{classe, data, ora, orario, titolo, descrizione, file, link_classroom, stato, nota}]} (in «Oggi» solo i kit con la data di oggi).

## Pubblicare i dati (UN comando; al posto di `LA-PASSWORD` la password, che non sta in nessun file)

`cd /home/user/corso-informatica && BACHECA_PWD='LA-PASSWORD' python3 strumenti/bacheca_cifra.py && git add docs/bacheca && git commit -m "Bacheca: dati v2 cifrati" && git pull --rebase --autostash && git push && bash strumenti/aspetta_pubblicazione.sh`

Controllo del mattino: `report/2026-12-04/BACHECA-CONTROLLO-MATTINA-v0.1.md` (riservato). Gli strumenti `bacheca_aggiungi.py`, `bacheca_kit_aggiungi.py`, `bacheca_cruscotto_feed.py` scrivono le chiavi della v1 e non servono alla v2 (non cancellati, non aggiornati).
