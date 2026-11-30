#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controlli sull'archivio delle voci dei programmi, versione 1.0 (30/11/2026, ordine del docente).

Usa l'archivio JSON costruito da `archivio_voci_programma.py`. Legge anche dati del RISERVATO (traccia, report) ma NON scrive nomi di allievi:
nessun dato di allievi passa di qui. Scrive solo i file che gli si chiedono con --out.

Comandi:
  prima-di-togliere --json OUT.json   ogni voce che si sta per togliere (verde 2INF/3INF; svolte 2026-27) e' nell'archivio? tabella si/no
  fonti-estate      --json OUT.json   i file con le voci dei programmi (giugno-settembre e dopo): percorso, versione, data, voci, differenze con l'archivio
  diario            --json OUT.json   per classe e anno: voci evidenziate che non risultano svolte nel registro (o «stato non verificabile»)
Regole: R5.2 (solo lettura, nessuna voce aggiunta), R7 (prova, «non provato»).
"""
import argparse, collections, datetime as D, difflib, json, os, re, sys, unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AQUI / "strumenti"))
import archivio_voci_programma as A   # noqa: E402

RIS = Path(os.environ.get("ARGOMENTI_RISERVATO", "/home/user/corso-informatica-riservato"))
ARCH = A.P27 / "ARCHIVIO-VOCI-PROGRAMMA-v1.0.json"
CORRENTE = {"1INF": ("S1", "I"), "2INF": ("S2", "II"), "3INF": ("S3", "III"), "4TI": ("S4", "IV")}   # stato attuale (Drive 30/11 sera)   # file e annualita 2026-27
STOP = set("di a da in con su per tra fra il lo la i gli le un uno una e ed o ma che del dello della dei degli delle al allo alla ai agli alle dal dallo dalla dai dagli dalle nel nello nella nei negli nelle sul sullo sulla sui sugli sulle col non si come anche piu sono essere uso uti".split())


def n(s):
    return A.norm(s).rstrip(".;:, ")


def stems(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return {w[:5] for w in re.findall(r"[a-z0-9]+", s) if w not in STOP and len(w) > 2}


def punteggio(voce, titolo):
    a, b = stems(voce), stems(titolo)
    return len(a & b) / len(a) if a else 0.0


def carica_arch(p=ARCH):
    return A.carica(p)


def regge(arch, fonte=None, annualita=None, comp=None, classe=None, verde=None):
    out = []
    for v in arch["voci"]:
        if v["docente"] != "Regge":
            continue
        if fonte and v["fonte"] != fonte:
            continue
        if annualita and v["annualita"] != annualita:
            continue
        if comp and v["competenza"] != comp:
            continue
        if classe and v["classe_2026_27"] != classe:
            continue
        out.append(v)
    return out


# ---------------------------------------------------------------- prima di togliere
def da_sbiancare(path):
    """legge ALLEGATI-A-VOCI-DA-SBIANCARE-v1.0.md (fonte indipendente scritta da un altro lavoro): (pfp, comp, annualita, tipo, testo)"""
    righe = path.read_text(encoding="utf-8").splitlines()
    out, ctx, tipo = [], None, None
    for r in righe:
        m = re.match(r"#### PFP (\d), comp\. (\S+), (I|II|III) Anno", r)
        if m:
            ctx = (int(m.group(1)), m.group(2).rstrip(","), m.group(3))
            tipo = None
            continue
        if r.startswith("**Regge, da sbiancare"):
            tipo = "regge"
            continue
        if r.startswith("Altro, NON di Regge"):
            tipo = "altro"
            continue
        m = re.match(r"- r\. (\d+)(?: \[([^\]]+)\])?:? ?(.*)", r)
        if m and ctx and tipo:
            out.append(dict(pfp=ctx[0], comp=ctx[1], annualita=ctx[2], tipo=tipo, riga=int(m.group(1)), colore=m.group(2) or "", testo=m.group(3).strip()))
    return out


def trova(arch, fonte, comp, ann, testo, solo_regge=None):
    """cerca nell'archivio una voce con testo uguale (o che comincia come il testo, per i testi troncati dall'elenco)"""
    t = n(testo)
    for v in arch["voci"]:
        if v["fonte"] == fonte and v["competenza"] == comp and v["annualita"] == ann:
            if solo_regge is not None and (v["docente"] == "Regge") != solo_regge:
                continue
            vt = n(v["testo"])
            if vt == t or (len(t) >= 60 and vt.startswith(t)):
                return v
    return None


def prima_di_togliere(arch):
    res = dict(gruppi=[], righe=[], riepilogo={})
    fonte_pfp = {2: "F2", 3: "F3"}
    # A) verde nostro: gli elenchi indipendenti
    dsb = da_sbiancare(RIS / "report/2026-11-30/ALLEGATI-A-VOCI-DA-SBIANCARE-v1.0.md")
    for x in dsb:
        f = fonte_pfp[x["pfp"]]
        v = trova(arch, f, x["comp"], x["annualita"], x["testo"], solo_regge=(x["tipo"] == "regge"))
        vs = trova(arch, "S%d" % x["pfp"], x["comp"], x["annualita"], x["testo"], solo_regge=(x["tipo"] == "regge"))
        res["righe"].append(dict(gruppo="A1 verde di Regge (annualita precedenti 2INF/3INF)" if x["tipo"] == "regge" else "A2 evidenziate di altri docenti (non si toccano, ma archiviate)",
                                 classe="2INF" if x["pfp"] == 2 else "3INF", comp=x["comp"], annualita=x["annualita"], testo=x["testo"], fonte_elenco="ALLEGATI-A-VOCI-DA-SBIANCARE-v1.0.md r.%d" % x["riga"],
                                 colore_elenco=x["colore"] or "green", in_archivio=bool(v), id_archivio=v["id"] if v else None,
                                 colore_archivio=v["evidenziazione"] if v else None, in_stato_attuale=bool(vs), id_stato_attuale=vs["id"] if vs else None,
                                 colore_stato_attuale=vs["evidenziazione"] if vs else None))
    # A3) verso inverso: ogni voce verde di Regge nelle annualita precedenti dell'archivio deve stare nell'elenco di cio che si toglie
    elenco = {(("F2" if x["pfp"] == 2 else "F3"), x["comp"], x["annualita"], n(x["testo"])) for x in dsb if x["tipo"] == "regge"}
    mancanti_elenco = []
    for f, cur in (("F2", "II"), ("F3", "III"), ("S2", "II"), ("S3", "III")):
        for v in regge(arch, fonte=f):
            if v["annualita"] != cur and v["evidenziazione"] == "verde":
                k = ("F" + f[1], v["competenza"], v["annualita"], n(v["testo"]))
                ok = k in elenco or any(len(e[3]) >= 60 and e[:3] == k[:3] and k[3].startswith(e[3]) for e in elenco)
                if not ok:
                    mancanti_elenco.append(v["id"])
    res["verdi_archivio_non_in_elenco"] = mancanti_elenco
    # B) 2026-27 svolte: traccia (FATTO) e stato-allegato-a (FATTO) e svolto-2026-27.json
    tr = json.loads((RIS / "dati/allegato-a-traccia/stato-traccia.json").read_text(encoding="utf-8"))
    for cl, voci in tr["classi"].items():
        f, ann = CORRENTE[cl]
        for x in voci:
            if x["stato"] != "FATTO":
                continue
            v = trova(arch, f, str(x["comp"]), ann, x["testo"], solo_regge=True)
            res["righe"].append(dict(gruppo="B1 voci 2026-27 FATTE (traccia v1.1 del 20/11, ultimo dato 19/11)", classe=cl, comp=str(x["comp"]), annualita=ann, testo=x["testo"],
                                     fonte_elenco="stato-traccia.json n.%s (%s)" % (x["n"], x.get("fonte", "") or "senza fonte"), colore_elenco="", in_archivio=bool(v),
                                     id_archivio=v["id"] if v else None, colore_archivio=v["evidenziazione"] if v else None))
    st = json.loads((A.AQUI / "allegato-a-stato/stato-allegato-a.json").read_text(encoding="utf-8"))
    for cl, comps in st["voci"].items():
        f, ann = CORRENTE[cl]
        for c in comps:
            for x in c["voci"]:
                if x.get("stato") == "FATTO":
                    v = trova(arch, f, str(c["comp"]), ann, x["testo"], solo_regge=True)
                    res["righe"].append(dict(gruppo="B2 voci 2026-27 FATTE (allegato-a-stato/stato-allegato-a.json v1.1, 18/11)", classe=cl, comp=str(c["comp"]), annualita=ann, testo=x["testo"],
                                             fonte_elenco="stato-allegato-a.json", colore_elenco="", in_archivio=bool(v), id_archivio=v["id"] if v else None, colore_archivio=v["evidenziazione"] if v else None))
    sv = json.loads((A.P27 / "svolto-2026-27.json").read_text(encoding="utf-8"))
    for cl in CORRENTE:
        f, ann = CORRENTE[cl]
        for t in sv.get(cl, []):
            tt = n(t)
            cand = [v for v in regge(arch, fonte=f, annualita=ann) if n(v["testo"]) == tt]
            res["righe"].append(dict(gruppo="B3 voci 2026-27 svolte (svolto-2026-27.json, 14/10)", classe=cl, comp=cand[0]["competenza"] if cand else "?", annualita=ann, testo=t,
                                     fonte_elenco="svolto-2026-27.json", colore_elenco="", in_archivio=bool(cand), id_archivio=cand[0]["id"] if cand else None,
                                     colore_archivio=cand[0]["evidenziazione"] if cand else None))
    # C) completezza con lettore indipendente (strumenti/confronto_allegato_a.leggi): ogni paragrafo evidenziato dei Word 02/11 e' nell'archivio o fuori dalle caselle Argomenti
    import confronto_allegato_a as C
    comp_ = []
    for f in A.FONTI:
        if f["id"] not in ("F1", "F2", "F3", "F4", "S1", "S2", "S3", "S4"):
            continue
        testi = {n(v["testo"]) for v in arch["voci"] + arch["etichette"] if v["fonte"] == f["id"]}
        ev = [p for p in C.leggi(str(f["path"])) if p["colore"] in ("giallo", "verde", "altro", "misto") and p["testo"].strip()]
        fuori = [p["testo"][:70] for p in ev if n(p["testo"]) not in testi]
        comp_.append(dict(fonte=f["id"], evidenziati_nel_word=len(ev), in_archivio=len(ev) - len(fuori), fuori_archivio=fuori))
    res["completezza"] = comp_
    # riepilogo
    c = collections.Counter((r["gruppo"], r["in_archivio"]) for r in res["righe"])
    res["riepilogo"] = {"%s | %s" % k: v for k, v in sorted(c.items())}
    return res


# ---------------------------------------------------------------- fonti dell'estate
def righe_md(p):
    return p.read_text(encoding="utf-8").splitlines()


def intest(p):
    t = p.read_text(encoding="utf-8")
    m = re.search(r"\*\*Versione ([\d.]+)\*\*\s*[—\-]\s*(\d\d/\d\d/\d{4})", t)
    return (m.group(1), m.group(2)) if m else ("?", "?")


def ex_mie_parti(p):
    out, cl, comp, ann = [], None, None, None
    for r in righe_md(p):
        m = re.match(r"## Classe (\d) \(2026/27\)(.*)", r)
        if m:
            cl = {"2": "S2", "3": "S3", "4": "S4"}[m.group(1)]
            if cl == "S4":
                cl = "S4b" if "Tecnico" in m.group(2) else "S4a"
            continue
        m = re.match(r"### Competenza (\d+(?:\.[a-z])?)\.[^\n]*—\s*(I|II|III|IV) Anno", r)
        if m:
            comp, ann = m.group(1), m.group(2)
            continue
        if cl and comp and r.strip() and not r.startswith(("#", ">", "*", "-", "|")):
            out.append((cl, comp, ann, r.strip()))
    return out


def ex_allegato_classe(p, k):
    out, comp, ann = [], None, None
    for r in righe_md(p):
        m = re.match(r"## Competenza (\d+(?:\.[a-z])?) .*\((I|II|III|IV) Anno\)", r)
        if m:
            comp, ann = m.group(1), m.group(2)
            continue
        m = re.match(r"\d+\. (.*)", r)
        if m and comp:
            out.append(("C%d" % k, comp, ann, m.group(1).strip()))
    return out


def ex_preventivo(p):
    out, cl, comp = [], None, None
    for r in righe_md(p):
        m = re.match(r"## Classe (\d) ", r)
        if m:
            cl = "C" + m.group(1)
            continue
        m = re.match(r"### Competenza (\d+(?:\.[a-z])?) ", r)
        if m:
            comp = m.group(1)
            continue
        if cl and comp and r.strip() and not r.startswith(("#", ">", "*", "-", "|")):
            out.append((cl, comp, None, r.strip()))
    return out


def ex_massima(p):
    out, cl = [], None
    for r in righe_md(p):
        m = re.match(r"### 0[3-6]\.4 Sotto-voci", r)
        if m:
            cl = {"03": "C1", "04": "C2", "05": "C3", "06": "C4"}[r[4:6]]
            continue
        if r.startswith("## ") or (r.startswith("### ") and "Sotto-voci" not in r):
            cl = None
        m = re.match(r"\s*\d+\. (.*)", r)
        if cl and m:
            out.append((cl, None, None, m.group(1).strip()))
    return out


def ex_piano(p, k):
    out, comp = [], None
    for r in righe_md(p):
        m = re.match(r"## \d+ Competenza (\d+(?:\.[a-z])?) ", r)
        if m:
            comp = m.group(1)
            continue
        m = re.match(r"\d+\. \*\*(.*?)\*\*\s*$", r)
        if m and comp:
            out.append(("C%d" % k, comp, None, m.group(1).strip()))
    return out


def ex_registro_allegati(p):
    d = json.loads(p.read_text(encoding="utf-8"))
    out = []
    for cl, v in d.items():
        for comp, righe in v["blocchi"].items():
            out += [("N" + cl, comp, None, t.strip()) for t in righe if t.strip() and t.strip() != "Regge"]
    return out


def ex_stato(p):
    d = json.loads(p.read_text(encoding="utf-8"))
    out = []
    for cl, comps in d["voci"].items():
        for c in comps:
            out += [("N" + cl, str(c["comp"]), None, x["testo"].strip()) for x in c["voci"] if x.get("testo", "").strip()]
    return out


def ex_svolto(p):
    d = json.loads(p.read_text(encoding="utf-8"))
    return [("N" + cl, None, None, t) for cl, v in d.items() if isinstance(v, list) for t in v]


def ex_voci_md(p, cl):
    out, comp = [], None
    for r in righe_md(p):
        m = re.match(r"## Competenza (\d+(?:\.[a-z])?)\.", r)
        if m:
            comp = m.group(1)
            continue
        m = re.match(r"\s*[-–•]\s+(.*)", r)
        if m and comp:
            out.append(("N" + cl, comp, None, m.group(1).strip()))
    return out


def ex_traccia(p):
    d = json.loads(p.read_text(encoding="utf-8"))
    out = []
    for cl, voci in d["classi"].items():
        for x in voci:
            out.append(("N" + cl, str(x["comp"]), None, x["testo"]))
    return out


def ref_per_chiave(arch, chiave, ann_nota):
    """voci di Regge dell'archivio nello stesso 'campo' della fonte. chiave: S2 S3 S4a S4b (2025-26 DRIVE), C1-C4 (classe, 02/11+DRIVE), N<classe> (classe, anno corrente 02/11)"""
    out = []
    for v in arch["voci"]:
        if v["docente"] != "Regge":
            continue
        if chiave in ("S2", "S3", "S4a", "S4b"):
            f = {"S2": "D1", "S3": "D2", "S4a": "D3", "S4b": "D4"}[chiave]
            if v["fonte"] == f:
                out.append(v)
        elif chiave.startswith("C"):
            cl = {"C1": "1INF", "C2": "2INF", "C3": "3INF", "C4": "4TI"}[chiave]
            if v["classe_2026_27"] == cl or (cl == "4TI" and v["fonte"] == "D4"):
                out.append(v)
        elif chiave.startswith("N"):
            cl = chiave[1:]
            f, ann = CORRENTE[cl]
            if v["fonte"] == f and v["annualita"] == ann:
                out.append(v)
    return out


