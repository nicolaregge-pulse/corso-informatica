#!/usr/bin/env python3
"""Aggiunge o aggiorna una riga del SORGENTE della bacheca (riservato/bacheca/bacheca-sorgente.json), poi si cifra con strumenti/bacheca_cifra.py.

Uso: python3 strumenti/bacheca_aggiungi.py [opzioni] ID CLASSE TIPO "Titolo" STATO URL [FILE_TESTO.md]
  Opzioni (v1.0 della bacheca, tutte facoltative):
    --importanza N        1 = la piu importante (default 50; per i task di solito si usa bacheca_importanza.py)
    --scadenza AAAA-MM-GG scadenza, mostrata nel task
    --perche "testo"      una riga sul perche e importante (max 200 caratteri)
    --copia-da FILE.md    ogni blocco di codice del file diventa un riquadro copiabile nelle CONSEGNE DI OGGI
                          (etichetta = ultima riga di testo prima del blocco)
    --domande FILE.json   (solo task) lista di domande {id, testo, opzioni:[...], libero:true/false}, max 6, 2-6 opzioni brevi:
                          la pagina le mostra con bottoni di risposta e «Copia risposte»; un aggiornamento senza l'opzione le conserva
    --altro "Titolo|URL"   secondo (terzo...) bottone con link drive.google.com; si puo ripetere
    --task                scrive in `attivita` (task) invece che in `consegne`; TIPO e ignorato, STATO uno degli stati dei task
  URL puo essere "" (nessun link ancora); FILE_TESTO = contenuto da mostrare nella riga (facoltativo)
  CLASSE: 1INF 2INF 3INF 4TI | TIPO: voti valutazioni dispense compiti kit mail | STATO: pronto | in-attesa
L'ora (Europe/Rome) e la data sono automatiche. Se l'id esiste, la riga si aggiorna.
Controlli: titolo senza cognomi (elenchi del riservato, via .claude/hooks/controllo_nomi.py)
e url solo https://drive.google.com/.
"""
import json, os, re, sys, importlib.util
from datetime import datetime
from zoneinfo import ZoneInfo

AQUI = os.path.dirname(os.path.abspath(__file__))
JSON = "/home/user/corso-informatica-riservato/bacheca/bacheca-sorgente.json"  # sorgente in chiaro: SOLO nel riservato
CLASSI = ("1INF", "2INF", "3INF", "4TI", "tutte")
TIPI = ("voti", "valutazioni", "dispense", "compiti", "kit", "mail", "registri", "progetti")
STATI = ("pronto", "in-attesa")
STATI_TASK = ("in-corso", "risposta-pronta", "sospesa", "aspetta-nicola", "in-coda", "progetto-pronto", "bozza-pronta", "eseguito", "non-ricostruibili", "sospesa-non-richiesta", "pronto", "in-attesa")


def trova_nomi(testo):
    p = os.path.join(AQUI, "..", ".claude", "hooks", "controllo_nomi.py")
    try:
        s = importlib.util.spec_from_file_location("controllo_nomi", p)
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
        return m.trova(testo)
    except Exception as e:
        print("ATTENZIONE: controllo cognomi non eseguibile (%s)" % e); return []


def blocchi_copia(path):
    """[{e: etichetta, t: testo}] dai blocchi ``` del file (etichetta = ultima riga non vuota prima del blocco)."""
    out, ultima, dentro, buf = [], "", False, []
    for riga in open(path, encoding="utf-8").read().splitlines():
        if riga.strip().startswith("```"):
            if dentro:
                t = "\n".join(buf).strip()
                if t: out.append({"e": ultima[:110], "t": t})
                buf, dentro = [], False
            else: dentro = True
        elif dentro: buf.append(riga)
        elif riga.strip() and not riga.startswith("#"): ultima = riga.strip().rstrip(":").strip("*")
    return out


