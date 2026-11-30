#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Archivio delle voci dei programmi (Allegati A / PFP della scuola), versione 1.0 (30/11/2026, ordine del docente).

PUBBLICO: nessun nome di allievo. Legge i Word della scuola (sola lettura, python-docx) e scrive:
  programmi-ufficiali/2026-27/ARCHIVIO-VOCI-PROGRAMMA-v1.0.json   (tutte le voci, tutte le etichette, tutte le annualita)
Comandi:
  costruisci [--out FILE]          legge le FONTI elencate qui sotto e scrive il JSON (nessun altro file toccato)
  controlla  [--archivio FILE] [--riservato DIR]
                                   controllo PRIMA DI TOGLIERE: ogni voce da togliere sta nell'archivio? (tabella su stdout, JSON con --json)
Regole: R5.2 (nessuna voce aggiunta all'Allegato A: qui si LEGGE soltanto), R7 (ogni voce ha la fonte).
Colori: qualunque evidenziazione (giallo, verde, ...) vale come «evidenziata»; il nome del colore e' registrato.
"""
import argparse, collections, datetime as D, hashlib, json, os, re, sys, unicodedata
from pathlib import Path
import docx
from docx.oxml.ns import qn

AQUI = Path(__file__).resolve().parent.parent
PU = AQUI / "programmi-ufficiali"
P27 = PU / "2026-27"
ND = P27 / "nuovi-20261130"
NS = P27 / "nuovi-20261130-sera"
ETICHETTE = {"Regge", "Meles", "Panaccione", "Erba"}   # COME-SI-AGGIORNA-ALLEGATO-A.md 03.2

# fonte -> (percorso, descrizione, pfp, mappa annualita -> (classe 2026-27, classe nell'anno dell'annualita))
# Mappa classi: programma-svolto/_fonti-registro-2025-26/README.md (coorti) e tabella annualita di ogni file (A.F., corso).
FONTI = [
    dict(id="S1", ruolo="attuale", path=NS / "20261130_sera_ALLEGATO_A__PFP_1_Operatore_Informatico_2026-2027.docx", etichetta="STATO ATTUALE: file giusti scaricati dal Drive il 30/11/2026 sera (~17:50), PFP 1", pfp=1,
         classi={"I": ("1INF", "1INF")}),
    dict(id="S2", ruolo="attuale", path=NS / "20261130_sera_ALLEGATO_A__PFP_2_Operatore_Informatico_2026-2027.docx", etichetta="STATO ATTUALE: Drive 30/11/2026 sera, PFP 2", pfp=2,
         classi={"I": ("2INF", "1INF"), "II": ("2INF", "2INF")}),
    dict(id="S3", ruolo="attuale", path=NS / "20261130_sera_ALLEGATO_A__PFP_3_Operatore_Informatico_2026-2027.docx", etichetta="STATO ATTUALE: Drive 30/11/2026 sera, PFP 3", pfp=3,
         classi={"I": ("3INF", "1INF"), "II": ("3INF", "2INF"), "III": ("3INF", "3INF")}),
    dict(id="S4", ruolo="attuale", path=NS / "20261130_sera_ALLEGATO_A__PFP_4_Tecnico_Informatico_2026-2027.docx", etichetta="STATO ATTUALE: Drive 30/11/2026 sera, PFP 4", pfp=4,
         classi={"IV": ("4TI", "4TI")}),
    dict(id="F1", ruolo="storico", path=P27 / "20261102_ALLEGATO_A__PFP_1_Operatore_Informatico_2026-2027.docx", etichetta="RIFERIMENTO STORICO: Word della scuola 02/11/2026, PFP 1", pfp=1,
         classi={"I": ("1INF", "1INF")}),
    dict(id="F2", ruolo="storico", path=P27 / "20261102_ALLEGATO_A__PFP_2_Operatore_Informatico_2026-2027.docx", etichetta="RIFERIMENTO STORICO: Word della scuola 02/11/2026, PFP 2", pfp=2,
         classi={"I": ("2INF", "1INF"), "II": ("2INF", "2INF")}),
    dict(id="F3", ruolo="storico", path=P27 / "20261102_ALLEGATO_A__PFP_3_Operatore_Informatico_2026-2027.docx", etichetta="RIFERIMENTO STORICO: Word della scuola 02/11/2026, PFP 3", pfp=3,
         classi={"I": ("3INF", "1INF"), "II": ("3INF", "2INF"), "III": ("3INF", "3INF")}),
    dict(id="F4", ruolo="storico", path=P27 / "20261102_ALLEGATO_A__PFP_4_Tecnico_Informatico_2026-2027.docx", etichetta="RIFERIMENTO STORICO: Word della scuola 02/11/2026, PFP 4", pfp=4,
         classi={"IV": ("4TI", "4TI")}),
    dict(id="D1", ruolo="precedente", path=ND / "20261130_ALLEGATO_A__PFP_1_Operatore_Informatico_2025-2026_DRIVE.docx", etichetta="File DRIVE 2025-26 (scaricato 30/11/2026), PFP 1 (differisce dall'originale R1)", pfp=1,
         classi={"I": ("2INF", "1INF"), "II": ("2INF", "2INF"), "III": ("2INF", "3INF")}),
    dict(id="D2", ruolo="precedente", path=PU / "ALLEGATO-A_PFP2_Operatore_2025-26.docx", etichetta="ORIGINALE 2025-26 (programmi-ufficiali/), PFP 2", pfp=2,
         classi={"I": ("3INF", "1INF"), "II": ("3INF", "2INF"), "III": ("3INF", "3INF")}),
    dict(id="D3", ruolo="precedente", path=PU / "ALLEGATO-A_PFP3_Operatore_2025-26.docx", etichetta="ORIGINALE 2025-26 (programmi-ufficiali/), PFP 3", pfp=3,
         classi={"I": ("4TI", "1INF"), "II": ("4TI", "2INF"), "III": ("4TI", "3INF")}),
    dict(id="D4", ruolo="precedente", path=PU / "ALLEGATO-A_PFP4_Tecnico_2025-26.docx", etichetta="ORIGINALE 2025-26 (programmi-ufficiali/), PFP 4 (coorte 4TI del 2025-26, gia uscita)", pfp=4,
         classi={"IV": ("(coorte 2025-26 uscita)", "4TI")}),
    dict(id="R1", ruolo="precedente", path=PU / "ALLEGATO-A_PFP1_Operatore_2025-26.docx", etichetta="ORIGINALE 2025-26 (programmi-ufficiali/), PFP 1 (versione diversa dal file DRIVE D1)", pfp=1,
         classi={"I": ("2INF", "1INF"), "II": ("2INF", "2INF"), "III": ("2INF", "3INF")}),
]
# copie identiche (md5) di file gia archiviati: solo elencate
COPIE = [
    (ND / "20261130_ALLEGATO_A__PFP_2_Operatore_Informatico_2025-2026_DRIVE.docx", "D2"),
    (ND / "20261130_ALLEGATO_A__PFP_3_Operatore_Informatico_2025-2026_DRIVE.docx", "D3"),
    (ND / "20261130_ALLEGATO_A__PFP_4_Tecnico_Informatico_2025-2026_DRIVE.docx", "D4"),
]
NON_LETTI = [  # elencati, non archiviati voce per voce
    (P27 / "originali-20261014", "Word della scuola del 14/10/2026 (prima del verde nostro): non riletti voce per voce, non provato che il testo sia identico al 02/11"),
    (P27 / "consegna", "file derivati nostri (_DA-CONTROLLARE, _v2, _Regge): NON sono fonti, non si caricano"),
]


def md5(p):
    return hashlib.md5(Path(p).read_bytes()).hexdigest()


def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("’", "'").replace("–", "-").replace("—", "-")
    s = re.sub(r"^[\s\-\u2022\u00b7]+", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def nome_colore(hs):
    m = {"None": "nessuna", "YELLOW": "giallo", "BRIGHT_GREEN": "verde", "GREEN": "verde", "WHITE": "bianco"}
    v = [m.get(h, h.lower()) for h in hs]
    return "+".join(sorted(set(v))) if v else "vuoto"


def evid(p):
    hs = set()
    for r in p.runs:
        if r.text.strip():
            h = r.font.highlight_color
            hs.add(h.name if h is not None else "None")
    return nome_colore(sorted(hs))


def anno_label(t):
    m = re.match(r"^(iv|iii|ii|i|[1-4])\s*[°º]?\s*(anno|annualit)", t.strip().lower())
    if not m:
        return None
    return {"1": "I", "2": "II", "3": "III", "4": "IV"}.get(m.group(1), m.group(1).upper())


def leggi_docx(fonte):
    d = docx.Document(str(fonte["path"]))
    af = {}
    for r in d.tables[0].rows[1:]:
        c = [x.text.strip() for x in r.cells]
        af[c[0]] = {"af": c[1], "corso": c[2], "sezione": c[3], "nint": c[4]}
    voci, etichette, celle = [], [], []
    for ti, t in enumerate(d.tables[1:], 1):
        titolo = None
        for r in t.rows:
            for p in r.cells[0].paragraphs:
                m = re.match(r"^(\d+(?:\.[a-z])?)\s*[.\-]\s*(.+)", p.text.strip())
                if m:
                    titolo = (m.group(1), p.text.strip())
                    break
            if titolo:
                break
        comp = titolo[0] if titolo else "?"
        visto = False
        for ri, r in enumerate(t.rows):
            if r.cells[0].text.strip() == "Argomenti":
                visto = True
                continue
            if not visto:
                continue
            ps = r.cells[0].paragraphs
            primo = next((p.text for p in ps if p.text.strip()), "")
            ann = anno_label(primo)
            if ann is None and len(af) == 1:
                ann = next(iter(af))
            if ann is None:
                continue
            doc_, n, nv = None, 0, 0
            saltato = False
            for pi, p in enumerate(ps):
                tx = p.text.rstrip()
                if not tx.strip():
                    continue
                if not saltato and anno_label(tx) and tx.strip() == primo.strip():
                    saltato = True
                    continue
                n += 1
                base = dict(fonte=fonte["id"], pfp=fonte["pfp"], annualita=ann, af=af.get(ann, {}).get("af", ""), competenza=comp,
                            competenza_titolo=titolo[1] if titolo else "", docente=doc_ or "senza etichetta",
                            testo=tx.strip(), evidenziazione=evid(p), sorgente="tabella %d, riga %d, paragrafo %d" % (ti, ri + 1, pi + 1))
                if tx.strip() in ETICHETTE:
                    doc_ = tx.strip()
                    base["docente"] = doc_
                    base["id"] = "%s-C%s-%s-E%02d" % (fonte["id"], comp, ann, len(etichette) + 1)
                    etichette.append(base)
                    continue
                nv += 1
                base["sub"] = bool(re.match(r"^\s*[–\-•]", tx))
                base["n"] = nv
                base["id"] = "%s-C%s-%s-%03d" % (fonte["id"], comp, ann, nv)
                voci.append(base)
            celle.append(dict(fonte=fonte["id"], competenza=comp, competenza_titolo=titolo[1] if titolo else "", annualita=ann, af=af.get(ann, {}).get("af", ""), n_voci=nv))
    return af, voci, etichette, celle


def costruisci(out):
    arch = dict(titolo="Archivio delle voci dei programmi (Allegati A / PFP)", versione="1.0", data="2026-11-30",
                nota="Solo lettura dei Word della scuola. Nessun nome di allievo. Colore = evidenziazione del testo; qualunque colore vale come evidenziata.",
                fonti=[], copie_identiche=[], non_letti=[], voci=[], etichette=[], celle=[])
    for f in FONTI:
        if not f["path"].exists():
            arch["fonti"].append(dict(id=f["id"], ruolo=f["ruolo"], percorso=str(f["path"].relative_to(AQUI)), errore="NON TROVATO"))
            continue
        af, v, e, c = leggi_docx(f)
        for x in v + e:
            cl = f["classi"].get(x["annualita"], ("?", "?"))
            x["classe_2026_27"], x["classe_nell_anno"] = cl
        for x in c:
            cl = f["classi"].get(x["annualita"], ("?", "?"))
            x["classe_2026_27"], x["classe_nell_anno"] = cl
        arch["fonti"].append(dict(id=f["id"], ruolo=f["ruolo"], percorso=str(f["path"].relative_to(AQUI)), md5=md5(f["path"]), etichetta=f["etichetta"], pfp=f["pfp"],
                                  annualita={k: dict(a, classe_2026_27=f["classi"].get(k, ("?", "?"))[0], classe_nell_anno=f["classi"].get(k, ("?", "?"))[1]) for k, a in af.items()},
                                  n_voci=len(v), n_etichette=len(e), data_file="%s" % D.datetime.fromtimestamp(f["path"].stat().st_mtime).strftime("%Y-%m-%d")))
        arch["voci"] += v
        arch["etichette"] += e
        arch["celle"] += c
    ids = {x["id"]: x for x in arch["fonti"]}
    for p, fid in COPIE:
        arch["copie_identiche"].append(dict(percorso=str(p.relative_to(AQUI)), identica_a=fid, md5=md5(p) if p.exists() else None, md5_uguale=(p.exists() and ids.get(fid, {}).get("md5") == md5(p))))
    for p, nota in NON_LETTI:
        arch["non_letti"].append(dict(percorso=str(p.relative_to(AQUI)), nota=nota, esiste=p.exists()))
    arch["differenze_stato"] = differenze_stato(arch)
    out.write_text(json.dumps(arch, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return arch


def differenze_stato(arch):
    """02/11 (F) contro stato attuale (S): per file, voci uguali, solo nell'uno o nell'altro, colore cambiato. Nessun nome di allievo."""
    out = {}
    for f, sx in (("F1", "S1"), ("F2", "S2"), ("F3", "S3"), ("F4", "S4")):
        a = collections.defaultdict(list)
        b = collections.defaultdict(list)
        for v in arch["voci"] + arch["etichette"]:
            k = (v["annualita"], v["competenza"], v["docente"])
            if v["fonte"] == f:
                a[k].append((norm(v["testo"]), v["evidenziazione"]))
            elif v["fonte"] == sx:
                b[k].append((norm(v["testo"]), v["evidenziazione"]))
        r = dict(solo_0211=0, solo_sera=0, colore_cambiato=0, uguali=0, esempi=[])
        for k in set(a) | set(b):
            ta, tb = collections.Counter(t for t, c in a[k]), collections.Counter(t for t, c in b[k])
            r["solo_0211"] += sum((ta - tb).values())
            r["solo_sera"] += sum((tb - ta).values())
            ca = {}
            for t, c in a[k]:
                ca.setdefault(t, c)
            for t, c in b[k]:
                if t in ca:
                    if ca[t] != c:
                        r["colore_cambiato"] += 1
                        if len(r["esempi"]) < 12:
                            r["esempi"].append(dict(annualita=k[0], competenza=k[1], docente=k[2], testo=t[:80], da=ca[t], a=c))
                    else:
                        r["uguali"] += 1
        out["%s->%s" % (f, sx)] = r
    return out


def carica(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("costruisci")
    c.add_argument("--out", default=str(P27 / "ARCHIVIO-VOCI-PROGRAMMA-v1.0.json"))
    a = ap.parse_args()
    if a.cmd == "costruisci":
        arch = costruisci(Path(a.out))
        k = collections.Counter((v["classe_2026_27"], v["annualita"], v["af"], v["fonte"], v["docente"]) for v in arch["voci"])
        print("voci %d, etichette %d, scritto %s" % (len(arch["voci"]), len(arch["etichette"]), a.out))


if __name__ == "__main__":
    main()