def confronta(arch, voci_fonte, per_anno):
    """voci_fonte: [(chiave, comp|None, ann|None, testo)] -> dict per chiave"""
    ris = {}
    per = collections.defaultdict(list)
    for k, comp, ann, t in voci_fonte:
        per[k].append((comp, ann, t))
    for k, lst in sorted(per.items()):
        ref = ref_per_chiave(arch, k, per_anno)
        comps_f = {c for c, a, t in lst if c}
        anni_f = {(c, a) for c, a, t in lst if c and a}
        # perimetro dell'archivio: stesse competenze (e annualita) che la fonte tratta
        if comps_f:
            if per_anno and anni_f:
                refp = [v for v in ref if (v["competenza"], v["annualita"]) in anni_f]
            else:
                refp = [v for v in ref if v["competenza"] in comps_f]
        else:
            refp = ref
        uniq = {}
        for v in refp:   # niente doppioni: stessa voce nello stesso campo da piu file (02/11, DRIVE, 2025-26) conta una volta
            uniq.setdefault((v["competenza"], v["annualita"] if per_anno else "", n(v["testo"])), v)
        refp = list(uniq.values())
        rt = collections.defaultdict(list)
        for v in refp:
            rt[n(v["testo"])].append(v)
        uguali, varianti, solo_f = 0, [], []
        usati = set()
        for comp, ann, t in lst:
            tt = n(t)
            hit = None
            for key in (tt,):
                if key in rt:
                    hit = key
            if hit is None and len(tt) >= 20:
                for key in rt:
                    if key.startswith(tt) or tt.startswith(key):
                        hit = key
                        break
            if hit:
                uguali += 1
                usati.add(hit)
                continue
            best = max(((difflib.SequenceMatcher(None, tt, key).ratio(), key) for key in rt), default=(0, None))
            if best[0] >= 0.85:
                varianti.append((t, best[1]))
                usati.add(best[1])
            else:
                solo_f.append(t)
        solo_a = [v["testo"] for v in refp if n(v["testo"]) not in usati]
        ris[k] = dict(n_fonte=len(lst), uguali=uguali, varianti=len(varianti), solo_fonte=solo_f, n_archivio_perimetro=len(refp), solo_archivio=solo_a,
                      comp_fonte=sorted(comps_f, key=lambda s: (int(re.match(r"\d+", s).group()), s)))
        # per competenza (dettaglio)
        pc = {}
        for comp in sorted(comps_f, key=lambda s: (int(re.match(r"\d+", s).group()), s)):
            tf = [t for c, a, t in lst if c == comp]
            ta = {n(v["testo"]) for v in refp if v["competenza"] == comp}
            nf = {n(t) for t in tf}
            pc[comp] = dict(fonte=len(tf), archivio=len(ta), solo_fonte=len([t for t in nf if t not in ta and not any(x.startswith(t) or t.startswith(x) for x in ta)]),
                            solo_archivio=len([t for t in ta if t not in nf and not any(x.startswith(t) or t.startswith(x) for x in nf)]))
        ris[k]["per_competenza"] = pc
    return ris


