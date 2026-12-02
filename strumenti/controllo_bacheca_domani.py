#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controllo bacheca «Domani» v1.1 (02/12/2026, errore #444, controllo A).

La bacheca mostrava ancora «Domani: proposte da scegliere» a lezione gia' fatta. Questo controllo legge il sorgente della
bacheca nel riservato (bacheca/bacheca-sorgente.json), prende i blocchi di domani_classi con giorno <= oggi (Europe/Rome)
SENZA il campo «svolta» e con proposte non vuote, e li confronta con ARGOMENTI-SVOLTI-2026-27.md e FIRME-REGISTRO-2026-27.md:
se per quel giorno e quella classe c'e' un argomento svolto o una sezione firme che nomina la classe, ROSSO (blocco e fonte,
file e riga); altrimenti VERDE. In piu (v1.1): ROSSO se una riga con stato «risposta-pronta» non ha ne url ne docs. Non scrive niente e non stampa nomi di allievi.
Uso: python3 strumenti/controllo_bacheca_domani.py [--sorgente FILE] [--oggi AAAA-MM-GG]
Esce 0 se VERDE, 1 se ROSSO, 2 se il sorgente non si legge."""
import argparse, datetime, json, os, re, sys
PUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RIS = os.path.join(os.path.dirname(PUB), "corso-informatica-riservato")
SORGENTE = os.path.join(RIS, "bacheca", "bacheca-sorgente.json")

def oggi_roma():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("Europe/Rome")).date().isoformat()
    except Exception:
        return datetime.date.today().isoformat()

def fonti(pub, giorno, classe):
    g, m, a = giorno[8:10], giorno[5:7], giorno[:4]
    data = "%s/%s/%s" % (g, m, a)
    out = []
    f = os.path.join(pub, "ARGOMENTI-SVOLTI-2026-27.md")
    if os.path.exists(f):
        for n, r in enumerate(open(f, encoding="utf-8"), 1):
            if r.startswith("|") and data in r.split("|")[1] and classe in r and "previsto, da aggiornare" not in r:
                out.append("ARGOMENTI-SVOLTI-2026-27.md riga %d" % n)
    f = os.path.join(pub, "FIRME-REGISTRO-2026-27.md")
    if os.path.exists(f):
        dentro = False
        for n, r in enumerate(open(f, encoding="utf-8"), 1):
            if r.startswith("## "):
                dentro = data in r
            elif dentro and classe in r:
                out.append("FIRME-REGISTRO-2026-27.md riga %d (sezione del %s)" % (n, data))
    return out

def controlla(sorgente=SORGENTE, oggi=None, pub=PUB):
    oggi = oggi or oggi_roma()
    d = json.load(open(sorgente, encoding="utf-8"))
    rossi, n = [], 0
    for c in d.get("domani_classi", []):
        for b in c.get("blocchi", []):
            if b.get("giorno", "9999") > oggi or "svolta" in b or not b.get("proposte"):
                continue
            n += 1
            for fonte in fonti(pub, b["giorno"], b.get("classe") or c.get("classe", "")):
                rossi.append("blocco %s (%s %s): senza «svolta» ma svolto, fonte %s" % (b.get("id"), b.get("classe"), b["giorno"], fonte))
    # controllo A2 (02/12/2026, ordine di Nicola): ogni riga «risposta-pronta» deve avere il bottone «Apri la risposta»,
    # cioe un url o dei docs drive.google.com; altrimenti ROSSO (la riga dice «pronta» ma non c'e niente da aprire)
    for chiave in ("attivita", "consegne"):
        for r in d.get(chiave, []):
            if r.get("stato") == "risposta-pronta" and not (str(r.get("url") or "").strip() or r.get("docs")):
                rossi.append("riga %s #%s (%s): stato «risposta-pronta» senza url né docs (manca il bottone «Apri la risposta»)" % (r.get("id"), r.get("num"), chiave))
    return rossi, n, oggi

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sorgente", default=SORGENTE)
    p.add_argument("--oggi")
    a = p.parse_args()
    try:
        rossi, n, oggi = controlla(a.sorgente, a.oggi)
    except Exception as e:
        print("GIALLO: sorgente bacheca non letto (%s)" % type(e).__name__); return 2
    if rossi:
        print("ROSSO: bacheca non coerente (oggi %s):" % oggi)
        for r in rossi: print("  - " + r)
        return 1
    print("VERDE: bacheca «Domani» coerente (oggi %s, %d blocchi passati con proposte e senza svolta, nessuno svolto; ogni riga «risposta-pronta» ha il suo link)" % (oggi, n))
    return 0

if __name__ == "__main__":
    sys.exit(main())
