#!/usr/bin/env python3
"""Genera la CRONOLOGIA delle pagine web create (solo libreria standard, nessun dato in questo file).
Legge il git log del repository PUBBLICO (docs/) e le pagine HTML del riservato (cruscotti/, solo titolo generico),
e scrive il campo «cronologia» nel SORGENTE della bacheca nel riservato (bacheca/bacheca-sorgente.json).
Poi si cifra con strumenti/bacheca_cifra.py. Uso:  python3 strumenti/bacheca_cronologia.py
Regole: una pagina = docs/<nome>/index.html, docs/anteprima/<nome>/index.html o docs/<nome>.html.
- data di creazione = primo commit che tocca la pagina (git log --no-renames: una cartella rinominata compare come ritirata + nuova);
- versioni = numero di commit sulla cartella; stato: online (esiste ora), ritirata (rimossa nella storia), anteprima (docs/anteprima/);
- se il clone è «shallow» lo si dichiara nel campo «shallow»: le date prima del primo commit visibile non sono ricostruibili;
- tipo e classe sono dedotti dal nome (regola semplice): «non provato» come classificazione;
- un titolo o nome che contiene un cognome di allievo (controllo_nomi.py) diventa generico; il dettaglio resta nel campo «dettaglio» (solo nel blob cifrato).
"""
import importlib.util, json, os, re, subprocess, sys
from datetime import datetime
from zoneinfo import ZoneInfo

AQUI = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.normpath(os.path.join(AQUI, ".."))
RIS = "/home/user/corso-informatica-riservato"
SORG = RIS + "/bacheca/bacheca-sorgente.json"
BASE = "https://nicolaregge-pulse.github.io/corso-informatica/"
ROME = ZoneInfo("Europe/Rome")


def git(repo, *a):
    return subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True, check=False).stdout


def chiave(path):
    p = path.split("/")
    if p[0] != "docs" or len(p) < 2:
        return None
    if len(p) == 2:
        return p[1][:-5] if p[1].endswith(".html") and p[1] != "index.html" else None
    if p[1] == "anteprima" and len(p) >= 4:
        return "anteprima/" + p[2], p[-1] == "index.html" and len(p) == 4
    return p[1], p[-1] == "index.html" and len(p) == 3


def tipo_di(k):
    s = k.lower()
    if s.startswith("anteprima/"): return "anteprima"
    for t, rx in (("gioco", r"gioc|asteroidi|quindici|sfida|torta|gamer|mattoni|salvadanaio|treno"),
                  ("cruscotto", r"cruscotto|monitor|prof|talpa|avanzamento|classifica|pannello|docent|live|top|diario|fabbrica|bacheca|cassaforte"),
                  ("esercizio", r"calcol|quiz|test|verifica|convers|divis|byte|binario|decimale|unicode|^2inf-if|while|lazarus|compito|recupero|controlla|monta-pc|misure|quante|rubinetto")):
        if re.search(rx, s): return t
    if re.search(r"teoria|dispens|howto|guida|lezione|novita|oggi|atlante|galleria|github|versioni|versioning", s): return "scheda"
    return "pagina allievi"


def classe_di(k):
    m = re.match(r"(?:anteprima/)?(1inf|2inf|3inf|4ti)", k.lower())
    return m.group(1).upper() if m else "tutte"


