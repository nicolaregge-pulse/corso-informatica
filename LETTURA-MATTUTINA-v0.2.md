# Lettura mattutina

**Versione 0.2** — 02/12/2026 — per Nicola e per Claude, da leggere a ogni avvio (1 minuto). Sostituisce la v0.1 (restata com'era), che Nicola ha giudicato di basso livello: qui resta solo la regola vera.

## 1 La regola sacra: i cognomi

1. **In chat gli allievi si indicano sempre e solo con il COGNOME.** Se due allievi hanno lo stesso cognome si aggiunge il nome. Mai «Nome I.», mai «COGNOME Nome» se non serve. Fonte: `CLAUDE.md` riga 40 (R1.4) e riga 124 (R7.4).
2. **Nei documenti e nelle pagine per gli allievi il codice allievo è il COGNOME**, mai «Nome I.». Fonte: `CLAUDE.md` riga 187 (02bis.2).
3. **Nel repo pubblico non c'è mai un cognome**: solo «Nome I.». Fonte: `CLAUDE.md` riga 30 (R1.2).
4. **Errori già fatti su questo punto:** #281 («lavora sempre con cognome», `REGISTRO-ERRORI-CLAUDE.md` riga 1501), #329 («non dire mai NOME ma COGNOME», riga 1753), #433 («Nome I.» come codice allievo nelle pagine 1INF, riga 2227).

**Controlli automatici su questa regola (letti oggi nei file; il banco di prova `controllo_regole.py --autotest` dà 50 su 50):**

| Dove | Che cosa controlla | Attivo? |
|---|---|---|
| `.claude/hooks/controllo-messaggio.py` righe 1244-1285 e 1350 (agganciato in `.claude/settings.json` riga 14, a fine di ogni risposta) | in chat: «Nome I.» come identificativo blocca; «COGNOME Nome» è solo avviso | Sì |
| `.claude/hooks/controllo-messaggio.py` riga 1362 | avviso non bloccante (CLAUDE.md v2.11) se c'è il nome di battesimo accanto al cognome | Sì, ma avvisa soltanto |
| `strumenti/controllo_regole.py` righe 215-233, tipo COGNOME | nelle pagine: «Nome I.» o «iniziale del cognome» come codice allievo | Solo a mano: `--pagine docs/<cartella>`; nessun aggancio automatico al push trovato, non provato |

Perciò la riga 3 della tabella resta sulla memoria: è il punto debole (errore #433).

## 2 Il resto

Tutte le altre regole di forma (cornici, sigle, ordine) le fanno rispettare i controlli automatici: non si ricordano a Nicola.

## 3 Da chiedere a Nicola

Quali altri 2-3 problemi di sostanza vuoi in questa lettura?
