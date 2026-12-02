#!/usr/bin/env python3
"""Costruisce la sezione `indice` del SORGENTE della bacheca (riservato/bacheca/bacheca-sorgente.json).

Fonti (tutte lette in locale, niente rete):
  1. le cartelle report/ del riservato (report/AAAA-MM-GG/ e i file sciolti di report/): una voce per documento,
     le versioni dello stesso documento sono raccolte in una sola voce (si tiene la piu alta, con il numero di versioni);
     la data e quella della cartella, o del prefisso AAAAMMGG del nome, o del primo commit git che aggiunge il file;
  2. INDICE-DOCUMENTI.md del repository pubblico (documenti di riferimento, con la versione e l'ultima data citata).
Il sorgente e in chiaro SOLO nel riservato; nel pubblico va soltanto il blob cifrato (strumenti/bacheca_cifra.py).
Le chiavi vecchie del sorgente restano intatte: si scrive solo `indice`.

Uso:  python3 strumenti/bacheca_indice.py [--sorgente FILE] [--report DIR] [--indice-md FILE] [--stampa]
Voce: {d: data AAAA-MM-GG o "", c: classe, t: titolo, f: percorso relativo a report/ (o file di INDICE-DOCUMENTI),
       v: versione, fm: formati, n: numero versioni, r: 1 se viene da INDICE-DOCUMENTI.md}
"""
import json, os, re, subprocess, sys
from datetime import datetime
from zoneinfo import ZoneInfo

AQUI = os.path.dirname(os.path.abspath(__file__))
SORG = "/home/user/corso-informatica-riservato/bacheca/bacheca-sorgente.json"
REPORT = "/home/user/corso-informatica-riservato/report"
INDICE_MD = os.path.join(AQUI, "..", "INDICE-DOCUMENTI.md")
EXT = {"md", "pdf", "html", "gs", "docx", "xlsx"}
RE_VER = re.compile(r"[-_ ]v(\d+(?:\.\d+)*)", re.I)
RE_CL = re.compile(r"(1\s?INF|2\s?INF|3\s?INF|4\s?TI)", re.I)


def classe(testo):
    m = RE_CL.search(testo)
    return m.group(1).replace(" ", "").upper() if m else "tutte"


def vtuple(v):
    return tuple(int(x) for x in v.split(".")) if v else ()


def date_git(report):
    """Data (primo commit che aggiunge il file) per i file di report/ fuori dalle cartelle datate."""
    out = {}
    try:
        r = subprocess.run(["git", "-C", os.path.dirname(report), "log", "--diff-filter=A", "--name-only",
                            "--format=@%as", "--", "report"], capture_output=True, text=True, timeout=120)
        cur = ""
        for riga in r.stdout.splitlines():
            if riga.startswith("@"): cur = riga[1:]
            elif riga.strip(): out[riga.strip()] = cur  # il piu vecchio vince (log va dal piu recente)
    except Exception:
        pass
    return out


def titolo_da(path, stem):
    if path.endswith(".md"):
        try:
            for riga in open(path, encoding="utf-8", errors="replace"):
                m = re.match(r"#\s+(.*)", riga)
                if m:
                    t = re.sub(r"[*`]", "", m.group(1)).strip()
                    if t: return t[:90]
                    break
        except OSError:
            pass
    t = re.sub(r"^\d{8}_", "", stem)
    return re.sub(r"\s+", " ", t.replace("_", " ").replace("-", " ")).strip()[:90]


def da_report(report):
    git = date_git(report)
    gruppi = {}
    for radice, dirs, files in os.walk(report):
        dirs[:] = [d for d in dirs if not d.startswith((".", "__"))]
        rel_dir = os.path.relpath(radice, report)
        top = rel_dir.split(os.sep)[0] if rel_dir != "." else ""
        for nome in files:
            stem, _, ext = nome.rpartition(".")
            ext = ext.lower()
            if ext not in EXT or nome.startswith((".", "~$")): continue
            rel = nome if rel_dir == "." else os.path.join(rel_dir, nome)
            m = re.fullmatch(r"\d{4}-\d{2}-\d{2}", top)
            m2 = re.match(r"(\d{4})(\d{2})(\d{2})_", nome)
            d = top if m else ("%s-%s-%s" % m2.groups() if m2 else git.get("report/" + rel.replace(os.sep, "/"), ""))
            if not d:
                d = datetime.fromtimestamp(os.path.getmtime(os.path.join(radice, nome)), ZoneInfo("Europe/Rome")).strftime("%Y-%m-%d")
            mv = RE_VER.search(stem)
            ver = mv.group(1) if mv else ""
            base = RE_VER.sub("", stem, count=1)
            cartella = "" if rel_dir == "." else rel_dir
            gruppi.setdefault((d, cartella, base), []).append((vtuple(ver), ver, ext, rel, os.path.join(radice, nome), stem))
    voci = []
    for (d, cartella, base), L in gruppi.items():
        vmax = max(x[0] for x in L)
        best = [x for x in L if x[0] == vmax]
        n = len({x[0] for x in L})
        pref = sorted(best, key=lambda x: (x[2] != "md", x[2]))[0]
        fm = sorted({x[2] for x in best})
        t = titolo_da(pref[4], pref[5])
        voci.append({"d": d, "c": classe(pref[5] + " " + t), "t": t, "f": pref[3], "v": pref[1], "fm": fm, "n": n})
    return voci


def da_indice_md(path):
    voci = []
    if not os.path.exists(path): return voci
    for riga in open(path, encoding="utf-8"):
        m = re.match(r"\s*\w+\.\s+`([^`]+)`\s*[—-]\s*(.*)", riga)
        if not m: continue
        f, resto = m.group(1), m.group(2).strip()
        mv = re.search(r"v(\d+(?:\.\d+)*)", resto)
        md_ = re.findall(r"(\d{2})/(\d{2})/(\d{4})", resto)
        d = "%s-%s-%s" % (md_[0][2], md_[0][1], md_[0][0]) if md_ else ""
        desc = re.sub(r"\s+", " ", resto)[:110]
        voci.append({"d": d, "c": classe(f), "t": os.path.basename(f), "f": f, "v": mv.group(1) if mv else "",
                     "fm": [], "n": 1, "r": 1, "x": desc})
    return voci


def main(a):
    opz = {"--sorgente": SORG, "--report": REPORT, "--indice-md": INDICE_MD}
    stampa = "--stampa" in a
    i = 0
    while i < len(a):
        if a[i] in opz and i + 1 < len(a): opz[a[i]] = a[i + 1]; i += 2
        else: i += 1
    v1, v2 = da_report(opz["--report"]), da_indice_md(opz["--indice-md"])
    voci = sorted(v1 + v2, key=lambda x: (x["d"] or "0000", x["c"], x["t"]), reverse=True)
    ora = datetime.now(ZoneInfo("Europe/Rome")).strftime("%Y-%m-%dT%H:%M:%S%z")
    ora = ora[:-2] + ":" + ora[-2:]
    ind = {"generato": ora, "fonti": {"report": len(v1), "indice_documenti": len(v2)}, "voci": voci}
    d = json.load(open(opz["--sorgente"], encoding="utf-8"))
    d["indice"] = ind
    if not stampa:
        json.dump(d, open(opz["--sorgente"], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("OK indice: %d voci da report/, %d da INDICE-DOCUMENTI.md, %d byte JSON%s" % (
        len(v1), len(v2), len(json.dumps(ind, ensure_ascii=False).encode()), " (non scritto: --stampa)" if stampa else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
