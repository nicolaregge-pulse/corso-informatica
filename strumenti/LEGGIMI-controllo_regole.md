# LEGGIMI: `strumenti/controllo_regole.py`

**Versione 1.3** — 01/12/2026. Controllo meccanico delle regole di comunicazione e di pagina; legge le regole alla fonte e le cita (file:riga, testo verbatim). Solo libreria standard. Elenco regole→controllo→fonte e limiti onesti: `REGOLE-CONTROLLATE-DA-controllo_regole.md`.

## Uso

```
python3 strumenti/controllo_regole.py --autotest
python3 strumenti/controllo_regole.py --tutto
python3 strumenti/controllo_regole.py --pagine docs/1inf-rubinetto
python3 strumenti/controllo_regole.py --messaggio /percorso/bozza.txt
python3 strumenti/controllo_regole.py --kit /percorso/kit.txt --post-esistenti /percorso/titoli.txt
python3 strumenti/controllo_regole.py --pacchetto /home/user/corso-informatica-riservato/report/2026-12-01/PACCHETTO-RUBINETTO-1INF-v1.1.md
```

1. `--pagine DIR_O_FILE`: pagine allievi (cognomi: «Nome I.», «iniziale del cognome» e varianti arabo/cinese; cognomi veri).
2. `--messaggio FILE`: testo di un messaggio per il docente. Il file deve essere il testo esatto che sarebbe mandato; un file si indica con una riga `[file: nome.pdf]`.
3. `--kit FILE`: kit Classroom (🟥) o kit quiz.
4. `--pacchetto FILE`: pacchetti `.md` del riservato (solo i controlli di contenuto, non le cornici).
5. `--post-esistenti FILE.txt`: titoli «G/M Ora N: …» già pubblicati, uno per riga (in più rispetto a `report/LINK-UTILI.md` e `report/*/PUBBLICATI*.md`).
6. `--tutto`: `docs/1inf-*`, `docs/anteprima/4ti-*`, `report/2026-12-01/PACCHETTO-*.md`, messaggi preparati (`MESSAGGIO*`, `*BOZZA*`, `DOMANDE-DA-FARE*` in `report/2026-12-01/`; `messaggi/*.txt` e `*.msg.txt` nello scratchpad), ultimi 100 commit e i file dello strumento (cognomi veri).
7. Uscita: codice 1 con l'elenco delle violazioni, 0 se pulito (`--autotest`: 1 se qualche prova fallisce). Ogni violazione: tipo, `file:riga`, estratto, regola verbatim con fonte `file:riga`.

## Versione 1.1 (01/12/2026)

1. Il registro dei post già pubblicati legge `report/PUBBLICATI-CLASSROOM.md` del riservato: contano solo le righe di tabella con stato `PUBBLICATO...` nell'ultima cella (le righe «non provato» no). Un kit con quel titolo deve dire MODIFICA (autotest: 3 prove nuove).
2. Il hook `.claude/hooks/controllo-messaggio.py` chiama `controllo_regole.py` sull'ultima risposta (solo messaggi al docente). BLOCCA: «Nome I.» o «iniziale del cognome» come codice di accesso o identificativo; cornice rossa o verde rotta. AVVISA (non blocca): sigle, link, max righe, prova, 🔴, un file, note interne, post esistente, cornice blu.

## Titoli per il registro (v1.1)

Tipo `TITOLO-REGISTRO`: i titoli per il registro DIDAweb (sezione «Titoli per il registro», etichetta «Registro, ora N», campo registro dei kit) hanno al massimo 65 caratteri, con l'essenziale all'inizio, perché il campo «Argomento» di DIDAweb tronca (1/12/2026: 78 caratteri tagliati a 68). I titoli di Classroom («G/M Ora N: …») non si controllano.

## Nota (v1.3)

Il controllo `NOTA-INTERNA` non segnala l'etichetta «PER NICOLA n:» (regola 02bis.4 di `CLAUDE.md` v2.12); segnala ancora «NOTA PER TE», «non per Nicola», «BOZZA», «OK n».

## Privacy

I cognomi veri si leggono da `config/nomi-controllo.json` e dagli elenchi dei presenti del riservato (`CORSO_RISERVATO` per cambiare cartella). Non vengono mai stampati: l'estratto è mascherato con `***` e il controllo scrive solo «cognome vero presente in file:riga». Nei test dello strumento non ci sono nomi veri.

## Quando si usa

1. Prima di consegnare un messaggio, un kit o un pacchetto al docente: si salva il testo in un file e si lancia `--messaggio` o `--kit`.
2. Prima di un push di pagine: `--pagine docs/<cartella>`.
3. A inizio giornata: `--tutto` e si correggono le violazioni.
4. Un errore nuovo si corregge qui (una regola in `FONTI` e un controllo con il suo caso di autotest), non con una regola a memoria (CLAUDE.md, 00.2).

## Relazione con gli hook esistenti

`.claude/hooks/controllo-messaggio.py` e `regole_messaggio.py` controllano il messaggio vero a fine risposta (dalla trascrizione); `controlli_pagine.py` controlla le pagine prima del push. `controllo_regole.py` è eseguibile a mano su un file e cita le regole alla fonte: non li sostituisce.
