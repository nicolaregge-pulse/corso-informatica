#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Confronto PRIMA/DOPO di un file Allegato A (PFP) della scuola, versione 1.1 (30/11/2026, ordine del docente).

v1.1 (30/11/2026, 17:20): NUOVA modalità `--attese ATTESE.json` (procedura COME-SI-AGGIORNA-ALLEGATO-A.md v1.7): il DOPO deve avere il testo
identico e le sole righe attese (elenco in input) passate da «evidenziata» (qualunque colore: giallo, verde, altro) a «senza evidenziazione»;
nessun'altra riga ricolorata, nessuna riga di altri docenti toccata, nessuna riga attesa rimasta evidenziata. Il confronto dei colori guarda anche
lo sfondo (w:shd) delle parti di testo. Le modalità PRIMA/DOPO e --riferimento restano com'erano (v1.0).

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
     python3 strumenti/confronto_allegato_a.py --attese ATTESE.json PRIMA.docx DOPO.docx [--json] [--max N]
     python3 strumenti/confronto_allegato_a.py --riferimento RIFERIMENTO.docx FRESCA.docx [--json] [--max N]
Uscite: 0 = testo identico e colori cambiati solo nelle righe nostre (anche zero) [con --attese: esattamente le righe attese]; 1 = differenze; 2 = uso sbagliato.
"""
import json, re, sys, difflib, collections
import docx
from docx.enum.text import WD_COLOR_INDEX as W
from docx.oxml.ns import qn

ETICHETTE_ALTRI = {"Meles", "Panaccione", "Erba"}   # COME-SI-AGGIORNA-ALLEGATO-A.md 03.2
NOSTRA = "Regge"
NOMI = {None: "nessuno", W.YELLOW: "giallo", W.BRIGHT_GREEN: "verde", W.GREEN: "verde"}


RX_COMP = re.compile(r"^(\d+)\.\s")
RX_ANNO = re.compile(r"^(I{1,3}|IV)\s*Anno", re.I)
SHD_NOMI = {"FFFF00": "giallo", "00FF00": "verde"}


def _colore(p):
    """colore dell'evidenziazione delle parti di testo del paragrafo: nessuno, giallo, verde, altro, misto, vuoto.
    Conta anche lo sfondo w:shd di una parte di testo (come lo scrive Google Docs): FFFF00 = giallo, 00FF00 = verde, altro = «altro»."""
    cs = set()
    for r in p.runs:
        if not r.text.strip():
            continue
        c = r.font.highlight_color
        if c is None:
            shd = r._r.rPr.find(qn("w:shd")) if r._r.rPr is not None else None
            fill = (shd.get(qn("w:fill")) or "").upper() if shd is not None else ""
            if fill and fill not in ("AUTO", "FFFFFF"):
                cs.add("shd:" + fill)
                continue
        cs.add(c)
    if not cs:
        return "vuoto"
    if len(cs) > 1:
        return "misto"
    c = next(iter(cs))
    if isinstance(c, str):
        return SHD_NOMI.get(c[4:], "altro")
    return NOMI.get(c, "altro")


def leggi(path):
    """lista di paragrafi in ordine di documento: dict(testo, colore, nostra, n, comp, anno).
    comp = numero della competenza (dal titolo «8. …»), anno = annualità della casella (I, II, III, IV; None se la casella non ha etichetta)"""
    d = docx.Document(path)
    out, cella_prec, nostra = [], None, False
    comp, anno = None, None
    for p_el in d.element.body.iter(qn("w:p")):
        tc = next((a for a in p_el.iterancestors() if a.tag == qn("w:tc")), None)
        p = docx.text.paragraph.Paragraph(p_el, None)
        testo = p.text.rstrip()
        col = _colore(p)
        if tc is not cella_prec:
            cella_prec, nostra, anno = tc, False, None
        t = testo.strip()
        if tc is not None and col in ("nessuno", "vuoto"):
            m = RX_COMP.match(t)
            if m:
                comp = int(m.group(1))
        if tc is not None and anno is None and t:
            m = RX_ANNO.match(t)
            if m:
                anno = m.group(1).upper()
        if t == NOSTRA:
            nostra = True
        elif t in ETICHETTE_ALTRI:
            nostra = False
        out.append({"testo": testo, "colore": col, "nostra": nostra and tc is not None, "n": len(out), "comp": comp, "anno": anno})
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


def evidenziata(colore):
    """True se la riga ha un'evidenziazione di qualunque colore (decisione del docente 30/11/2026: giallo e verde sono equivalenti)"""
    return colore in ("giallo", "verde", "altro", "misto")


def carica_attese(path):
    """ATTESE.json: {"classe": "2INF", "anno": "II", "righe": [{"comp": 14, "testo": "– 3ª ora: ...", "classe_riga": "A"}, ...]}
    Si usano solo le righe con classe_riga «A» (le B e le C, se presenti nel file, si ignorano)."""
    d = json.load(open(path, encoding="utf-8"))
    righe = [r for r in d["righe"] if r.get("classe_riga", "A") == "A"]
    return {"classe": d.get("classe"), "anno": d["anno"], "righe": righe}