def fonti_estate(arch):
    P = A.AQUI
    cand = [
        # percorso, tipo, estrattore, per_anno, descrizione
        ("MIE-PARTI-ALLEGATO-A.md", "md", lambda p: ex_mie_parti(p), True, "Parti di Regge estratte dai PFP 2025-26, per classe, competenza, annualita (estratto storico; v0.2 del 02/09)"),
        ("allegato-a-2026-27/allegato-a-classe-1.md", "md", lambda p: ex_allegato_classe(p, 1), True, "Allegato A 2026/27, parti di Regge, classe 1 (17/09)"),
        ("allegato-a-2026-27/allegato-a-classe-2.md", "md", lambda p: ex_allegato_classe(p, 2), True, "Allegato A 2026/27, parti di Regge, classe 2 (17/09)"),
        ("allegato-a-2026-27/allegato-a-classe-3.md", "md", lambda p: ex_allegato_classe(p, 3), True, "Allegato A 2026/27, parti di Regge, classe 3 (17/09)"),
        ("allegato-a-2026-27/allegato-a-classe-4.md", "md", lambda p: ex_allegato_classe(p, 4), True, "Allegato A 2026/27, parti di Regge, classe 4 (17/09)"),
        ("PROGRAMMA-PREVENTIVO-2026-27.md", "md", ex_preventivo, False, "Programma preventivo 2026/27 per classe e competenza (v0.5 del 12/10, prima del 30/10)"),
        ("programmi-ufficiali/2026-27/PROGRAMMI-DI-MASSIMA-2026-27.md", "md", ex_massima, False, "Programmi di massima 2026/27: moduli e sotto-voci per classe (sola colonna «sotto-voci», senza competenza per voce)"),
        ("piano-di-studio-2026-27/piano-di-studio-classe-1.md", "md", lambda p: ex_piano(p, 1), False, "Piano di studio 1INF 2026/27 (temi in grassetto per competenza)"),
        ("piano-di-studio-2026-27/piano-di-studio-classe-2.md", "md", lambda p: ex_piano(p, 2), False, "Piano di studio 2INF 2026/27 (temi in grassetto per competenza)"),
        ("piano-di-studio-2026-27/piano-di-studio-classe-3.md", "md", lambda p: ex_piano(p, 3), False, "Piano di studio 3INF 2026/27 (temi in grassetto per competenza)"),
        ("piano-di-studio-2026-27/piano-di-studio-classe-4.md", "md", lambda p: ex_piano(p, 4), False, "Piano di studio 4TI 2026/27 (temi in grassetto per competenza)"),
        ("programmi-ufficiali/2026-27/registro-allegati.json", "json", ex_registro_allegati, False, "Blocchi di Regge scritti negli Allegati A il 14/10 (fonte di aggiorna_allegati.py)"),
        ("allegato-a-stato/stato-allegato-a.json", "json", ex_stato, False, "Stato delle voci di Regge per classe (v1.1 del 18/11)"),
        ("programmi-ufficiali/2026-27/svolto-2026-27.json", "json", ex_svolto, False, "Voci svolte e firmate (14/10, confermate dal docente)"),
    ]
    ris_all = []
    for rel, tipo, ex, per_anno, descr in cand:
        p = P / rel
        r = dict(percorso=rel, repository="pubblico", descrizione=descr, esiste=p.exists())
        if p.exists():
            r["versione"], r["data"] = intest(p) if tipo == "md" else (None, None)
            if tipo == "json":
                d = json.loads(p.read_text(encoding="utf-8"))
                r["versione"] = str(d.get("versione", d.get("version", ""))) or "-"
                r["data"] = d.get("aggiornato_txt", "-")
            vf = ex(p)
            r["n_voci"] = len(vf)
            r["confronto"] = confronta(arch, vf, per_anno)
        ris_all.append(r)
    # riservato: raccolta del 18/11 e traccia
    rac = RIS / "report/2026-11-18/ALLEGATI-A-RACCOLTA"
    for cl in ("1INF", "2INF", "3INF"):
        p = rac / cl / "Laboratorio-professionale" / ("VOCI-%s-Regge-escluso-Sicurezza-2026-27.md" % cl)
        r = dict(percorso="corso-informatica-riservato/" + str(p.relative_to(RIS)), repository="riservato", descrizione="Estratto esatto del blocco Regge dal Word 02/11, %s, senza Sicurezza (18/11)" % cl, esiste=p.exists())
        if p.exists():
            r["versione"], r["data"] = intest(p)
            vf = ex_voci_md(p, cl)
            r["n_voci"] = len(vf)
            r["confronto"] = confronta(arch, vf, False)
        ris_all.append(r)
    for cl in ("1INF", "2INF", "3INF", "4TI"):
        pass
    p = RIS / "dati/allegato-a-traccia/stato-traccia.json"
    r = dict(percorso="corso-informatica-riservato/dati/allegato-a-traccia/stato-traccia.json", repository="riservato", descrizione="Traccia degli argomenti degli Allegati A (v1.1 del 20/11): una riga per voce 2026-27 con stato FATTO/DA FARE", esiste=p.exists())
    if p.exists():
        r["versione"], r["data"] = "1.1", "20/11/2026"
        vf = ex_traccia(p)
        r["n_voci"] = len(vf)
        r["confronto"] = confronta(arch, vf, False)
    ris_all.append(r)
    # non trovati / non strutturati
    altri = [
        ("classe-1/programma.md", "Programma classe 1 (v0.4, 26/07/2026)"), ("classe-2/programma.md", "Programma classe 2 (v0.3, 18/08/2026)"),
        ("GRIGLIA-ARGOMENTI.md", "Griglia degli argomenti per macro-area (v1.17, 23/09/2026)"), ("MAPPA-ARGOMENTI.md", "Mappa degli argomenti (v1.5, 15/09/2026)"),
        ("PIANO-ORE-LEZIONE.md", "Piano ore di lezione (v0.4, 18/08/2026)"), ("ARGOMENTI-SVOLTI.md", "Argomenti svolti 2025/26 ad albero per macro-argomento (v0.3, 02/09/2026)"),
        ("programmi-ufficiali/programma-ufficiale-prima.pdf", "PDF ufficiale primo anno"), ("programmi-ufficiali/programma-ufficiale-seconda.pdf", "PDF ufficiale secondo anno"),
        ("programmi-ufficiali/programma-ufficiale-terza.pdf", "PDF ufficiale terzo anno"), ("programmi-ufficiali/programma-ufficiale-quarta.pdf", "PDF ufficiale quarto anno"),
    ]
    altri_r = []
    for rel, d in altri:
        p = P / rel
        e = dict(percorso=rel, descrizione=d, esiste=p.exists())
        if p.exists() and p.suffix == ".md":
            e["versione"], e["data"] = intest(p)
        altri_r.append(e)
    return dict(con_confronto=ris_all, non_confrontabili=altri_r)


