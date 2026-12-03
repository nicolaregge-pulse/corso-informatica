#!/usr/bin/env python3
"""bacheca_kit_aggiungi.py v1.0 (03/12/2026): aggiunge o aggiorna un KIT CLASSROOM nel SORGENTE della bacheca
(riservato/bacheca/bacheca-sorgente.json, chiave «kit_classroom»). Poi si cifra con strumenti/bacheca_cifra.py (o pub.sh).

Uso:
  python3 strumenti/bacheca_kit_aggiungi.py ID --classe 1INF --data 2026-12-03 --ora 2 --orario 9-10 \
      --titolo "3/12 Ora 2: argomento" --descrizione-file testo.txt --stato pronto \
      --file "Nome|URL|PIAMARTA" --link "Nome|URL|PIAMARTA" \
      --link-classroom "URL" --cartella "Nome|URL|PIAMARTA" --nota "testo"
  oppure: python3 strumenti/bacheca_kit_aggiungi.py --json kit.json   (un oggetto o una lista di oggetti con le stesse chiavi)

Chiavi del kit: id, classe, data (AAAA-MM-GG), ora (numero 1-6), orario («9-10»), titolo (formato «G/M Ora N: argomento»),
  descrizione (testo del post), file [{nome,url,account}], link [{nome,url,account}], stato (pronto | in-attesa | pubblicato),
  nota, link_classroom (URL del compito su Classroom, «» se non c'e ancora),
  cartella_consegne {nome,url,account} (cartella Drive con i compiti dei ragazzi; url «» = «link non disponibile»).
  account: PIAMARTA (Drive/Classroom/Moduli del docente) o PERSONALE (repository, riservato).
  url: https://... oppure un percorso/comando (in questo caso la pagina mostra solo il riquadro da copiare, senza bottone Apri).
Se l'ID esiste la riga si aggiorna. Controlli: nessun cognome di allievo (elenchi del riservato), campi obbligatori, stato valido.
La pagina mostra i kit degli ultimi 7 giorni e quelli in attesa, i piu recenti prima.
"""
import json, os, re, sys, importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
JSON = "/home/user/corso-informatica-riservato/bacheca/bacheca-sorgente.json"
CLASSI = ("1INF", "2INF", "3INF", "4TI")
STATI = ("pronto", "in-attesa", "pubblicato")
ACCOUNT = ("PIAMARTA", "PERSONALE")


def trova_nomi(testo):
    p = os.path.join(AQUI, "..", ".claude", "hooks", "controllo_nomi.py")
    try:
        s = importlib.util.spec_from_file_location("controllo_nomi", p)
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
        return m.trova(testo)
    except Exception as e:
        print("ATTENZIONE: controllo cognomi non eseguibile (%s)" % e); return []


def _voce(v, quale, err):
    if not isinstance(v, dict) or not str(v.get("nome", "")).strip():
        err.append("%s: serve {nome,url,account}" % quale); return None
    acc = str(v.get("account", "")).strip()
    if acc not in ACCOUNT: err.append("%s «%s»: account PIAMARTA o PERSONALE" % (quale, v.get("nome")))
    return {"nome": str(v["nome"]).strip(), "url": str(v.get("url", "")).strip(), "account": acc}


def valida(k):
    """Restituisce (kit_pulito, errori)."""
    err = []
    for c in ("id", "classe", "data", "ora", "orario", "titolo", "stato"):
        if k.get(c) in (None, ""): err.append("manca «%s»" % c)
    if err: return None, err
    if k["classe"] not in CLASSI: err.append("classe: una tra %s" % ", ".join(CLASSI))
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(k["data"])): err.append("data: AAAA-MM-GG")
    if int(k["ora"]) not in range(1, 7): err.append("ora: da 1 a 6")
    if not re.fullmatch(r"\d{1,2}-\d{1,2}", str(k["orario"])): err.append("orario: per esempio 9-10")
    if k["stato"] not in STATI: err.append("stato: %s" % ", ".join(STATI))
    if len(str(k["titolo"])) > 140: err.append("titolo: massimo 140 caratteri")
    p = {"id": str(k["id"]), "classe": k["classe"], "data": str(k["data"]), "ora": int(k["ora"]), "orario": str(k["orario"]),
         "titolo": str(k["titolo"]).strip(), "descrizione": str(k.get("descrizione", "")).strip(), "stato": k["stato"],
         "nota": str(k.get("nota", "")).strip(), "link_classroom": str(k.get("link_classroom", "")).strip()}
    p["file"] = [x for x in (_voce(v, "file", err) for v in k.get("file", [])) if x]
    p["link"] = [x for x in (_voce(v, "link", err) for v in k.get("link", [])) if x]
    p["scarica"] = [s for s in k.get("scarica", []) if isinstance(s, dict) and s.get("enc") and s.get("nome_file")]  # PDF cifrati (bacheca_file_cifra.py)
    c = k.get("cartella_consegne")
    p["cartella_consegne"] = _voce(c, "cartella_consegne", err) if c else None
    for u in [x["url"] for x in p["file"] + p["link"]] + [p["link_classroom"]]:
        if u.startswith("http") and not u.startswith("https://"): err.append("url: solo https")
    testo = " ".join([p["titolo"], p["descrizione"], p["nota"]] + [x["nome"] for x in p["file"] + p["link"]])
    n = trova_nomi(testo)
    if n: err.append("cognome di allievo nel testo: %s" % n)
    return p, err


def salva(kits):
    d = json.load(open(JSON, encoding="utf-8"))
    L = d.setdefault("kit_classroom", [])
    for k in kits:
        for i, x in enumerate(L):
            if x.get("id") == k["id"]: L[i] = k; break
        else: L.append(k)
    L.sort(key=lambda x: (x["data"], -x["ora"]), reverse=True)  # recenti prima (ora crescente dentro il giorno al disegno)
    json.dump(d, open(JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return len(L)


def triple(s):
    a = (s.split("|") + ["", "", ""])[:3]
    return {"nome": a[0], "url": a[1], "account": a[2]}


def main(a):
    if "--json" in a:
        i = a.index("--json"); dati = json.load(open(a[i + 1], encoding="utf-8"))
        kits = dati if isinstance(dati, list) else [dati]
    else:
        if not a or a[0].startswith("--"): print(__doc__); return 2
        k = {"id": a[0], "file": [], "link": []}; r = a[1:]
        m = {"--classe": "classe", "--data": "data", "--ora": "ora", "--orario": "orario", "--titolo": "titolo", "--descrizione": "descrizione",
             "--stato": "stato", "--nota": "nota", "--link-classroom": "link_classroom"}
        while r:
            f = r.pop(0)
            if not r: print(__doc__); return 2
            v = r.pop(0)
            if f in m: k[m[f]] = v
            elif f == "--descrizione-file": k["descrizione"] = open(v, encoding="utf-8").read()
            elif f == "--file": k["file"].append(triple(v))
            elif f == "--link": k["link"].append(triple(v))
            elif f == "--cartella": k["cartella_consegne"] = triple(v)
            else: print("opzione sconosciuta", f); return 2
        kits = [k]
    out, err = [], []
    for k in kits:
        p, e = valida(k)
        if e: err += ["%s: %s" % (k.get("id"), x) for x in e]
        else: out.append(p)
    if err: print("RIFIUTATO:\n- " + "\n- ".join(err)); return 1
    print("OK: %d kit scritti, %d in totale nel sorgente." % (len(out), salva(out))); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