def titolo_da(testo):
    m = re.search(r"<title[^>]*>(.*?)</title>", testo or "", re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def main():
    spec = importlib.util.spec_from_file_location("cn", os.path.join(PUB, ".claude", "hooks", "controllo_nomi.py"))
    cn = importlib.util.module_from_spec(spec); spec.loader.exec_module(cn)
    shallow = git(PUB, "rev-parse", "--is-shallow-repository").strip() == "true"
    ncommit = int(git(PUB, "rev-list", "--count", "HEAD").strip() or 0)
    ora_tree = set(git(PUB, "ls-tree", "-r", "--name-only", "HEAD", "docs").split("\n"))
    pag = {}
    cur = None
    for riga in git(PUB, "log", "--no-renames", "--name-only", "--format=@%H|%aI", "--", "docs").split("\n"):
        if riga.startswith("@"):
            h, d = riga[1:].split("|"); cur = (h, datetime.fromisoformat(d).astimezone(ROME)); continue
        if not riga or not cur: continue
        c = chiave(riga)
        if not c: continue
        k, ha_index = c if isinstance(c, tuple) else (c, True)
        p = pag.setdefault(k, {"h": set(), "prima": cur[1], "ultima": cur[1], "index": False, "files": set()})
        p["h"].add(cur[0]); p["prima"] = min(p["prima"], cur[1]); p["ultima"] = max(p["ultima"], cur[1])
        p["index"] = p["index"] or ha_index
        if ha_index: p["files"].add(riga)
    out = []
    for k, p in pag.items():
        if not p["index"]: continue
        f = sorted(p["files"], key=len)[0]
        online = f in ora_tree
        titolo = ""
        if online:
            try: titolo = titolo_da(open(os.path.join(PUB, f), encoding="utf-8", errors="replace").read())
            except Exception: pass
        else:
            h = git(PUB, "log", "--diff-filter=D", "-1", "--format=%H", "--", f).strip()
            if h: titolo = titolo_da(git(PUB, "show", h + "^:" + f))
        stato = "anteprima" if k.startswith("anteprima/") and online else ("online" if online else "ritirata")
        gen = titolo or k
        nome = bool(cn.trova(k + " " + titolo))
        r = {"id": k, "titolo": "Pagina di un allievo (dettaglio nel blob)" if nome else gen, "classe": classe_di(k), "tipo": tipo_di(k), "stato": stato,
             "creata": p["prima"].isoformat(timespec="seconds"), "ultima": p["ultima"].isoformat(timespec="seconds"), "versioni": len(p["h"]),
             "url": (BASE + (k + "/" if f.endswith("/index.html") else k + ".html")) if online else ""}
        if k == "bacheca": r["id_bacheca"] = 1  # la bacheca stessa è #001
        if nome: r["dettaglio"] = k + " | " + titolo
        out.append(r)
    # pagine HTML del riservato: solo titolo generico, mai il nome del file
    ris = []
    cr = os.path.join(RIS, "cruscotti")
    if os.path.isdir(cr):
        prime = {}
        cur = None
        for riga in git(RIS, "log", "--no-renames", "--name-only", "--format=@%aI", "--", "cruscotti").split("\n"):
            if riga.startswith("@"): cur = datetime.fromisoformat(riga[1:]).astimezone(ROME); continue
            if riga.endswith(".html") and cur: prime[riga] = min(prime.get(riga, cur), cur)
        for i, (f, d) in enumerate(sorted(prime.items(), key=lambda x: x[1]), 1):
            cl = classe_di(os.path.basename(f))
            ris.append({"id": "riservato-%03d" % i, "titolo": "Cruscotto riservato del docente", "classe": cl, "tipo": "cruscotto",
                        "stato": "riservata", "creata": d.isoformat(timespec="seconds"), "ultima": d.isoformat(timespec="seconds"), "versioni": 1, "url": ""})
    sorg = json.load(open(SORG, encoding="utf-8"))
    sorg["cronologia"] = {"generata": datetime.now(ROME).isoformat(timespec="seconds"), "shallow": shallow, "commit": ncommit,
                          "pagine": sorted(out + ris, key=lambda r: r["creata"], reverse=True)}
    json.dump(sorg, open(SORG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = lambda s: sum(1 for r in out if r["stato"] == s)
    print("pagine pubbliche:", len(out), "online", n("online"), "ritirate", n("ritirata"), "anteprima", n("anteprima"), "| riservate:", len(ris), "| shallow:", shallow, "| commit:", ncommit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
