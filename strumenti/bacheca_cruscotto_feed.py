#!/usr/bin/env python3
"""Genera il feed CIFRATO del «Cruscotto lezione» della bacheca (solo libreria standard + bacheca_cifra.py).
Uso:  BACHECA_PWD=... python3 strumenti/bacheca_cruscotto_feed.py DUMP.json CLASSE GIORNO [--out FILE]
  DUMP.json = risposta di Sheets get_values sul foglio «Arrivi verifiche»: {"values": [[ts, ..., json], ...]};
  ts = «GG/MM/AAAA hh:mm:ss» (ora locale), il json (colonna 7) ha id (1inf-...), modo (avanzamento|verifica), codice, fatti, consegnata.
  GIORNO = AAAA-MM-GG. Scrive docs/bacheca/cruscotto-<classe>.enc.json (o --out).
Roster, assenti e abbinamento codice->numero del registro NON stanno qui: si leggono dal riservato
(bacheca/bacheca-sorgente.json, campo cruscotto.classi.<CLASSE>.roster, e bacheca/cruscotto-abb.json).
Regole: voto proposto = 40 + 40 x schede fatte / totale (da 40 a 80); conclusione «mancante» se tutte le schede sono giuste ma la consegna è parziale;
«fermo» = minuti dall'ultimo segnale se oltre 10. La password è solo nella variabile d'ambiente BACHECA_PWD.
"""
import json, os, sys, importlib.util
from datetime import datetime
from zoneinfo import ZoneInfo

AQUI = os.path.dirname(os.path.abspath(__file__))
RIS = "/home/user/corso-informatica-riservato/bacheca/"
TOT = 22  # schede della prova 1INF del 1/12; per altre prove si passa --tot
ROME = ZoneInfo("Europe/Rome")


def main(a):
    out, tot = None, TOT
    if "--out" in a:
        i = a.index("--out"); out = a[i + 1]; del a[i:i + 2]
    if "--tot" in a:
        i = a.index("--tot"); tot = int(a[i + 1]); del a[i:i + 2]
    if len(a) != 3:
        print(__doc__); return 2
    dump, classe, giorno = a
    pw = os.environ.get("BACHECA_PWD", "")
    if len(pw) < 8:
        print("Manca BACHECA_PWD."); return 2
    spec = importlib.util.spec_from_file_location("bacheca_cifra", os.path.join(AQUI, "bacheca_cifra.py"))
    bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)
    sorg = json.load(open(RIS + "bacheca-sorgente.json", encoding="utf-8"))
    roster = sorg["cruscotto"]["classi"][classe]["roster"]
    try:
        abb = json.load(open(RIS + "cruscotto-abb.json", encoding="utf-8")).get(classe, {})
    except Exception:
        abb = {}
    assenti = {r["n"] for r in roster if r.get("presenza") == "assente"}
    g = datetime.strptime(giorno, "%Y-%m-%d").strftime("%d/%m/%Y")
    per = {}
    for r in json.load(open(dump, encoding="utf-8"))["values"]:
        r = list(r) + [""] * (7 - len(r))
        if not str(r[0]).startswith(g):
            continue
        try:
            j = json.loads(r[6])
        except Exception:
            continue
        if not str(j.get("id", "")).lower().startswith(classe.lower() + "-"):
            continue
        cod = (j.get("codice") or str(j.get("nome", "")).replace("codice ", "")).strip().lower()
        p = per.setdefault(cod, {"fatti": 0, "ult": None, "cons": False})
        t = datetime.strptime(str(r[0]).strip(), "%d/%m/%Y %H:%M:%S").replace(tzinfo=ROME)
        if p["ult"] is None or t > p["ult"]:
            p["ult"] = t
        if j.get("modo") == "avanzamento":
            p["fatti"] = max(p["fatti"], j.get("fatti") or 0)
        elif j.get("modo") == "verifica" and j.get("consegnata"):
            p["cons"] = True
    ora = datetime.now(ROME)
    cod_di = {int(n): c.lower() for n, c in abb.items()}
    righe = []
    for r in roster:
        n = r["n"]; p = per.get(cod_di.get(n, ""))
        riga = {"n": n, "cognome": r["cognome"], "presente": "assente" if n in assenti else ("presente" if p else "da aggiornare"), "tot": tot}
        if p:
            riga.update(ultima=p["ult"].strftime("%H:%M:%S"), fatti=p["fatti"],
                        consegna="consegnato" if p["cons"] else "parziale",
                        conclusione="scritta" if p["cons"] else ("mancante" if p["fatti"] >= tot else "-"),
                        voto=round(40 + 40 * p["fatti"] / tot, 1),
                        fermo_min=max(0, int((ora - p["ult"]).total_seconds() // 60)) if (ora - p["ult"]).total_seconds() > 600 else 0,
                        ora_dato=p["ult"].strftime("%H:%M"))
        righe.append(riga)
    feed = {"classe": classe, "giorno": giorno, "aggiornato": ora.isoformat(timespec="seconds"), "righe": righe}
    dest = out or os.path.join(AQUI, "..", "docs", "bacheca", "cruscotto-%s.enc.json" % classe.lower())
    json.dump(bc.cifra_dati(feed, pw), open(dest, "w"))
    print("OK", os.path.normpath(dest), "righe con dati:", sum(1 for r in righe if "ultima" in r)); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