# ---------------------------------------------------------------- diario
REG = {  # coorte (classe 2026-27) -> (xlsx del registro 2025-26, classe nel 2025-26)
    "2INF": ("argomenti_2025-26_classe-2.xlsx", "1INF"),
    "3INF": ("argomenti_2025-26_classe-3.xlsx", "2INF"),
    "4TI": ("argomenti_2025-26_classe-4.xlsx", "3INF"),
}


def titoli_registro(nome):
    import openpyxl
    wb = openpyxl.load_workbook(A.AQUI / "programma-svolto/_fonti-registro-2025-26" / nome, read_only=True)
    out = []
    for i, r in enumerate(wb["Cronologico"].iter_rows(values_only=True)):
        if i >= 3 and r[3]:
            out.append((r[0].strftime("%d/%m/%Y") if hasattr(r[0], "strftime") else str(r[0]), str(r[1] or ""), str(r[3])))
    return out


def classifica(voci, reg):
    tr, pa, nt = [], [], []
    for v in voci:
        best = max(((punteggio(v["testo"], t), d, o, t) for d, o, t in reg), default=(0, None, None, None))
        if best[0] >= 0.6:
            tr.append((v, best))
        elif best[0] >= 0.4:
            pa.append((v, best))
        else:
            nt.append((v, best))
    return tr, pa, nt