def trova_attese(rows, attese):
    """per ogni riga attesa cerca UN paragrafo del blocco di Regge: stessa competenza, stessa annualità (quella dell'anno in corso),
    stesso testo (spazi ai bordi ignorati). Restituisce lista di (riga attesa, indice del paragrafo oppure None, errore oppure None)."""
    out = []
    for r in attese["righe"]:
        t = r["testo"].strip()
        trovati = [x["n"] for x in rows if x["nostra"] and x["comp"] == r["comp"] and x["anno"] == attese["anno"] and x["testo"].strip() == t]
        if len(trovati) == 1:
            out.append((r, trovati[0], None))
        elif not trovati:
            out.append((r, None, "non trovata nel blocco di Regge, competenza %s, annualità %s" % (r["comp"], attese["anno"])))
        else:
            out.append((r, None, "trovata %d volte (ambigua)" % len(trovati)))
    return out


def confronta_attese(prima, dopo, attese):
    """DOPO contro PRIMA con l'elenco delle righe attese: testo identico; ogni riga attesa che era evidenziata ora è senza evidenziazione;
    nessun'altra riga ha cambiato colore (nemmeno nostra, nemmeno di altri docenti)."""
    a, b = leggi(prima), leggi(dopo)
    ris = confronta(prima, dopo)
    trovate = trova_attese(a, attese)
    attese_idx = {}
    problemi = []
    gia_senza, da_togliere = 0, 0
    for r, i, err in trovate:
        if err:
            problemi.append("riga attesa %s: %s: «%s»" % ("%s/%s" % (r["comp"], attese["anno"]), err, r["testo"][:70]))
            continue
        attese_idx[i] = r
        if evidenziata(a[i]["colore"]):
            da_togliere += 1
        else:
            gia_senza += 1
    ris["attese_totali"] = len(trovate)
    ris["attese_da_togliere"] = da_togliere
    ris["attese_gia_senza"] = gia_senza
    ris["problemi_attese"] = problemi
    ris["righe_non_attese_cambiate"] = []
    ris["righe_attese_rimaste"] = []
    ris["righe_attese_cambiate"] = 0
    ris["altri_cambi"] = 0
    if ris["testo_identico"]:
        for i, x in enumerate(a):
            y = b[i]
            if i in attese_idx:
                if evidenziata(x["colore"]):
                    if evidenziata(y["colore"]):
                        ris["righe_attese_rimaste"].append("%s/%s «%s» ancora %s" % (attese_idx[i]["comp"], attese["anno"], x["testo"].strip()[:60], y["colore"]))
                    else:
                        ris["righe_attese_cambiate"] += 1
                elif y["colore"] != x["colore"]:
                    ris["righe_non_attese_cambiate"].append("paragrafo %d «%s»: %s -> %s" % (i + 1, x["testo"].strip()[:60], x["colore"], y["colore"]))
            elif x["colore"] != y["colore"]:
                ris["altri_cambi"] += 1
                ris["righe_non_attese_cambiate"].append("paragrafo %d «%s»: %s -> %s%s" % (i + 1, x["testo"].strip()[:60], x["colore"], y["colore"], "" if x["nostra"] else " (riga di un altro docente)"))
    ris["ok"] = bool(ris["testo_identico"] and not problemi and not ris["righe_non_attese_cambiate"] and not ris["righe_attese_rimaste"])
    return ris


def verdetto_attese(r, massimo=30):
    if not r["testo_identico"]:
        return verdetto(r, massimo).replace("TESTO DIVERSO", "NON OK: TESTO DIVERSO", 1)
    righe = []
    if r["ok"]:
        righe.append("OK: TESTO IDENTICO, tolta l'evidenziazione a %d righe attese su %d (%d erano già senza evidenziazione), nessun'altra riga ricolorata."
                     % (r["righe_attese_cambiate"], r["attese_totali"], r["attese_gia_senza"]))
        return "\n".join(righe)
    righe.append("NON OK: testo identico, ma l'esito non è quello atteso (%d righe attese cambiate su %d)." % (r["righe_attese_cambiate"], r["attese_totali"]))
    for t in r["problemi_attese"][:massimo]:
        righe.append("  problema nell'elenco: " + t)
    for t in r["righe_non_attese_cambiate"][:massimo]:
        righe.append("  cambiata ma NON attesa: " + t)
    for t in r["righe_attese_rimaste"][:massimo]:
        righe.append("  attesa ma ancora evidenziata: " + t)
    return "\n".join(righe)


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
    attese_path = None
    if "--attese" in argv:
        i = argv.index("--attese")
        attese_path = argv[i + 1]
        del argv[i:i + 2]
    files = [x for x in argv if not x.startswith("--")]
    if len(files) != 2:
        print(__doc__)
        return 2
    if attese_path:
        r = confronta_attese(files[0], files[1], carica_attese(attese_path))
        if js:
            print(json.dumps(r, ensure_ascii=False, indent=1))
        else:
            print("PRIMA: %s\nDOPO:  %s\nATTESE: %s" % (files[0], files[1], attese_path))
            print(verdetto_attese(r, massimo))
        return 0 if r["ok"] else 1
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
