#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Annualità di un file PFP (Allegato A) della scuola, versione 1.0 (30/11/2026, errore #421).

Regola (COME-SI-AGGIORNA-ALLEGATO-A.md v1.5, punto 01.9): nel file PFP della scuola le annualità precedenti e il nome «2025-2026»
sono NORMALI (il corso è un triennio unico: il file porta la I, la II e la III annualità, ognuna con il suo anno scolastico).
Mai concludere che un file è vecchio dal nome o dal codice corso: l'annualità si legge dalle TABELLE.

Che cosa fa: dato un docx PFP, legge la tabella «Annualità / A.F. / I.D. Corso / I.D. Sezione / n. int.» (prima tabella), elenca le
annualità presenti e dice quale riga è il 2026-27 (A.F. «2026-2027»), poi, per ogni etichetta di annualità delle caselle «Argomenti»
(I Anno, II Anno, III Anno, IV Anno), conta le righe, il giallo e il verde, e dove sta il 2026-27 (la casella di quella annualità).
Non giudica mai «file vecchio»: dice solo i fatti; se manca la riga 2026-27 lo dice come «questo file non ha il 2026-27» (coorte che
non lo ha, oppure riga non ancora scritta dalla scuola) e se la riga c'è ma i codici sono vuoti lo dice come «codici 2026-27 vuoti».
Non stampa mai i nomi degli allievi (non li legge).
Uso: python3 strumenti/annualita_pfp.py FILE.docx [FILE2.docx ...] [--json]
"""
import json, re, sys, os
import docx
from docx.enum.text import WD_COLOR_INDEX as W

ANNO_CORRENTE = "2026-2027"
RX_ETICHETTA = re.compile(r"^(I{1,3}|IV)\s*[Aa]nn", re.I)


def _colore(p):
    cs = {r.font.highlight_color for r in p.runs if r.text.strip()}
    if not cs:
        return "."
    if len(cs) > 1:
        return "misto"
    c = next(iter(cs))
    return {None: "-", W.YELLOW: "Y", W.BRIGHT_GREEN: "G", W.GREEN: "G"}.get(c, "?")


def _celle_riga0(t):
    viste, out = set(), []
    for r in t.rows:
        for c in r.cells:
            if c._tc not in viste:
                viste.add(c._tc)
        out.append([c.text.strip() for c in r.cells])
    return out


def leggi(path):
    d = docx.Document(path)
    righe = _celle_riga0(d.tables[0])
    if not righe or not righe[0] or "Annualit" not in righe[0][0]:
        return {"file": os.path.basename(path), "errore": "la prima tabella non è «Annualità»: file non riconosciuto come PFP"}
    annualita = []
    for r in righe[1:]:
        if len(r) >= 2 and r[0].strip():
            annualita.append({"annualita": r[0], "anno_scolastico": r[1], "corso": (r[2] if len(r) > 2 else "").strip(),
                              "sezione": (r[3] if len(r) > 3 else "").strip(), "n_int": (r[4] if len(r) > 4 else "").strip()})
    riga = next((a for a in annualita if ANNO_CORRENTE in a["anno_scolastico"]), None)
    # caselle «Argomenti»: etichetta di annualità -> righe, giallo, verde
    per_et = {}
    for t in d.tables:
        viste, celle = set(), []
        for r in t.rows:
            c = r.cells[0]
            if c._tc not in viste:
                viste.add(c._tc)
                celle.append(c)
        if not any(c.text.strip() == "Argomenti" for c in celle):
            continue
        dopo = False
        for c in celle:
            if c.text.strip() == "Argomenti":
                dopo = True
                continue
            if dopo and c.paragraphs:
                m = RX_ETICHETTA.match(c.paragraphs[0].text.strip())
                if not m:
                    continue
                et = m.group(1).upper()
                righe_c = [p for p in c.paragraphs[1:] if p.text.strip()]
                e = per_et.setdefault(et, {"righe": 0, "giallo": 0, "verde": 0})
                e["righe"] += len(righe_c)
                e["giallo"] += sum(1 for p in righe_c if _colore(p) == "Y")
                e["verde"] += sum(1 for p in righe_c if _colore(p) == "G")
    out = {"file": os.path.basename(path), "annualita": annualita, "contenuto_per_annualita": per_et}
    if riga is None:
        out["riga_2026_27"] = None
        out["verdetto"] = ("nessuna riga con anno scolastico %s: il file porta solo le annualità %s; non è un errore del nome o del codice, "
                           "è una coorte che non ha il 2026-27 in questo file" % (ANNO_CORRENTE, ", ".join("%s (%s)" % (a["annualita"], a["anno_scolastico"]) for a in annualita)))
    else:
        et = riga["annualita"].upper()
        c = per_et.get(et, {"righe": 0, "giallo": 0, "verde": 0})
        out["riga_2026_27"] = dict(riga, casella_argomenti="%s Anno" % et, righe_nelle_caselle=c["righe"], giallo=c["giallo"], verde=c["verde"])
        vuoti = " (codici corso/sezione 2026-27 VUOTI nella tabella)" if not (riga["corso"] and riga["sezione"]) else ""
        out["verdetto"] = ("il 2026-27 è l'annualità %s (anno scolastico %s, corso %s, sezione %s)%s: le sue righe stanno nelle caselle «%s Anno» "
                           "(%d righe, %d gialle, %d verdi); le altre annualità del file (%s) sono normali"
                           % (et, riga["anno_scolastico"], riga["corso"] or "-", riga["sezione"] or "-", vuoti, et, c["righe"], c["giallo"], c["verde"],
                              ", ".join("%s %s" % (a["annualita"], a["anno_scolastico"]) for a in annualita if a is not riga) or "nessuna"))
    return out


def main(argv):
    js = "--json" in argv
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    ris = [leggi(f) for f in files]
    if js:
        print(json.dumps(ris, ensure_ascii=False, indent=1))
    else:
        for r in ris:
            print("%s: %s" % (r["file"], r.get("errore") or r["verdetto"]))
            for et, c in sorted(r.get("contenuto_per_annualita", {}).items()):
                print("    %s Anno: %d righe, %d gialle, %d verdi" % (et, c["righe"], c["giallo"], c["verde"]))
    return 0 if all("errore" not in r for r in ris) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