def diario(arch):
    res = []
    anni = [("2023-2024", "2023/24"), ("2024-2025", "2024/25"), ("2025-2026", "2025/26"), ("2026-2027", "2026/27")]
    # coppie (classe 2026-27, af) -> fonte per le voci "evidenziate": 02/11 se c'e' quell'annualita, altrimenti DRIVE
    schema = {
        "1INF": [("2026-2027", "S1")],
        "2INF": [("2025-2026", "S2"), ("2026-2027", "S2")],
        "3INF": [("2024-2025", "S3"), ("2025-2026", "S3"), ("2026-2027", "S3")],
        "4TI": [("2023-2024", "D3"), ("2024-2025", "D3"), ("2025-2026", "D3"), ("2026-2027", "S4")],
    }
    tr = json.loads((RIS / "dati/allegato-a-traccia/stato-traccia.json").read_text(encoding="utf-8"))
    for cl, lst in schema.items():
        for af, f in lst:
            voci = [v for v in arch["voci"] if v["fonte"] == f and v["docente"] == "Regge" and v["af"] == af and v["classe_2026_27"] == cl]
            evid = [v for v in voci if v["evidenziazione"] not in ("nessuna", "vuoto")]
            r = dict(classe=cl, af=af, fonte=f, n_voci_regge=len(voci), n_evidenziate=len(evid), classe_nell_anno=voci[0]["classe_nell_anno"] if voci else None)
            if af == "2026-2027":
                key = {"1INF": "1INF", "2INF": "2INF", "3INF": "3INF", "4TI": "4TI"}[cl]
                dafare = [x for x in tr["classi"][key] if x["stato"] == "DA FARE"]
                r.update(stato="in corso", n_da_fare=len(dafare), n_fatte=sum(1 for x in tr["classi"][key] if x["stato"] == "FATTO"),
                         da_fare=[(str(x["comp"]), x["testo"]) for x in dafare])
            elif af == "2025-2026" and cl in REG:
                reg = titoli_registro(REG[cl][0])
                t, p, nt = classifica(evid, reg)
                r.update(stato="verificato", registro="programma-svolto/_fonti-registro-2025-26/" + REG[cl][0], n_titoli_registro=len(reg),
                         trovate=len(t), parziali=[(v["competenza"], v["testo"], round(b[0] * 100), b[3]) for v, b in p],
                         non_trovate=[(v["competenza"], v["testo"]) for v, b in nt], n_non_evidenziate=len(voci) - len(evid))
                if cl == "4TI":   # coorte 4TI: nel 2025-26 era 3INF, annualita III: nessuna evidenziata nel DRIVE; info sulle non evidenziate
                    t2, p2, nt2 = classifica(voci, reg)
                    r["info_non_evidenziate_non_trovate"] = len(nt2)
            else:
                r.update(stato="non verificabile", motivo="registro %s/%s non nel repository" % (af[:4], af[-2:]))
            res.append(r)
    res.append(dict(classe="(coorte 4TI 2025-26, gia uscita)", af="2025-2026", fonte="D4", stato="non verificabile", motivo="registro 2025/26 della 4TI non nel repository (classe-4.xlsx e' la 3INF 2025/26)",
                    n_voci_regge=len([v for v in arch["voci"] if v["fonte"] == "D4" and v["docente"] == "Regge"]),
                    n_evidenziate=len([v for v in arch["voci"] if v["fonte"] == "D4" and v["docente"] == "Regge" and v["evidenziazione"] not in ("nessuna", "vuoto")])))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["prima-di-togliere", "fonti-estate", "diario"])
    ap.add_argument("--archivio", default=str(ARCH))
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    arch = carica_arch(Path(a.archivio))
    r = {"prima-di-togliere": prima_di_togliere, "fonti-estate": fonti_estate, "diario": diario}[a.cmd](arch)
    Path(a.json).write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("scritto", a.json)


if __name__ == "__main__":
    main()
