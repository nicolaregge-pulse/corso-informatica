#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Confronto PRIMA/DOPO di un file Allegato A (PFP) della scuola, versione 1.0 (30/11/2026, ordine del docente).

Serve alla procedura di `COME-SI-AGGIORNA-ALLEGATO-A.md` v1.6 (passi 3 e 4): si scarica il file della scuola PRIMA di toccarlo
(copia «PRIMA»), si modifica online solo il colore delle righe di Regge, si riscarica («DOPO») e si confronta paragrafo per paragrafo.

Che cosa dice:
  1. se il TESTO è identico (ogni paragrafo, nello stesso ordine, carattere per carattere; spazi finali ignorati);
  2. quante righe hanno cambiato colore (evidenziazione), per tipo di cambio (giallo, verde, nessuno, altro);
  3. quante di queste stanno nel blocco di Regge (dalla riga «Regge» fino all'etichetta di un altro docente o alla fine della casella:
     sono le «righe nostre») e quante FUORI (se ce ne sono: il confronto fallisce, qualcuno ha toccato righe non nostre);
  4. se il testo differisce: elenca le differenze (paragrafi aggiunti, tolti, cambiati), cioè il lavoro di un altro docente o un errore nostro.
Verdetto: «TESTO IDENTICO, cambiati solo i colori di N righe nostre» (uscita 0) oppure l'elenco delle differenze (uscita 1).
Non legge i nomi degli allievi, non scrive niente, non tocca Drive. Il confronto dei colori guarda l'evidenziazione delle parti di testo.
Modalità «riferimento vs fresca» (passo 1 della procedura, ordine del docente 30/11/2026 ore 16:42): PRIMA di toccare il Doc si riscarica il file
della scuola («fresca») e lo si confronta con la copia di riferimento usata per i conti. Qualunque differenza è di ALTRI (noi non abbiamo ancora
toccato niente): lo strumento elenca ogni riga cambiata da altri, testo e colore, con il nome della modifica, e dice «NESSUNA modifica di altri».
Uso: python3 strumenti/confronto_allegato_a.py PRIMA.docx DOPO.docx [--json] [--max N]
     python3 strumenti/confronto_allegato_a.py --riferimento RIFERIMENTO.docx FRESCA.docx [--json] [--max N]
