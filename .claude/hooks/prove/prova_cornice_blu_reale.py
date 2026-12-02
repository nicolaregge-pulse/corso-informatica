#!/usr/bin/env python3
"""Prove R-A2 (testo dopo il documento: 🟦 chiude, poi cornice 🟩, mai tra due righe 🟦), errore #423, 30/11/2026.

Uso: python3 prova_cornice_blu_reale.py [trascrizione.jsonl]
Parte 1: 3 invii REALI di SendUserFile del 30/11 (testi presi dalla trascrizione vera, cognomi tolti): devono essere segnalati.
Parte 2: la trascrizione vera (se esiste): ogni SendUserFile col testo dopo; i kit rossi del 20/11 non devono dare falsi allarmi A2,
         i messaggi del 30/11 senza file non devono dare A/A2; i 3 invii del 30/11 devono dare A2.
Stampa «N/N» e i casi sbagliati.

02/12/2026 (decisione scritta di Nicola: kit colorati sospesi, resta solo la cornice verde): cm.KIT_COLORATI_SOSPESI = True, quindi
A e A2 NON scattano più: i casi «sbagliati» ora si aspettano nessun errore. Con vecchio(...) (flag False) si prova che il vecchio
controllo A2 è ancora intero. I casi «giusti», i falsi allarmi e le righe sulla trascrizione vera restano identici.
"""
import importlib.util
import json
import re
import os
import sys

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ["CORSO_STATO_FORMATO"] = ""
spec = importlib.util.spec_from_file_location("cm", os.path.join(H, "controllo-messaggio.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
BLU, VERDE = "🟦" * 14, "🟩" * 14
casi = []


def caso(nome, ottenuto, atteso):
    casi.append((nome, ottenuto, atteso))


def vecchio(f):
    prec = cm.KIT_COLORATI_SOSPESI
    cm.KIT_COLORATI_SOSPESI = False
    try:
        return f()
    finally:
        cm.KIT_COLORATI_SOSPESI = prec


def codici(blocchi):
    ev = []
    for b in blocchi:
        ev.append(("text", b[1], "k%d" % len(ev)) if b[0] == "T" else ("tool", "SendUserFile", {"files": [b[1]]}, "t%d" % len(ev)))
    finale = [b[1] for b in blocchi if b[0] == "T"][-1]
    return sorted(e[0] for e in cm.analizza_formato(ev[:-1], finale))


# ---- parte 1: i 3 invii veri del 30/11 (testi ridotti, cognomi tolti)
V1 = [("T", BLU + "\n📄 **ALLEGATI A: AUDIT E COSA FARE** ⬇️"), ("F", "/r/ALLEGATI-A-AUDIT-NUOVI-v1.0.pdf"),
      ("T", BLU + "\nIl percorso che ti avevo scritto è un file mio, non si apre dal tuo computer. Ecco il documento qui sopra in PDF: toccalo e si apre.")]
V2 = [("T", BLU + "\n📄 **ALLEGATO A: REGOLE IN SINTESI** ⬇️"), ("F", "/r/ALLEGATO-A-REGOLE-SINTESI-v1.0.pdf"),
      ("T", BLU + "\nHo riletto circa 55 file sugli Allegati A e ho scritto un solo documento: 21 regole con file e riga.\n\nLa contraddizione grave è una sola.\n" + BLU)]
V3 = [("T", BLU + "\n📄 **VOTI VERIFICHE 1INF A, B, C (PROPOSTE)** ⬇️"), ("F", "/r/CORREZIONE-VERIFICHE-1INF-TUTTE-v1.0.pdf"),
      ("T", BLU + "\nSì, la tabella dei voti della verifica 1INF è il PDF qui sopra: 17 consegne con voto proposto e motivazione.\n\n**Allegati A:** audit e regole fatti.\n" + BLU)]
for n, v in (("audit Allegati A", V1), ("regole in sintesi Allegato A", V2), ("voti 1INF", V3)):
    caso("reale 30/11 %s: nessun errore A2 (kit colorati sospesi 2/12)" % n, "A2" in codici(v), False)
    caso("reale 30/11 %s: vecchio modo (flag False) segnala ancora A2" % n, "A2" in vecchio(lambda: codici(v)), True)
    giusto = [v[0], v[1], ("T", BLU + "\n" + VERDE + "\n" + v[2][1].split("\n", 1)[1].rstrip("🟦\n") + "\n" + VERDE)]
    caso("riscritto giusto (🟦 poi cornice 🟩): %s" % n, codici(giusto), [])
caso("giusto: file e solo la riga blu", codici([V3[0], V3[1], ("T", BLU)]), [])
caso("giusto: file, riga blu, cornice verde con più righe", codici([V3[0], V3[1], ("T", BLU + "\n" + VERDE + "\nUna riga.\nDue righe.\n" + VERDE)]), [])
caso("verde ma chiude con blu: nessun errore (sospesi 2/12)", "A2" in codici([V3[0], V3[1], ("T", BLU + "\n" + VERDE + "\nUna riga.\n" + VERDE + "\n" + BLU)]), False)
caso("testo semplice dopo la riga blu: nessun errore (sospesi 2/12)", "A2" in codici([V3[0], V3[1], ("T", BLU + "\nSolo testo.")]), False)
caso("verde senza riga blu di chiusura: nessun errore (sospesi 2/12)", "A" in codici([V3[0], V3[1], ("T", VERDE + "\nTesto.\n" + VERDE)]), False)
ROSSO = "🟥" * 14
caso("kit rosso: dopo il file 🟦 e riga rossa, nessun A2", codici([("T", ROSSO + "\n**TITOLO**\n```\nx\n```\n**OGGETTO**\n```\ny\n```\n" + BLU + "\n📄 DOC ⬇️"), ("F", "/r/a.pdf"),
                                                                 ("T", BLU + "\n" + ROSSO)]), [])

# ---- parte 2: trascrizione vera
tr = sys.argv[1] if len(sys.argv) > 1 else "/root/.claude/projects/-home-user/b09df496-825b-5f09-8a08-1a0a65c53666.jsonl"
if os.path.exists(tr):
    righe = []
    for r in open(tr, encoding="utf-8"):
        try:
            righe.append(json.loads(r))
        except Exception:
            righe.append({})
    rossi20, ko20, senza30, ko30, reali30 = 0, 0, 0, 0, 0
    # fine di ogni turno = indice del messaggio del docente successivo
    docenti = [i for i, d in enumerate(righe) if cm.e_messaggio_docente(d)]
    for a, b in zip(docenti, docenti[1:] + [len(righe)]):
        turno = righe[:b]
        tmp = os.path.join(os.environ.get("TMPDIR", "/tmp"), "prova-cornice-turno.jsonl")
        with open(tmp, "w", encoding="utf-8") as f:
            for d in turno:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
        ev, _ = cm.eventi_ultimo_turno(tmp)
        testi = [e for e in ev if e[0] == "text"]
        if not testi:
            continue
        giorno = ""
        for d in righe[a:b]:
            if d.get("timestamp"):
                giorno = d["timestamp"][:10]
                break
        docs = [e for e in ev if e[0] == "tool" and e[1] == "SendUserFile" and cm.documenti_del_comando(e[2])]
        err = [e[0] for e in cm.analizza_formato(ev[:-1] if ev[-1][0] == "text" else ev, testi[-1][1])]
        if giorno == "2026-11-20" and docs and any("🟥🟥" in t[1] for t in testi):
            rossi20 += 1
            ko20 += "A2" in err
        elif giorno == "2026-11-30" and not docs:
            senza30 += 1
            ko30 += ("A" in err or "A2" in err)
        elif giorno == "2026-11-30" and docs:
            reali30 += 1
            # 02/12/2026: la trascrizione è cresciuta; dopo l'introduzione di A2 (30/11 sera) i turni del 30/11 con file sono
            # anche CORRETTI (🟦, poi cornice 🟩 chiusa). Atteso: A2 se e solo se il testo dopo il file NON è nello schema.
            # Oracolo indipendente dal controllo: righe del testo subito dopo ogni file.
            sbagliato = False
            for k, x in enumerate(ev):
                if x[0] == "tool" and x[1] == "SendUserFile" and cm.documenti_del_comando(x[2]):
                    y = ev[k + 1] if k + 1 < len(ev) else None
                    rr = [q for q in (y[1].splitlines() if y and y[0] == "text" else []) if q.strip()]
                    if not rr or not re.match(r"^\s*(?:🟦\s*){3,}$", rr[0]):
                        continue  # niente testo o manca il 🟦: lo dice l'errore A, non A2
                    resto = rr[1:]
                    if resto and not (len(resto) >= 3 and re.match(r"^\s*(?:🟩\s*){3,}$", resto[0]) and re.match(r"^\s*(?:🟩\s*){3,}$", resto[-1])):
                        sbagliato = True
            caso("trascrizione vera 30/11: A2 mai (sospesi 2/12; il testo fuori schema era %s)" % sbagliato, "A2" in err, False)
    caso("trascrizione vera: turni con kit rosso del 20/11 esaminati (n>0)", rossi20 > 0, True)
    caso("trascrizione vera: 0 falsi allarmi A2 su %d turni con kit rossi del 20/11" % rossi20, ko20, 0)
    caso("trascrizione vera: 0 falsi allarmi A/A2 su %d turni del 30/11 senza file" % senza30, ko30, 0)
    caso("trascrizione vera: almeno 3 invii reali del 30/11 (trovati %d)" % reali30, reali30 >= 3, True)
else:
    print("trascrizione vera non trovata: parte 2 saltata")

if os.environ.get("CORSO_VERBOSO"):
    for n, o, a in casi:
        print("  ", "ok" if o == a else "NO", n)
giusti = sum(1 for _, o, a in casi if o == a)
for n, o, a in casi:
    if o != a:
        print("SBAGLIATO:", n, "atteso", a, "ottenuto", o)
print("%d/%d" % (giusti, len(casi)))