def leggi_domande(path):
    """Valida e restituisce la lista `domande` (v1.1 della bacheca); solleva ValueError con il motivo."""
    L = json.load(open(path, encoding="utf-8"))
    if not isinstance(L, list) or not 1 <= len(L) <= 6: raise ValueError("domande: una lista da 1 a 6 voci")
    ids = set(); out = []
    for q in L:
        if not isinstance(q, dict): raise ValueError("domande: ogni voce e un oggetto")
        i, t, o = str(q.get("id", "")).strip(), str(q.get("testo", "")).strip(), q.get("opzioni")
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,8}", i) or i in ids: raise ValueError("domande: id mancante, non valido o doppio (%s)" % i)
        if not 1 <= len(t) <= 300: raise ValueError("domande %s: testo da 1 a 300 caratteri" % i)
        if not isinstance(o, list) or not 1 <= len(o) <= 6 or any(not isinstance(x, str) or not 1 <= len(x) <= 80 for x in o) or len(set(o)) != len(o):
            raise ValueError("domande %s: da 1 a 6 opzioni diverse, testo da 1 a 80 caratteri" % i)
        if len(o) < 2 and not q.get("libero"): raise ValueError("domande %s: con una sola opzione serve libero:true" % i)
        n2 = trova_nomi(t + " " + " ".join(o))
        if n2: raise ValueError("domande %s: cognome di allievo %s" % (i, n2))
        ids.add(i); out.append({"id": i, "testo": t, "opzioni": o, "libero": bool(q.get("libero"))})
    return out


def main(a):
    a = list(a); opz = {}; task = False
    altri = []
    while "--altro" in a:
        i = a.index("--altro")
        if i + 1 >= len(a): print(__doc__); return 2
        altri.append(a[i + 1]); del a[i:i + 2]
    for flag in ("--importanza", "--scadenza", "--perche", "--copia-da", "--domande"):
        if flag in a:
            i = a.index(flag)
            if i + 1 >= len(a): print(__doc__); return 2
            opz[flag] = a[i + 1]; del a[i:i + 2]
    if "--task" in a: a.remove("--task"); task = True
    if len(a) not in (6, 7):
        print(__doc__); return 2
    id_, classe, tipo, titolo, stato, url = a[:6]
    err = []
    if classe not in CLASSI: err.append("classe: una tra %s" % ", ".join(CLASSI))
    if not task and tipo not in TIPI: err.append("tipo: uno tra %s" % ", ".join(TIPI))
    if not task and stato not in STATI: err.append("stato: pronto o in-attesa")
    if task and stato not in STATI_TASK: err.append("stato task: uno tra %s" % ", ".join(STATI_TASK))
    imp = None
    if "--importanza" in opz:
        try: imp = int(opz["--importanza"]); assert imp >= 1
        except Exception: err.append("importanza: intero da 1 in su")
    if "--scadenza" in opz and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", opz["--scadenza"]): err.append("scadenza: AAAA-MM-GG")
    if len(opz.get("--perche", "")) > 200: err.append("perche: massimo 200 caratteri")
    domande = []
    if "--domande" in opz:
        if not task: err.append("domande: solo con --task")
        else:
            try: domande = leggi_domande(opz["--domande"])
            except (OSError, ValueError) as e: err.append(str(e))
    altri_ok = []
    for x in altri:
        t, _, u = x.partition("|")
        if not t.strip() or not u.startswith("https://drive.google.com/"): err.append("altro: «Titolo|https://drive.google.com/...»")
        else: altri_ok.append({"titolo": t.strip(), "url": u.strip()})
    copia = []
    if "--copia-da" in opz:
        try: copia = blocchi_copia(opz["--copia-da"])
        except OSError as e: err.append("copia-da: %s" % e)
    for x in [opz.get("--perche", "")] + [c["t"] for c in copia]:
        n2 = trova_nomi(x) if x else []
        if n2: err.append("testo con cognome di allievo: %s" % n2)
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
    if task: del riga["tipo"]
    riga["importanza"] = imp if imp is not None else 50  # default 50
    if "--scadenza" in opz: riga["scadenza"] = opz["--scadenza"]
    if "--perche" in opz: riga["perche"] = opz["--perche"]
    if copia: riga["copia"] = copia
    if domande: riga["domande"] = domande
    if altri_ok: riga["altri"] = altri_ok
    if len(a) == 7: riga["md"] = open(a[6], encoding="utf-8").read()
    lista = d["attivita" if task else "consegne"]
    for i, r in enumerate(lista):
        if r["id"] == id_:
            riga["num"] = r["num"]
            if imp is None and "importanza" in r: riga["importanza"] = r["importanza"]  # un aggiornamento non azzera l'importanza
            for k in ("domande", "altri", "fissa", "serve", "richiesta_nicola", "scadenza", "punto", "importanza_punti", "importanza_data"):
                if k not in riga and k in r: riga[k] = r[k]  # un aggiornamento non perde domande e bottoni
            lista[i] = riga; break
    else:
        riga["num"] = d["prossimo_id"]; d["prossimo_id"] += 1  # ID #nnn mai riusato
        lista.append(riga)
    d["aggiornato"] = ora
    json.dump(d, open(JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("OK", id_, "#%03d" % riga["num"], ora); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