Uscite: 0 = testo identico e colori cambiati solo nelle righe nostre (anche zero); 1 = differenze; 2 = uso sbagliato.
"""
import json, sys, difflib, collections
import docx
from docx.enum.text import WD_COLOR_INDEX as W
from docx.oxml.ns import qn

ETICHETTE_ALTRI = {"Meles", "Panaccione", "Erba"}   # COME-SI-AGGIORNA-ALLEGATO-A.md 03.2
NOSTRA = "Regge"
NOMI = {None: "nessuno", W.YELLOW: "giallo", W.BRIGHT_GREEN: "verde", W.GREEN: "verde"}


def _colore(p):
    cs = {r.font.highlight_color for r in p.runs if r.text.strip()}
    if not cs:
        return "vuoto"
    if len(cs) > 1:
        return "misto"
    return NOMI.get(next(iter(cs)), "altro")


def leggi(path):
    """lista di paragrafi in ordine di documento: dict(testo, colore, nostra, cella)"""
    d = docx.Document(path)
    out, cella_prec, nostra = [], None, False
    for p_el in d.element.body.iter(qn("w:p")):
        tc = next((a for a in p_el.iterancestors() if a.tag == qn("w:tc")), None)
        p = docx.text.paragraph.Paragraph(p_el, None)
        testo = p.text.rstrip()
        if tc is not cella_prec:
            cella_prec, nostra = tc, False
        t = testo.strip()
        if t == NOSTRA:
            nostra = True
        elif t in ETICHETTE_ALTRI:
            nostra = False
        out.append({"testo": testo, "colore": _colore(p), "nostra": nostra and tc is not None, "n": len(out)})
    return out


def confronta(prima, dopo):
    a, b = leggi(prima), leggi(dopo)
    ta, tb = [x["testo"] for x in a], [x["testo"] for x in b]
    ris = {"prima": prima, "dopo": dopo, "paragrafi_prima": len(a), "paragrafi_dopo": len(b), "testo_identico": ta == tb,
           "differenze_testo": [], "cambi_colore": collections.Counter(), "cambi_nostre": 0, "cambi_fuori": 0, "righe_fuori": [], "righe_cambiate": []}
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                x, y = a[i1 + k], b[j1 + k]
                if x["colore"] != y["colore"]:
                    ris["cambi_colore"]["%s -> %s" % (x["colore"], y["colore"])] += 1
                    ris["righe_cambiate"].append({"testo": x["testo"][:100], "da": x["colore"], "a": y["colore"], "nostra": x["nostra"] or y["nostra"], "paragrafo": x["n"] + 1})
                    if x["nostra"] or y["nostra"]:
                        ris["cambi_nostre"] += 1
                    else:
                        ris["cambi_fuori"] += 1
                        ris["righe_fuori"].append(x["testo"][:80])
        else:
            ris["differenze_testo"].append({"tipo": {"replace": "cambiato", "delete": "tolto", "insert": "aggiunto"}[tag],
                                            "prima": [t[:100] for t in ta[i1:i2]], "dopo": [t[:100] for t in tb[j1:j2]]})
    ris["cambi_colore"] = dict(ris["cambi_colore"])
    ris["ok"] = ris["testo_identico"] and ris["cambi_fuori"] == 0
    return ris


def verdetto(r, massimo=30):
    righe = []
    tot = r["cambi_nostre"] + r["cambi_fuori"]
    if r["testo_identico"]:
        dett = ", ".join("%s: %d" % (k, v) for k, v in sorted(r["cambi_colore"].items())) or "nessun cambio"
        if r["cambi_fuori"] == 0:
            righe.append("TESTO IDENTICO, cambiati solo i colori di %d righe nostre (%s)." % (r["cambi_nostre"], dett))
        else:
            righe.append("TESTO IDENTICO, ma %d righe NON nostre hanno cambiato colore (e %d nostre): %s." % (r["cambi_fuori"], r["cambi_nostre"], dett))
            for t in r["righe_fuori"][:massimo]:
                righe.append("    fuori dal blocco Regge: «%s»" % t)
    else:
        righe.append("TESTO DIVERSO: %d gruppi di differenze (paragrafi PRIMA %d, DOPO %d). Non è solo un cambio di colore: qualcuno ha scritto, oppure è stato toccato il testo."
                     % (len(r["differenze_testo"]), r["paragrafi_prima"], r["paragrafi_dopo"]))
        for d in r["differenze_testo"][:massimo]:
            righe.append("  %s: PRIMA %s | DOPO %s" % (d["tipo"], d["prima"][:3] or "-", d["dopo"][:3] or "-"))
        if len(r["differenze_testo"]) > massimo:
            righe.append("  ... altre %d differenze (usa --max)" % (len(r["differenze_testo"]) - massimo))
        righe.append("  colori cambiati nei paragrafi uguali: %d nostre, %d fuori dal blocco Regge" % (r["cambi_nostre"], r["cambi_fuori"]))
    return "\n".join(righe)


def verdetto_altri(r, massimo=30):
    """modalità riferimento vs fresca: ogni differenza è di altri docenti"""
    if r["testo_identico"] and not r["righe_cambiate"]:
        return "NESSUNA modifica di altri: testo e colori della copia fresca sono identici al riferimento. Si può procedere."
    righe = ["MODIFICHE DI ALTRI dopo il riferimento: %d gruppi di differenze nel testo, %d righe con colore cambiato. NON modificare nulla: rileggi il blocco "
             "con le differenze, rifai i conti sui blocchi da ricolorare, poi scegli di nuovo il riferimento." % (len(r["differenze_testo"]), len(r["righe_cambiate"]))]
    for d in r["differenze_testo"][:massimo]:
        righe.append("  testo %s: PRIMA %s | DOPO %s" % (d["tipo"], d["prima"][:3] or "-", d["dopo"][:3] or "-"))
    if len(r["differenze_testo"]) > massimo:
        righe.append("  ... altre %d differenze di testo (usa --max)" % (len(r["differenze_testo"]) - massimo))
    for c in r["righe_cambiate"][:massimo]:
        righe.append("  colore %s -> %s (paragrafo %d%s): «%s»" % (c["da"], c["a"], c["paragrafo"], ", riga nostra" if c["nostra"] else "", c["testo"][:70]))
    if len(r["righe_cambiate"]) > massimo:
        righe.append("  ... altre %d righe con colore cambiato (usa --max)" % (len(r["righe_cambiate"]) - massimo))
    return "\n".join(righe)


def main(argv):
    js = "--json" in argv
    altri = "--riferimento" in argv
    massimo = 30
    if "--max" in argv:
        i = argv.index("--max")
        massimo = int(argv[i + 1])
        del argv[i:i + 2]
    files = [x for x in argv if not x.startswith("--")]
    if len(files) != 2:
        print(__doc__)
        return 2
    r = confronta(files[0], files[1])
    if altri:
        r["ok"] = r["testo_identico"] and not r["righe_cambiate"]
    if js:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    elif altri:
        print("RIFERIMENTO: %s\nFRESCA:      %s" % (files[0], files[1]))
        print(verdetto_altri(r, massimo))
    else:
        print("PRIMA: %s\nDOPO:  %s" % (files[0], files[1]))
        print(verdetto(r, massimo))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
