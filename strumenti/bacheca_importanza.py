#!/usr/bin/env python3
"""Assegna `importanza` (1 = la piu importante) ai task (`attivita`) del SORGENTE della bacheca, con un criterio fisso e verificabile.

Punti per ogni task APERTO (stato diverso da eseguito, non-ricostruibili, sospesa, sospesa-non-richiesta):
  +50  il task ha `serve` (serve una decisione o un'azione di Nicola: sblocca il resto)
  +45  `richiesta_nicola` e uguale alla data di riferimento (richiesta esplicita di Nicola quel giorno)
  +30  `scadenza` (AAAA-MM-GG) e uguale o precedente alla data di riferimento (scadenza di oggi o gia passata)
  +10  stato in-corso
  +(1000-n)  campo `fissa` = n: posizione scelta da Nicola (1 = primo)
Ordine: `fissa` crescente (vince su tutto), poi punti decrescenti; a parita `priorita` crescente (vecchio numero, None in fondo), poi `num`.
Importanza dei task aperti = 1, 2, 3...; dei task chiusi = 91, 92... (stesso ordine per priorita e num).
Si salvano nel sorgente `importanza_punti` e `importanza_data`, e la chiave `criterio_importanza` (questo testo).
Nessun dato viene inventato: `richiesta_nicola` e `scadenza` si scrivono a mano solo dove il documento lo dice.

Uso:  python3 strumenti/bacheca_importanza.py [--sorgente FILE] [--data AAAA-MM-GG]   (assegna)
      python3 strumenti/bacheca_importanza.py --verifica                              (ricalcola e confronta, esce 1 se diverso)
"""
import json, sys
from datetime import datetime
from zoneinfo import ZoneInfo

SORG = "/home/user/corso-informatica-riservato/bacheca/bacheca-sorgente.json"
CHIUSI = ("eseguito", "non-ricostruibili", "sospesa", "sospesa-non-richiesta")
CRITERIO = ("Task aperti: +50 se serve una decisione o azione di Nicola ('serve'), +45 se richiesta esplicita di Nicola nel giorno di riferimento "
            "('richiesta_nicola'), +30 se scadenza oggi o passata ('scadenza'), +10 se in corso; ordine per punti, poi vecchia priorita, poi num. "
            "Importanza 1..N per gli aperti, 91.. per i chiusi.")


def punti(t, rif):
    p = 0
    if (t.get("serve") or "").strip(): p += 50
    if t.get("fissa"): p += 1000 - int(t["fissa"])  # posizione decisa da Nicola: passa avanti a tutto
    if t.get("richiesta_nicola") == rif: p += 45
    if t.get("scadenza") and str(t["scadenza"])[:10] <= rif: p += 30
    if t.get("stato") == "in-corso": p += 10
    return p


def calcola(d, rif):
    def pri(t):
        try: return int(t.get("priorita"))
        except (TypeError, ValueError): return 999
    def num(t):
        try: return int(t.get("num"))
        except (TypeError, ValueError): return 999
    def fissa(t):
        try: return int(t.get("fissa")) if t.get("fissa") else 9999
        except (TypeError, ValueError): return 9999
    aperti = sorted([t for t in d["attivita"] if t.get("stato") not in CHIUSI], key=lambda t: (fissa(t), -punti(t, rif), pri(t), num(t)))
    chiusi = sorted([t for t in d["attivita"] if t.get("stato") in CHIUSI], key=lambda t: (pri(t), num(t)))
    ris = {}
    for i, t in enumerate(aperti): ris[t["id"]] = (i + 1, punti(t, rif))
    for i, t in enumerate(chiusi): ris[t["id"]] = (91 + i, 0)
    return ris


def main(a):
    sorg = a[a.index("--sorgente") + 1] if "--sorgente" in a else SORG
    d = json.load(open(sorg, encoding="utf-8"))
    if "--verifica" in a:
        rif = d.get("importanza_data")
        if not rif: print("Mai assegnata."); return 1
        ris, errori = calcola(d, rif), 0
        for t in d["attivita"]:
            if t.get("importanza") != ris[t["id"]][0] or t.get("importanza_punti") != ris[t["id"]][1]:
                errori += 1; print("DIVERSO:", t["id"], t.get("importanza"), "atteso", ris[t["id"]])
        print("VERIFICA %s (data %s): %d task, %d differenze" % ("OK" if not errori else "FALLITA", rif, len(ris), errori))
        return 1 if errori else 0
    rif = a[a.index("--data") + 1] if "--data" in a else datetime.now(ZoneInfo("Europe/Rome")).strftime("%Y-%m-%d")
    ris = calcola(d, rif)
    for t in d["attivita"]:
        t["importanza"], t["importanza_punti"] = ris[t["id"]]
    d["importanza_data"], d["criterio_importanza"] = rif, CRITERIO
    json.dump(d, open(sorg, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for t in sorted(d["attivita"], key=lambda t: t["importanza"]):
        print("%3d  %3d pt  %-10s %s" % (t["importanza"], t["importanza_punti"], t["id"], t["titolo"][:60]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
