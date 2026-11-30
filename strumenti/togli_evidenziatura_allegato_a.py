#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Toglie l'evidenziazione alle righe svolte di un file Allegato A (PFP) scaricato dalla scuola, versione 1.0 (30/11/2026, ordine del docente).

Procedura: `programmi-ufficiali/2026-27/COME-SI-AGGIORNA-ALLEGATO-A.md` v1.7. Il docente scarica la copia FRESCA dal Drive (account PIAMARTA) e la manda in chat;
questo strumento la elabora e scrive un file NUOVO (mai sopra il file di partenza); il docente lo ricarica come nuova versione dello stesso file.

Che cosa fa (e solo questo):
  - legge l'elenco delle righe attese (ATTESE.json: classe, annualità dell'anno in corso, righe di classe «A» = svolte e segnate sul registro);
  - per ogni riga attesa cerca UN paragrafo nel blocco «Regge» di quella competenza e di quell'annualità, con lo stesso testo; se non lo trova, o lo trova
    più volte, si FERMA senza scrivere niente;
  - toglie l'evidenziazione (qualunque colore: giallo, verde, altro; anche lo sfondo w:shd) alle parti di testo di quei paragrafi;
  - non cambia il testo, non tocca le righe degli altri docenti (nemmeno il loro giallo o bianco), non tocca le annualità degli anni scorsi (il verde resta
    com'è), non aggiunge né toglie voci (R5.2);
  - riapre il file scritto e lo confronta con quello di partenza con `confronto_allegato_a.py --attese` (testo identico, cambiate solo le righe attese,
    nessun'altra riga ricolorata, nessuna riga attesa rimasta evidenziata). Se il controllo non è OK, cancella il file scritto e dice perché (uscita 1).
Uso: python3 strumenti/togli_evidenziatura_allegato_a.py PRIMA.docx --attese ATTESE.json --out DOPO.docx [--dry-run] [--json]
     --dry-run: elenca che cosa cambierebbe, non scrive nulla.
Uscite: 0 = file scritto e controllo OK (o dry-run senza problemi); 1 = problema (elenco o controllo non OK, nessun file lasciato); 2 = uso sbagliato.
Non legge i nomi degli allievi, non scrive su Drive, non manda mail.
"""
import json, os, sys
import docx
from docx.oxml.ns import qn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import confronto_allegato_a as c


def togli_in_paragrafo(p_el):
    """toglie highlight e sfondo (w:shd) dalle sole parti di testo del paragrafo; restituisce quante parti ha cambiato"""
    n = 0
    p = docx.text.paragraph.Paragraph(p_el, None)
    for r in p.runs:
        if not r.text.strip():
            continue
        tocca = False
        if r.font.highlight_color is not None:
            r.font.highlight_color = None
            tocca = True
        rpr = r._r.rPr
        if rpr is not None:
            for shd in rpr.findall(qn("w:shd")):
                fill = (shd.get(qn("w:fill")) or "").upper()
                if fill and fill not in ("AUTO", "FFFFFF"):
                    rpr.remove(shd)
                    tocca = True
        n += 1 if tocca else 0
    return n


def elabora(prima, attese_path, out, dry=False):
    attese = c.carica_attese(attese_path)
    rows = c.leggi(prima)
    trovate = c.trova_attese(rows, attese)
    errori = ["%s/%s «%s»: %s" % (r["comp"], attese["anno"], r["testo"][:70], e) for r, i, e in trovate if e]
    piano = [(r, i) for r, i, e in trovate if not e]
    da_togliere = [(r, i) for r, i in piano if c.evidenziata(rows[i]["colore"])]
    gia = [(r, i) for r, i in piano if not c.evidenziata(rows[i]["colore"])]
    rapporto = {"classe": attese["classe"], "anno": attese["anno"], "attese": len(trovate), "da_togliere": len(da_togliere),
                "gia_senza_evidenziazione": len(gia), "errori_elenco": errori, "file_scritto": None, "controllo": None, "ok": False}
    if errori:
        return rapporto
    if dry:
        rapporto["ok"] = True
        rapporto["dry_run"] = [{"comp": r["comp"], "testo": r["testo"][:80], "colore_prima": rows[i]["colore"]} for r, i in da_togliere]
        return rapporto
    if os.path.exists(out):
        rapporto["errori_elenco"] = ["il file di uscita esiste già (non si sovrascrive mai): " + out]
        return rapporto
    if os.path.abspath(out) == os.path.abspath(prima):
        rapporto["errori_elenco"] = ["uscita uguale al file di partenza"]
        return rapporto
    d = docx.Document(prima)
    allp = list(d.element.body.iter(qn("w:p")))
    for r, i in da_togliere:
        togli_in_paragrafo(allp[i])
    d.save(out)
    ctrl = c.confronta_attese(prima, out, attese)
    rapporto["file_scritto"] = out
    rapporto["controllo"] = {"ok": ctrl["ok"], "testo_identico": ctrl["testo_identico"], "righe_attese_cambiate": ctrl["righe_attese_cambiate"],
                             "altri_cambi": ctrl["altri_cambi"], "testo": c.verdetto_attese(ctrl)}
    rapporto["ok"] = ctrl["ok"]
    if not ctrl["ok"]:
        os.remove(out)
        rapporto["file_scritto"] = None
    return rapporto


def main(argv):
    js = "--json" in argv
    dry = "--dry-run" in argv
    args = [a for a in argv if a not in ("--json", "--dry-run")]
    try:
        out = args[args.index("--out") + 1] if "--out" in args else None
        att = args[args.index("--attese") + 1]
        prima = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] not in ("--out", "--attese"))][0]
    except (ValueError, IndexError):
        print(__doc__)
        return 2
    if not out and not dry:
        print(__doc__)
        return 2
    r = elabora(prima, att, out, dry)
    if js:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print("Classe %s, annualità %s: righe attese %d, da togliere %d, già senza evidenziazione %d." % (r["classe"], r["anno"], r["attese"], r["da_togliere"], r["gia_senza_evidenziazione"]))
        for e in r["errori_elenco"]:
            print("  PROBLEMA: " + e)
        if r.get("dry_run"):
            for x in r["dry_run"]:
                print("  toglierebbe (comp. %s, era %s): «%s»" % (x["comp"], x["colore_prima"], x["testo"]))
        if r["controllo"]:
            print("Controllo DOPO: " + r["controllo"]["testo"])
        if r["file_scritto"]:
            print("File scritto: " + r["file_scritto"])
        print("ESITO: " + ("OK" if r["ok"] else "NON OK, nessun file scritto"))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
