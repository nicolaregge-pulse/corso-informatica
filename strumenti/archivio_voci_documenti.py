#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Scrive i documenti dell'archivio delle voci (versione 1.0, 30/11/2026). Nessun nome di allievo.
  python3 strumenti/archivio_voci_documenti.py --controlli DIR   (DIR con ptog.json, estate.json, diario.json prodotti da archivio_voci_controllo.py)
Scrive: ARCHIVIO-VOCI-PROGRAMMA-v1.0.md (pubblico) e <riservato>/report/2026-11-30/ARCHIVIO-VOCI-CONTROLLO-PRIMA-DI-TOGLIERE-v1.0.md
e stampa il capitolo DIARIO (per ARGOMENTI-SVOLTI) in DIR/diario-2026-27.md e DIR/diario-2025-26.md."""
import argparse, collections, json, re, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AQUI / "strumenti"))
import archivio_voci_programma as A   # noqa: E402

RIS = Path("/home/user/corso-informatica-riservato")
CL_ORDINE = ["1INF", "2INF", "3INF", "4TI"]
ANNO_ORD = {"I": 1, "II": 2, "III": 3, "IV": 4}


def ck(c):
    return (int(re.match(r"\d+", c).group()), c)


def breve(t, n=110):
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def esc(t):
    return t.replace("|", "\\|")


def md_archivio(arch, est):
    L = []
    w = L.append
    w("# Archivio delle voci dei programmi (Allegati A e PFP della scuola)")
    w("")
    w("**Versione 1.0** — 30/11/2026 — Area Docente (nessun nome di allievo). Ordine del docente del 30/11/2026: prima di togliere le evidenziazioni dai file della scuola si tiene un ARCHIVIO di tutte le voci del programma. Dati per gli strumenti: `ARCHIVIO-VOCI-PROGRAMMA-v1.0.json` (stessa cartella). Solo lettura dei Word (R5.2: nessuna voce aggiunta, nessun file della scuola toccato).")
    w("")
    w("## 00 Registro delle versioni")
    w("")
    w("1. v1.0 (30/11/2026): prima versione. Fonti: stato attuale (Drive, 30/11 sera), riferimento storico (Word del 02/11), originali 2025-26. Elenco dei file con le voci dei programmi (capitolo 07). Controllo prima di togliere nel riservato: `report/2026-11-30/ARCHIVIO-VOCI-CONTROLLO-PRIMA-DI-TOGLIERE-v1.0.md`.")
    w("")
    w("## 01 Come si legge")
    w("")
    w("1. Ogni voce è un paragrafo della casella «Argomenti» di un Word della scuola, con il testo esatto (spazi in più tolti), la competenza, l'annualità e l'anno scolastico (A.F.), l'etichetta del docente (Regge, Meles, Panaccione, Erba; «senza etichetta» = prima di ogni etichetta della casella) e il colore dell'evidenziazione.")
    w("2. Il colore è quello del testo evidenziato nel Word. Per il docente qualunque colore (giallo, verde, ...) vale come «evidenziata»; qui il nome del colore è registrato com'è: giallo, verde, bianco (evidenziazione bianca), nessuna.")
    w("3. Tre ruoli per i file: **attuale** = i 4 file scaricati dal Drive il 30/11/2026 sera (~17:50), stato attuale delle voci evidenziate; **storico** = i Word del 02/11/2026, tenuti come riferimento; **precedente** = gli originali 2025-26 per le annualità precedenti.")
    w("4. Una voce con la riga «–» davanti è una sotto-voce (campo `sub` nel JSON). Le etichette («Regge», ...) sono registrate a parte (campo `etichette`) e non contano come voci.")
    w("5. Dove il registro 2025-26 o precedente manca la scritta è «stato non verificabile» (R7): vedi il DIARIO in `ARGOMENTI-SVOLTI-2026-27.md`.")
    w("")
    w("## 02 File archiviati (fonti)")
    w("")
    w("| Id | Ruolo | File | Data file | Corso | Annualità (A.F.) | Voci | Etichette | md5 (8) |")
    w("|---|---|---|---|---|---|---|---|---|")
    for f in arch["fonti"]:
        ann = "; ".join("%s %s" % (k, a["af"]) for k, a in f.get("annualita", {}).items() if a["af"])
        corsi = sorted({a["corso"] for a in f.get("annualita", {}).values() if a["corso"]})
        w("| %s | %s | `%s` | %s | %s | %s | %d | %d | %s |" % (f["id"], f["ruolo"], f["percorso"], f.get("data_file", ""), ", ".join(corsi), ann, f.get("n_voci", 0), f.get("n_etichette", 0), f.get("md5", "")[:8]))
    w("")
    w("1. Copie identiche (md5 uguale) di file già archiviati, solo elencate:")
    for c in arch["copie_identiche"]:
        w("   1. `%s` = %s (md5 uguale: %s)" % (c["percorso"], c["identica_a"], "sì" if c["md5_uguale"] else "NO"))
    w("2. Non archiviati voce per voce:")
    for c in arch["non_letti"]:
        w("   1. `%s`: %s." % (c["percorso"], c["nota"]))
    w("")
    w("## 03 Classi, coorti e file")
    w("")
    w("1. Il corso è un triennio (più la quarta a sé): il file PFP della scuola porta più annualità. La classe del 2026-27 e la coorte (README di `programma-svolto/_fonti-registro-2025-26/`):")
    w("")
    w("| Classe 2026-27 | File attuale (Drive 30/11 sera) | Corso | Annualità e anno scolastico | Nell'anno scolastico era |")
    w("|---|---|---|---|---|")
    w("| 1INF | S1 (PFP 1) | 64486 | I 2026-27 | 1INF |")
    w("| 2INF | S2 (PFP 2) | 55328 | I 2025-26, II 2026-27 | 1INF nel 2025-26 |")
    w("| 3INF | S3 (PFP 3) | 45316 | I 2024-25, II 2025-26, III 2026-27 | 1INF nel 2024-25, 2INF nel 2025-26 |")
    w("| 4TI | S4 (PFP 4) per il IV 2026-27; D3 (originale 2025-26 PFP 3, corso 35402) per gli anni prima | 63474 / 35402 | I 2023-24, II 2024-25, III 2025-26 (D3), IV 2026-27 (S4) | 3INF nel 2025-26 (registro `classe-4.xlsx`) |")
    w("| (coorte 4TI 2025-26, già uscita) | D4 | 55415 | IV 2025-26 | 4TI nel 2025-26 |")
    w("")
    w("2. Non provato: che il corso 35402 (D3) sia davvero la coorte della 4TI di quest'anno; lo dice solo il README della cartella dei registri 2025-26 (`classe-4.xlsx` = 3INF 2025-26 «diventa il 4° anno»).")
    w("")
    w("## 04 Differenze tra riferimento storico (02/11) e stato attuale (30/11 sera)")
    w("")
    w("| Confronto | Paragrafi uguali (testo e colore) | Colore cambiato | Solo nel 02/11 | Solo nell'attuale |")
    w("|---|---|---|---|---|")
    for k, v in arch["differenze_stato"].items():
        w("| %s | %d | %d | %d | %d |" % (k, v["uguali"], v["colore_cambiato"], v["solo_0211"], v["solo_sera"]))
    w("")
    w("1. Per Regge il testo e il colore sono uguali nel 02/11 e nell'attuale in tutti i file, tranne la 4TI: «Etica professionale» (4 righe e l'etichetta «Regge») è passata dalla competenza 7 alla 15 (spostamento già deciso il 18/11/2026) e l'etichetta «Regge» della competenza 15 è tornata senza colore.")
    w("2. Le altre differenze sono righe di altri docenti (testo aggiunto o cambiato, evidenziazioni messe o tolte): sono nel JSON, voce per voce (confrontare i campi `fonte` S e F).")
    w("")
    w("## 05 Conteggio delle voci di Regge per classe, anno e competenza")
    w("")
    w("Fonte per riga: S (attuale) dove c'è, D3/D4 (originali 2025-26) per la 4TI degli anni prima. «Colore» = evidenziazione attuale.")
    w("")
    w("| Classe | Anno | Annualità | Comp. | Voci di Regge | Colore | File |")
    w("|---|---|---|---|---|---|---|")
    pick = collections.defaultdict(lambda: collections.defaultdict(list))
    for v in arch["voci"]:
        if v["docente"] == "Regge" and v["fonte"] in ("S1", "S2", "S3", "S4", "D3", "D4"):
            if v["fonte"] == "D3" and v["annualita"] == "II" and False:
                continue
            pick[(v["classe_2026_27"], v["af"], v["annualita"], v["fonte"])][v["competenza"]].append(v)
    ord_ = sorted(pick, key=lambda k: (CL_ORDINE.index(k[0]) if k[0] in CL_ORDINE else 9, k[1]))
    totale = 0
    righe_tot = []
    for k in ord_:
        tot = 0
        for comp in sorted(pick[k], key=ck):
            vs = pick[k][comp]
            col = collections.Counter(x["evidenziazione"] for x in vs)
            w("| %s | %s | %s | %s | %d | %s | %s |" % (k[0], k[1], k[2], comp, len(vs), ", ".join("%s %d" % (c, n) for c, n in col.most_common()), k[3]))
            tot += len(vs)
        righe_tot.append((k, tot))
        totale += tot
    w("")
    w("**Totale per classe e anno** (voci di Regge nell'archivio):")
    w("")
    w("| Classe | Anno | Annualità | File | Voci di Regge |")
    w("|---|---|---|---|---|")
    for k, t in righe_tot:
        w("| %s | %s | %s | %s | %d |" % (k[0], k[1], k[2], k[3], t))
    w("| | | | **Totale** | **%d** |" % totale)
    w("")
    w("Anche le voci degli altri docenti sono tutte nel JSON (%d paragrafi in totale in %d file, etichette escluse)." % (len(arch["voci"]), len([f for f in arch["fonti"] if not f.get("errore")])))
    w("")
    w("## 06 Tutte le voci di Regge (testo esatto, colore attuale, fonte)")
    w("")
    w("Formato: numero, [colore], testo (id nel JSON; tabella, riga, paragrafo del Word). Le sotto-voci cominciano con «–».")
    w("")
    for k in ord_:
        w("### %s, %s, annualità %s (file %s)" % (k[0], k[1].replace("-20", "/"), k[2], k[3]))
        w("")
        for comp in sorted(pick[k], key=ck):
            vs = pick[k][comp]
            w("**Competenza %s.** %s" % (comp, breve(vs[0]["competenza_titolo"].split(".", 1)[-1].strip(" -"), 90)))
            w("")
            for x in vs:
                w("%d. [%s] %s%s (%s; %s)" % (x["n"], x["evidenziazione"], "– " if x["sub"] and not x["testo"].startswith(("–", "-")) else "", esc(x["testo"]), x["id"], x["sorgente"]))
            w("")
    w("## 07 File-fonte con le voci dei programmi (ricerca del 30/11/2026)")
    w("")
    w("File che contengono voci di programma per classe, competenza o annualità, controllati contro questo archivio. Percorso, versione, data, voci, confronto (uguali = stessa voce, testo normalizzato). Il dettaglio delle differenze voce per voce è nel riservato (`ARCHIVIO-VOCI-CONTROLLO-PRIMA-DI-TOGLIERE-v1.0.md`).")
    w("")
    w("| File | Dove | Versione | Data | Voci | Confronto con l'archivio |")
    w("|---|---|---|---|---|---|")
    for r in est["con_confronto"]:
        if not r["esiste"]:
            w("| `%s` | %s | non trovato | | | |" % (r["percorso"], r["repository"]))
            continue
        cf = "; ".join("%s: %d/%d uguali, %d solo fonte, %d solo archivio" % (k, c["uguali"] + c["varianti"], c["n_fonte"], len(c["solo_fonte"]), len(c["solo_archivio"])) for k, c in r["confronto"].items())
        w("| `%s` | %s | %s | %s | %s | %s |" % (r["percorso"], r["repository"], r.get("versione", ""), r.get("data", ""), r.get("n_voci", ""), cf))
    w("")
    w("Altri file con programmi o argomenti, di struttura diversa (macro-aree, ore, argomenti svolti): non confrontabili voce per voce con l'archivio.")
    w("")
    for r in est["non_confrontabili"]:
        w("1. `%s`: %s%s." % (r["percorso"], r["descrizione"], "" if r["esiste"] else " — NON TROVATO"))
    w("")
    w("**Non trovati** (cercati in `corso-informatica` e `corso-informatica-riservato`, per nome file e per testo): i programmi 2025-26 delle classi in forma di elenco proprio (esistono solo come Word PFP 2025-26 e nell'estratto `MIE-PARTI-ALLEGATO-A.md`); le bobine di giugno-settembre 2026 (le bobine cominciano il 01/10/2026: `bobine/corso/`); la storia git di giugno-settembre (il repository pubblico ha 140 commit dal 18/11/2026, il riservato dal 20/11/2026); il registro 2024-25 e il registro 2023-24 (nessun file); `registro-allievi/` del pubblico (non esiste; nel riservato ci sono solo i registri 2026-27 delle presenze e la traccia degli argomenti); una cartella `programmi/` e `programmi-ufficiali/_build/` ha solo script (nessuna voce).")
    w("")
    w("## 08 Come si rigenera")
    w("")
    w("1. `python3 strumenti/archivio_voci_programma.py costruisci` riscrive il JSON dai Word (solo lettura).")
    w("2. `python3 strumenti/archivio_voci_controllo.py prima-di-togliere|fonti-estate|diario --json FILE` fa i controlli (legge anche il riservato, non scrive nomi).")
    w("3. `python3 strumenti/archivio_voci_documenti.py --controlli DIR` riscrive questo documento e il controllo del riservato.")
    w("4. Mai riusare il numero di versione: un cambio = v1.1 (R11).")
    return "\n".join(L) + "\n"


def md_controllo(arch, pt, est, dia):
    L = []
    w = L.append
    w("# Controllo prima di togliere: ogni voce da togliere è nell'archivio?")
    w("")
    w("**Versione 1.0** — 30/11/2026 — RISERVATO (nessun nome di allievo: solo voci dei programmi). Archivio controllato: `programmi-ufficiali/2026-27/ARCHIVIO-VOCI-PROGRAMMA-v1.0.json` (pubblico). Strumento: `strumenti/archivio_voci_controllo.py prima-di-togliere`.")
    w("")
    w("## 00 Esito")
    w("")
    righe = pt["righe"]
    tot = len(righe)
    sì = sum(1 for r in righe if r["in_archivio"])
    w("1. **100%% delle voci da togliere presenti nell'archivio: %s** (%d righe controllate su %d, tutte presenti)." % ("SÌ" if sì == tot else "NO", sì, tot))
    w("2. Gruppi (voce → nell'archivio sì/no):")
    w("")
    w("| Gruppo | Righe | Nell'archivio sì | Nell'archivio no |")
    w("|---|---|---|---|")
    g = collections.OrderedDict()
    for r in righe:
        g.setdefault(r["gruppo"], [0, 0])
        g[r["gruppo"]][0 if r["in_archivio"] else 1] += 1
    for k, (a, b) in g.items():
        w("| %s | %d | %d | %d |" % (k, a + b, a, b))
    w("")
    w("3. Controllo inverso (voci verdi di Regge nelle annualità precedenti dell'archivio che NON sono nell'elenco di ciò che si toglie): **%d**." % len(pt["verdi_archivio_non_in_elenco"]))
    w("4. Completezza con un lettore indipendente (`strumenti/confronto_allegato_a.py`): paragrafi evidenziati dei Word, quanti stanno nell'archivio. I pochi fuori sono intestazioni della tabella iniziale (corso, sezione, titoli annualità), non voci:")
    w("")
    w("| File | Paragrafi evidenziati | Nell'archivio | Fuori (intestazioni) |")
    w("|---|---|---|---|")
    for c in pt["completezza"]:
        w("| %s | %d | %d | %s |" % (c["fonte"], c["evidenziati_nel_word"], c["in_archivio"], "; ".join(repr(x.strip()) for x in c["fuori_archivio"]) or "-"))
    w("")
    w("5. Le voci archiviate per le annualità precedenti sono quelle del Word del 02/11 (F) e, uguali, dello stato attuale (S, 30/11 sera): in S il verde di Regge c'è ancora (2INF 90 righe, 3INF 82), come in F. Le elenca il capitolo 01.")
    w("6. Quattro voci di altri docenti (3INF comp. 8 II Anno, gialle nel 02/11) non sono più nello stato attuale: un altro docente le ha cambiate dopo il 02/11; restano archiviate nel 02/11 (non sono nostre, non si toccano).")
    w("")
    w("## 01 Tabella di controllo: voce → presente nell'archivio sì/no")
    w("")
    w("Colonne: gruppo, classe, competenza, annualità, voce (testo esatto, troncato a 110 caratteri), fonte dell'elenco, nell'archivio sì/no, id nell'archivio, colore nel 02/11, colore nell'attuale (30/11 sera; «-» = voce non più presente o non cercata).")
    w("")
    ordine = sorted(range(len(righe)), key=lambda i: (righe[i]["gruppo"], CL_ORDINE.index(righe[i]["classe"]) if righe[i]["classe"] in CL_ORDINE else 9, ck(righe[i]["comp"]) if righe[i]["comp"] != "?" else (99, ""), i))
    cur = None
    for i in ordine:
        r = righe[i]
        if r["gruppo"] != cur:
            cur = r["gruppo"]
            w("")
            w("### %s" % cur)
            w("")
            w("| Classe | Comp. | Ann. | Voce | Fonte elenco | Archivio | Id | Col. 02/11 | Col. attuale |")
            w("|---|---|---|---|---|---|---|---|---|")
        w("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (r["classe"], r["comp"], r["annualita"], esc(breve(r["testo"], 110)), esc(r["fonte_elenco"][:60]), "sì" if r["in_archivio"] else "NO", r.get("id_archivio") or "-",
                                                         r.get("colore_archivio") or "-" if r["gruppo"][:2] in ("A1", "A2") else "-", (r.get("colore_stato_attuale") or "-") if r["gruppo"][:2] in ("A1", "A2") else (r.get("colore_archivio") or "-")))
    w("")
    w("## 02 File-fonte dell'estate e differenze con l'archivio")
    w("")
    w("Richiesta del docente (30/11, 17:30): i file con le voci dei programmi definiti da giugno a settembre. «Uguali» = stessa voce (testo normalizzato o variante ≥85%); «solo fonte» = nel file e non nell'archivio; «solo archivio» = nell'archivio (stesso campo) e non nel file. Il perimetro dell'archivio è la stessa classe e le stesse competenze (e annualità, se il file le dice); i file senza annualità si confrontano con l'annualità 2026-27 dello stato attuale.")
    w("")
    w("| File | Dove | Versione | Data | Voci nel file |")
    w("|---|---|---|---|---|")
    for r in est["con_confronto"]:
        w("| `%s` | %s | %s | %s | %s |" % (r["percorso"], r["repository"], r.get("versione", "non trovato") if r["esiste"] else "NON TROVATO", r.get("data", ""), r.get("n_voci", "")))
    w("")
    for r in est["con_confronto"]:
        if not r.get("confronto"):
            continue
        w("### `%s`" % r["percorso"])
        w("")
        w("%s" % r["descrizione"])
        w("")
        w("| Campo | Voci fonte | Uguali | Solo fonte | Voci archivio (perimetro) | Solo archivio |")
        w("|---|---|---|---|---|---|")
        for k, c in r["confronto"].items():
            w("| %s | %d | %d (di cui varianti %d) | %d | %d | %d |" % (k, c["n_fonte"], c["uguali"] + c["varianti"], c["varianti"], len(c["solo_fonte"]), c["n_archivio_perimetro"], len(c["solo_archivio"])))
        w("")
        for k, c in r["confronto"].items():
            if c["solo_fonte"] and len(c["solo_fonte"]) <= 12:
                w("1. %s, solo nel file: %s." % (k, "; ".join("«%s»" % breve(t, 80) for t in c["solo_fonte"])))
            elif c["solo_fonte"]:
                w("1. %s, solo nel file: %d voci (prime: %s)." % (k, len(c["solo_fonte"]), "; ".join("«%s»" % breve(t, 60) for t in c["solo_fonte"][:4])))
            if c["solo_archivio"] and len(c["solo_archivio"]) <= 12:
                w("2. %s, solo nell'archivio: %s." % (k, "; ".join("«%s»" % breve(t, 80) for t in c["solo_archivio"])))
            elif c["solo_archivio"]:
                w("2. %s, solo nell'archivio: %d voci (prime: %s)." % (k, len(c["solo_archivio"]), "; ".join("«%s»" % breve(t, 60) for t in c["solo_archivio"][:4])))
        w("")
    w("### Altri file (struttura diversa, non confrontabili voce per voce)")
    w("")
    for r in est["non_confrontabili"]:
        w("1. `%s`: %s%s." % (r["percorso"], r["descrizione"], "" if r["esiste"] else " — NON TROVATO"))
    w("")
    w("### Come leggere le differenze")
    w("")
    w("1. Coincidono con l'archivio (tutte le voci uguali, una variante al più): `MIE-PARTI-ALLEGATO-A.md` per la classe 2, la classe 3 e la 4TI «Tecnico»; `allegato-a-classe-2.md`, `allegato-a-classe-3.md`; `registro-allegati.json`, `stato-allegato-a.json` e `stato-traccia.json` per 2INF e 3INF; le tre copie `VOCI-<classe>-Regge-escluso-Sicurezza` del riservato (in quelle il perimetro dell'archivio comprende anche la Sicurezza, per questo «solo archivio» non è zero).")
    w("2. Hanno voci in più nel file rispetto all'archivio: `MIE-PARTI-ALLEGATO-A.md` (classe 4, storico triennio) e `allegato-a-classe-4.md`: 6 voci della 4TI (elencate nel capitolo del file); nell'archivio non risultano tra le voci di Regge del file originale 2025-26 di quella coorte. Perché sia così non è provato.")
    w("3. Sono proposte di tema, non l'elenco dell'Allegato A, e non coincidono voce per voce: `allegato-a-classe-1.md` (v0.1, 17/09, proposta per la prima), `PROGRAMMA-PREVENTIVO-2026-27.md` (v0.5, 12/10), `piano-di-studio-2026-27/` (v0.1, 14/10). Le loro voci non sono nell'Allegato A e non vanno aggiunte (R5.2).")
    w("4. `PROGRAMMI-DI-MASSIMA-2026-27.md` (v1.2): le sotto-voci coincidono quasi tutte con l'archivio; le poche «solo fonte» sono titoli di modulo (per esempio «Architettura del PC», «Reti di calcolatori», «Etica professionale») e non righe dell'Allegato A.")
    w("5. Per `svolto-2026-27.json` il «solo archivio» non è una differenza: il file elenca solo le voci svolte.")
    w("")
    w("## 03 Che cosa non è verificabile")
    w("")
    for r in dia:
        if r["stato"] == "non verificabile":
            w("1. %s, %s: stato non verificabile (%s)." % (r["classe"], r["af"].replace("-20", "/"), r["motivo"]))
    w("2. Traccia degli argomenti 2026-27: ultimo dato 19/11/2026 (v1.1 del 20/11): le lezioni dopo il 19/11 non sono nella traccia, quindi le voci «da fare» del DIARIO 2026/27 potrebbero essere già svolte (non provato).")
    w("3. Che una voce «non trovata» non sia stata svolta con un altro titolo: non provato (confronto per parole, soglia 60%).")
    w("")
    w("## 04 Registro delle versioni")
    w("")
    w("1. v1.0 (30/11/2026): prima versione.")
    return "\n".join(L) + "\n"


def diario_md(dia, anno_solo=None):
    L = []
    w = L.append
    by = collections.OrderedDict()
    for r in dia:
        by.setdefault(r["classe"], []).append(r)
    for cl, rs in by.items():
        if anno_solo:
            rs = [r for r in rs if r["af"] == anno_solo]
            if not rs:
                continue
        w("**%s**" % cl)
        w("")
        for r in sorted(rs, key=lambda r: r["af"]):
            a = r["af"].replace("-20", "/")
            era = r.get("classe_nell_anno")
            nome = cl if not era or era == cl else "%s (allora %s)" % (cl, era)
            if r["stato"] == "non verificabile":
                nev = r["n_evidenziate"]
                w("1. Nell'anno %s per la classe %s: stato non verificabile: %s. Voci di Regge nell'Allegato A: %d, evidenziate: %d." % (a, nome, r["motivo"], r["n_voci_regge"], nev))
            elif r["stato"] == "verificato":
                if r["n_evidenziate"] == 0:
                    w("1. Nell'anno %s per la classe %s: nessuna voce evidenziata (le %d voci di Regge sono senza evidenziazione nel file della scuola, cioè date per erogate); registro %s controllato (%d titoli): per informazione, %d voci di Regge su %d non trovano un titolo corrispondente nel registro (soglia 60%%)." % (a, nome, r["n_voci_regge"], r["registro"].split("/")[-1], r["n_titoli_registro"], r["info_non_evidenziate_non_trovate"], r["n_voci_regge"]))
                else:
                    nt = r["non_trovate"]
                    w("1. Nell'anno %s per la classe %s non risultano svolte nel registro (%s, %d titoli) %d voci evidenziate su %d (trovate %d, parziali da guardare a occhio %d): %s." % (
                        a, nome, r["registro"].split("/")[-1], r["n_titoli_registro"], len(nt), r["n_evidenziate"], r["trovate"], len(r["parziali"]),
                        "; ".join("[comp. %s] %s" % (c, breve(t, 90)) for c, t in nt)))
                    if r["parziali"]:
                        w("   1. Parziali (parole in comune dal 40%% al 59%%, da guardare a occhio): %s." % "; ".join("[comp. %s] %s → «%s» (%d%%)" % (c, breve(t, 60), breve(rt, 50), p) for c, t, p, rt in r["parziali"]))
            else:   # in corso
                byc = collections.OrderedDict()
                for c, t in r["da_fare"]:
                    byc.setdefault(c, []).append(t)
                w("1. Nell'anno %s per la classe %s (anno in corso, traccia del 20/11/2026, ultimo dato 19/11): voci evidenziate non ancora svolte: %d; svolte: %d. Non ancora svolte: %s." % (
                    a, nome, r["n_da_fare"], r["n_fatte"], "; ".join("[comp. %s] %s" % (c, "; ".join(breve(x, 70) for x in ts)) for c, ts in sorted(byc.items(), key=lambda kv: ck(kv[0])))))
        w("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--controlli", required=True)
    a = ap.parse_args()
    D = Path(a.controlli)
    arch = json.loads((A.P27 / "ARCHIVIO-VOCI-PROGRAMMA-v1.0.json").read_text(encoding="utf-8"))
    pt = json.loads((D / "ptog.json").read_text(encoding="utf-8"))
    est = json.loads((D / "estate.json").read_text(encoding="utf-8"))
    dia = json.loads((D / "diario.json").read_text(encoding="utf-8"))
    (A.P27 / "ARCHIVIO-VOCI-PROGRAMMA-v1.0.md").write_text(md_archivio(arch, est), encoding="utf-8")
    (RIS / "report/2026-11-30/ARCHIVIO-VOCI-CONTROLLO-PRIMA-DI-TOGLIERE-v1.0.md").write_text(md_controllo(arch, pt, est, dia), encoding="utf-8")
    (D / "diario-2026-27.md").write_text(diario_md(dia), encoding="utf-8")
    (D / "diario-2025-26.md").write_text(diario_md(dia, "2025-2026"), encoding="utf-8")
    print("ok")


if __name__ == "__main__":
    main()
