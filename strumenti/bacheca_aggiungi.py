#!/usr/bin/env python3
"""Aggiunge o aggiorna una riga del SORGENTE della bacheca (riservato/bacheca/bacheca-sorgente.json), poi si cifra con strumenti/bacheca_cifra.py.

Uso: python3 strumenti/bacheca_aggiungi.py ID CLASSE TIPO "Titolo" STATO URL [FILE_TESTO.md]
  URL puo essere "" (nessun link ancora); FILE_TESTO = contenuto da mostrare nella riga (facoltativo)
  CLASSE: 1INF 2INF 3INF 4TI | TIPO: voti valutazioni dispense compiti kit mail | STATO: pronto | in-attesa
L'ora (Europe/Rome) e la data sono automatiche. Se l'id esiste, la riga si aggiorna.
Controlli: titolo senza cognomi (elenchi del riservato, via .claude/hooks/controllo_nomi.py)
e url solo https://drive.google.com/.
"""
import json, os, sys, importlib.util
from datetime import datetime
from zoneinfo import ZoneInfo

AQUI = os.path.dirname(os.path.abspath(__file__))
JSON = "/home/user/corso-informatica-riservato/bacheca/bacheca-sorgente.json"  # sorgente in chiaro: SOLO nel riservato
CLASSI = ("1INF", "2INF", "3INF", "4TI", "tutte")
TIPI = ("voti", "valutazioni", "dispense", "compiti", "kit", "mail", "registri", "progetti")
STATI = ("pronto", "in-attesa")


def trova_nomi(testo):
    p = os.path.join(AQUI, "..", ".claude", "hooks", "controllo_nomi.py")
    try:
        s = importlib.util.spec_from_file_location("controllo_nomi", p)
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
        return m.trova(testo)
    except Exception as e:
        print("ATTENZIONE: controllo cognomi non eseguibile (%s)" % e); return []


def main(a):
    if len(a) not in (6, 7):
        print(__doc__); return 2
    id_, classe, tipo, titolo, stato, url = a[:6]
    err = []
    if classe not in CLASSI: err.append("classe: una tra %s" % ", ".join(CLASSI))
    if tipo not in TIPI: err.append("tipo: uno tra %s" % ", ".join(TIPI))
    if stato not in STATI: err.append("stato: pronto o in-attesa")
    if url and not url.startswith("https://drive.google.com/"): err.append("url: solo https://drive.google.com/")
    if not titolo.strip() or len(titolo) > 120: err.append("titolo: da 1 a 120 caratteri")
    n = trova_nomi(titolo)
    if n: err.append("titolo con cognome di allievo: %s" % n)
    if err:
        print("RIFIUTATO:\n- " + "\n- ".join(err)); return 1
    ora = datetime.now(ZoneInfo("Europe/Rome")).strftime("%Y-%m-%dT%H:%M:%S%z")
    ora = ora[:-2] + ":" + ora[-2:]
    d = json.load(open(JSON, encoding="utf-8"))
    riga = dict(id=id_, num=None, classe=classe, tipo=tipo, titolo=titolo.strip(), stato=stato, ora=ora, url=url)
    if len(a) == 7: riga["md"] = open(a[6], encoding="utf-8").read()
    for i, r in enumerate(d["consegne"]):
        if r["id"] == id_:
            riga["num"] = r["num"]; d["consegne"][i] = riga; break
    else:
        riga["num"] = d["prossimo_id"]; d["prossimo_id"] += 1  # ID #nnn mai riusato
        d["consegne"].append(riga)
    d["aggiornato"] = ora
    json.dump(d, open(JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("OK", id_, "#%03d" % riga["num"], ora); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
