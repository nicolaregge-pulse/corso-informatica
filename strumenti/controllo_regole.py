#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""controllo_regole.py v1.0 (01/12/2026) - controllo MECCANICO delle regole di comunicazione e di pagina.

Ordine del docente (1/12/2026): «stessi errori da mesi; serve un controllo meccanico, non di memoria».
Le regole si leggono ALLA FONTE (CLAUDE.md, GUIDA-MESSAGGI-AL-DOCENTE.md, ...) a ogni esecuzione e ogni violazione
le cita con file:riga e testo verbatim. Solo libreria standard. Uso: vedi strumenti/LEGGIMI-controllo_regole.md.

Privacy: i cognomi veri (config/nomi-controllo.json del riservato) non vengono mai stampati.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

VERSIONE = "1.3"  # 1.3 (01/12/2026): NOTA-INTERNA esclude l'etichetta «PER NICOLA n:»; 1.2 (01/12/2026): controllo TITOLO-REGISTRO (max 65 caratteri); 1.1 (01/12/2026): il registro dei post legge solo le righe PUBBLICATO di report/PUBBLICATI-CLASSROOM.md
PUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RIS = os.environ.get("CORSO_RISERVATO", "/home/user/corso-informatica-riservato")
SCRATCH = os.environ.get("CORSO_SCRATCH", "/tmp/claude-0/-home-user/b09df496-825b-5f09-8a08-1a0a65c53666/scratchpad")
COMMIT_RUBINETTO_VECCHIO = "9ca3050f"
# 02/12/2026, decisione scritta di Nicola: «teniamo solo [la cornice] verde per quando ci sono le comunicazioni e tutto il resto
# andrà su una pagina HTML dedicata». Finché è True i kit con cornici rosse 🟥 e blu 🟦 sono SOSPESI: check_cornici non segnala più
# le regole «rosso» e «blu» e check_un_file (più file/PDF in un messaggio) non segnala nulla. Restano attivi cornice VERDE,
# cognomi, 🔴, max 5 righe, prova, link, acronimi, titolo registro. False = vecchio comportamento.
KIT_COLORATI_SOSPESI = True

# ---------------------------------------------------------------- fonti delle regole (lette ogni volta)
ORDINE = "ordine del docente 1/12/2026 (non ancora scritto in un file di regole)"
FONTI = {
    "cognome": {"fonti": [("CLAUDE.md", "In chat i nomi sono permessi e richiesti"),
                          ("CLAUDE.md", "4. In chat gli allievi si indicano solo con il COGNOME"),
                          ("REGOLE-NOSTRE-CLAUDE-NICOLA.md", "**Nomi doppi:**")],
                "nota": "Ordine 1/12/2026: l'identificativo/codice allievo e' il COGNOME (+ nome solo per gli omonimi), mai «Nome I.»"},
    "cognome_v211": {"fonti": [("CLAUDE.md", "12. v2.11 (13/11/2026)")], "nota": None},
    "cognome_pubblico": {"fonti": [("CLAUDE.md", "Nomi completi, voti dettagliati"),
                                   ("CLAUDE.md", "Nel pubblico i ragazzi compaiono solo come")],
                         "nota": "Ordine 1/12/2026: nel pubblico nessun cognome vero in file, commit e test (nomi inventati)"},
    "verde": {"fonti": [("GUIDA-MESSAGGI-AL-DOCENTE.md", "**Verde** (🟩)"),
                        ("GUIDA-MESSAGGI-AL-DOCENTE.md", "La prima riga di ogni messaggio resta la cosa bloccante")], "nota": None},
    "rosso": {"fonti": [("GUIDA-MESSAGGI-AL-DOCENTE.md", "**Rosso** (🟥)"),
                        ("GUIDA-MESSAGGI-AL-DOCENTE.md", "Niente registro, quiz, «Non provato»"),
                        ("GUIDA-MESSAGGI-AL-DOCENTE.md", "4) nel kit Classroom niente altro testo dopo l'ultima riga rossa")], "nota": None},
    "blu": {"fonti": [("GUIDA-MESSAGGI-AL-DOCENTE.md", "**Blu** (🟦)"),
                      ("GUIDA-MESSAGGI-AL-DOCENTE.md", "**Ordine esatto con un documento"),
                      ("GUIDA-MESSAGGI-AL-DOCENTE.md", "**OGNI DOCUMENTO HA I QUADRATINI BLU")], "nota": None},
    "poche_righe": {"fonti": [("CLAUDE.md", "Poche righe. In ora di lezione")],
                    "nota": "Il limite di 5 righe e' l'ordine del docente 1/12/2026; il file dice solo «Poche righe»"},
    "prima_riga": {"fonti": [("CLAUDE.md", "Prima riga: la cosa bloccante, da sola"),
                             ("CLAUDE.md", "Ogni passo è una frase che comincia con il verbo")],
                   "nota": "Ordine 1/12/2026: 🔴 solo in prima riga e con un verbo d'azione imperativo"},
    "prova": {"fonti": [("CLAUDE.md", "«Fatto», «pubblicato», «non ha consegnato»")], "nota": None},
    "un_file": {"fonti": [("GUIDA-MESSAGGI-AL-DOCENTE.md", "un solo kit e un solo PDF in questa risposta")],
                "nota": "Ordine 1/12/2026: un solo SendUserFile per messaggio"},
    "nota_interna": {"fonti": [("CLAUDE.md", "Poche righe. In ora di lezione"),
                               ("CLAUDE.md", "Prima riga: la cosa bloccante, da sola")],
                     "nota": "Ordine 1/12/2026: niente note per altre chat nel testo che va a Nicola"},
    "post_esistente": {"fonti": [("CLAUDE.md", "se il post esiste già si modifica, non si crea un doppione"),
                                 ("CHECKLIST-LEZIONE.md", "se il post esiste già si modifica, non si crea (#174")], "nota": None},
    "link": {"fonti": [("CLAUDE.md", "3quater. **Riferimenti sempre utilizzabili"),
                       ("CLAUDE.md", "3bis. **Regola fondamentale (10/11/2026, docente)")], "nota": None},
    "titolo_registro": {"fonti": [("CLAUDE.md", "Testo per il registro: una frase di circa 40 caratteri"),
                                  ("CLAUDE.md", "Titoli per il registro: al massimo 65 caratteri")],
                        "nota": "Ordine di Nicola 1/12/2026: max 65 caratteri, essenziale all'inizio; il campo «Argomento» di DIDAweb tronca "
                                "(1/12/2026: 78 caratteri tagliati a 68, «banda condivisa» perso). Regola in CLAUDE.md v2.12 (02bis)"},
    "acronimi": {"fonti": [("METODOLOGIA-CORSO.md", "## 14 Glossario delle sigle"),
                           ("CLAUDE.md", "Frasi da quinta elementare")],
                 "nota": "Ordine 1/12/2026: sigle (PUBB, PFP, PPP, Allegato A...) spiegate nello stesso messaggio"},
}
_CACHE = {}


def _righe_file(nome):
    if nome not in _CACHE:
        try:
            _CACHE[nome] = open(os.path.join(PUB, nome), encoding="utf-8").read().splitlines()
        except OSError:
            _CACHE[nome] = []
    return _CACHE[nome]


def trova_fonte(nome, sotto):
    for i, r in enumerate(_righe_file(nome), 1):
        if sotto in r:
            return i, r.strip()
    return None, None


def cita(regola):
    """Righe «testo verbatim» (file:riga) per la regola; FONTE NON TROVATA se la sorgente e' cambiata."""
    out = []
    for nome, sotto in FONTI[regola]["fonti"]:
        n, testo = trova_fonte(nome, sotto)
        if n is None:
            out.append("FONTE NON TROVATA: %s non contiene «%s»" % (nome, sotto))
        else:
            t = testo if len(testo) <= 330 else testo[:330] + "…"
            out.append("«%s» (%s:%d)" % (t, nome, n))
    if FONTI[regola]["nota"]:
        out.append("[%s]" % FONTI[regola]["nota"])
    return out


# ---------------------------------------------------------------- cognomi veri (mai stampati)
_COGN = None


def cognomi_veri():
    global _COGN
    if _COGN is not None:
        return _COGN
    nomi, comuni = set(), set()
    try:
        d = json.load(open(os.path.join(RIS, "config", "nomi-controllo.json"), encoding="utf-8"))
        comuni = {x.lower() for x in d.get("parole_comuni", [])}
        for x in d.get("nomi", []):
            for p in re.split(r"[\s']+", str(x)):
                if len(p) >= 4:
                    nomi.add(p.lower())
    except Exception:
        pass
    for f in glob.glob(os.path.join(RIS, "config", "*presenti*.json")) + glob.glob(os.path.join(RIS, "config", "*elenco*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        voci = d if isinstance(d, list) else (d.get("presenti") or d.get("elenco") or [])
        for v in voci:
            if isinstance(v, str):
                p = v.replace("'", " ").split()
                if p and len(p[0]) >= 4:
                    nomi.add(p[0].lower())
    _COGN = nomi - comuni
    return _COGN


def _rx_cognomi():
    c = cognomi_veri()
    if not c:
        return None
    return re.compile(r"(?<![A-Za-zÀ-ÿ])(?:%s)(?![A-Za-zÀ-ÿ])" % "|".join(re.escape(x) for x in sorted(c, key=len, reverse=True)), re.I)


def maschera(testo):
    rx = _rx_cognomi()
    return rx.sub("***", testo) if rx else testo


# ---------------------------------------------------------------- violazioni
def V(tipo, file, riga, estratto, regola):
    e = re.sub(r"\s+", " ", estratto or "").strip()
    e = maschera(e)
    return {"tipo": tipo, "file": file, "riga": riga, "estratto": e[:140] + ("…" if len(e) > 140 else ""), "regola": regola}


def stampa(v):
    print("[%s] %s:%s" % (v["tipo"], v["file"], v["riga"]))
    if v["estratto"]:
        print("    estratto: %s" % v["estratto"])
    for r in cita(v["regola"]):
        print("    regola:   %s" % r)


# ---------------------------------------------------------------- segmentazione in riquadri di codice
RX_RECINTO = re.compile(r"^\s*(```|~~~)")


def segmenta(testo):
    """Lista di ('t', n, riga) e ('b', n_inizio, [(n, riga), ...]) con n = numero di riga (da 1)."""
    out, dentro, chius, buf, ini = [], False, None, [], 0
    for n, r in enumerate(testo.splitlines(), 1):
        m = RX_RECINTO.match(r)
        if not dentro:
            if m:
                dentro, chius, buf, ini = True, m.group(1), [], n
            else:
                out.append(("t", n, r))
        elif r.strip().startswith(chius):
            dentro = False
            out.append(("b", ini, buf))
        else:
            buf.append((n, r))
    if dentro:
        out.append(("b", ini, buf))
    return out


def riga_di(simbolo, r):
    return re.fullmatch(r"\s*(?:%s\s*){3,}" % simbolo, r) is not None


RX_DOC = re.compile(r"📄.*⬇")
RX_FILE = re.compile(r"\[file\b[^\]]*\]|SendUserFile", re.I)
RX_ETICHETTA = re.compile(r"^\W*(TITOLO|OGGETTO)\b[^\n]{0,40}$")
RX_URL = re.compile(r"https?://[^\s)\]>»\"'`]+")
RX_ACCOUNT = re.compile(r"PIAMARTA|PERSONALE")


def _vuota_o_ok(r):
    return (not r.strip()) or riga_di("🟦", r) or riga_di("🟥", r) or riga_di("🟩", r) or RX_DOC.search(r) or RX_FILE.search(r)


# ---------------------------------------------------------------- 1) COGNOMI
RX_ID_CONTESTO = re.compile(r"placeholder|input|codice|scrivi|inserisci|digita|entra|accesso|identific|esempio|اكتب|写|输入|iniziale|cognome|nome e ", re.I)
RX_ID = [
    re.compile(r"iniziale\s+del\s+cognome", re.I),
    re.compile(r"non\s+scrivere\s+il\s+cognome\s+intero", re.I),
    re.compile(r"nome\s+e\s+(?:l[’']\s*)?iniziale", re.I),
    re.compile(r"(?:الحرف\s+الأول|أول\s+حرف)\s+من\s+(?:اسم\s+)?(?:العائلة|اللقب)|اسم\s+العائلة\s+كامل"),
    re.compile(r"姓(?:氏)?的?(?:首字母|第一个字母)|不要(?:写|输入)(?:完整|全部|整个)的?姓"),
    re.compile(r"\\s\+?\[A-Z[^\]]*\]\\\."),
]
RX_NOME_I = re.compile(r"Nome\s+I\.")
RX_ESEMPIO_NI = re.compile(r"[«\"“']\s*[A-ZÀ-Ý][a-zà-ÿ]{2,}\s+[A-ZÀ-Ý]\.\s*[»\"”']")
RX_COGNOME_NOME = re.compile(r"COGNOME\s+Nome")


def check_cognome_pagina(nome_file, testo):
    out = []
    for n, r in enumerate(testo.splitlines(), 1):
        hit = any(rx.search(r) for rx in RX_ID)
        ctx = RX_ID_CONTESTO.search(r) is not None
        if not hit and ctx and (RX_NOME_I.search(r) or RX_ESEMPIO_NI.search(r)):
            hit = True
        if hit:
            out.append(V("COGNOME", nome_file, n, r, "cognome"))
    return out


def check_cognome_messaggio(nome_file, testo):
    out = []
    for n, r in enumerate(testo.splitlines(), 1):
        if any(rx.search(r) for rx in RX_ID[:3]) or RX_NOME_I.search(r) or (RX_ESEMPIO_NI.search(r) and RX_ID_CONTESTO.search(r)):
            out.append(V("COGNOME", nome_file, n, r, "cognome"))
        elif RX_COGNOME_NOME.search(r):
            out.append(V("COGNOME", nome_file, n, r, "cognome_v211"))
    return out


def check_cognome_vero(nome_file, testo, dove="file"):
    rx = _rx_cognomi()
    out = []
    if rx is None:
        return out
    for n, r in enumerate(testo.splitlines(), 1):
        if rx.search(r):
            v = V("COGNOME-VERO", nome_file, n, "cognome vero presente in %s:%d" % (nome_file, n), "cognome_pubblico")
            v["estratto"] = "cognome vero presente in %s:%d (non stampato)" % (nome_file, n)
            out.append(v)
    return out


# ---------------------------------------------------------------- 2) cornici, 3) max 5 righe
def check_cornici(nome_file, testo, modo):
    out = []
    items = segmenta(testo)
    rossi = [i for i, it in enumerate(items) if it[0] == "t" and riga_di("🟥", it[2])]
    blu = [i for i, it in enumerate(items) if it[0] == "t" and riga_di("🟦", it[2])]
    verdi = [i for i, it in enumerate(items) if it[0] == "t" and riga_di("🟩", it[2])]

    def riga_item(i):
        it = items[i]
        return it[1]

    # blu: coppie, mai testo in mezzo
    if len(blu) % 2:
        out.append(V("CORNICE", nome_file, riga_item(blu[-1]), "riga 🟦 senza la riga che la chiude", "blu"))
    for a in range(0, len(blu) - 1, 2):
        dentro = items[blu[a] + 1:blu[a + 1]]
        etichetta = any(it[0] == "t" and RX_DOC.search(it[2]) for it in dentro)
        file_ = any(it[0] == "t" and RX_FILE.search(it[2]) for it in dentro)
        for it in dentro:
            if it[0] == "b" or (it[0] == "t" and not _vuota_o_ok(it[2])):
                out.append(V("CORNICE", nome_file, it[1], it[2] if it[0] == "t" else "riquadro tra due righe 🟦",
                             "blu"))
                break
        if not (etichetta and file_):
            out.append(V("CORNICE", nome_file, riga_item(blu[a]), "tra le due righe 🟦 mancano «📄 NOME ⬇️» e [file]", "blu"))

    ultimo = None
    for it in reversed(items):
        if (it[0] == "t" and it[2].strip()) or it[0] == "b":
            ultimo = it
            break

    if rossi:  # kit Classroom / kit quiz
        if len(rossi) < 2:
            out.append(V("CORNICE", nome_file, riga_item(rossi[0]), "cornice rossa non chiusa", "rosso"))
        else:
            for it in items[rossi[0] + 1:rossi[-1]]:
                if it[0] == "t" and not _vuota_o_ok(it[2]) and not RX_ETICHETTA.match(it[2].strip().strip("*")):
                    out.append(V("CORNICE", nome_file, it[1], it[2], "rosso"))
            for it in items[rossi[-1] + 1:]:
                if (it[0] == "t" and it[2].strip()) or it[0] == "b":
                    out.append(V("CORNICE", nome_file, it[1], it[2] if it[0] == "t" else "riquadro dopo la cornice rossa", "rosso"))
                    break
            # TITOLO e OGGETTO ciascuno in un riquadro
            etichette = {}
            for i, it in enumerate(items):
                if it[0] == "t":
                    m = RX_ETICHETTA.match(it[2].strip().strip("*"))
                    if m:
                        succ = next((x for x in items[i + 1:] if (x[0] == "t" and x[2].strip()) or x[0] == "b"), None)
                        etichette[m.group(1)] = bool(succ and succ[0] == "b")
            url_box = any(it[0] == "b" and any(RX_URL.search(r) for _, r in it[2]) for it in items)
            quiz = not etichette and url_box
            if (modo == "kit" or etichette) and not quiz:
                for e in ("TITOLO", "OGGETTO"):
                    if not etichette.get(e):
                        out.append(V("CORNICE", nome_file, riga_item(rossi[0]), "%s non e' in un riquadro di codice" % e, "rosso"))
    else:
        if blu and ultimo and ultimo[0] == "t" and riga_di("🟦", ultimo[2]):
            out.append(V("CORNICE", nome_file, ultimo[1], "il messaggio finisce con una riga 🟦", "blu"))
        if len(verdi) % 2:
            out.append(V("CORNICE", nome_file, riga_item(verdi[-1]), "riga 🟩 senza la riga che la chiude", "verde"))
        # testo fuori dalla cornice verde (la prima riga non vuota e' la cosa bloccante: esente)
        dentro_verde, in_blu, primo, fuori = False, False, True, []
        for it in items:
            if it[0] == "t":
                r = it[2]
                if riga_di("🟩", r):
                    dentro_verde = not dentro_verde
                    continue
                if riga_di("🟦", r):
                    in_blu = not in_blu
                    continue
                if not r.strip():
                    continue
                if primo:
                    primo = False
                    continue
                if not dentro_verde and not in_blu:
                    fuori.append(it)
            else:
                primo = False
                if not dentro_verde and not in_blu:
                    fuori.append(("t", it[1], "riquadro di codice fuori dalla cornice 🟩"))
        if fuori:
            out.append(V("CORNICE", nome_file, fuori[0][1], "%s [+%d righe fuori dalla cornice 🟩]" % (fuori[0][2], len(fuori) - 1), "verde"))
    if KIT_COLORATI_SOSPESI:
        out = [v for v in out if v["regola"] not in ("rosso", "blu")]
    return out


def check_max_righe(nome_file, testo, massimo=5):
    n_t, prima = 0, None
    for it in segmenta(testo):
        if it[0] == "t":
            r = it[2]
            if _vuota_o_ok(r) or RX_ETICHETTA.match(r.strip().strip("*")):
                continue
            n_t += 1
            if n_t == massimo + 1:
                prima = it[1]
    if n_t > massimo:
        return [V("MAX-RIGHE", nome_file, prima, "%d righe di testo fuori dai riquadri (massimo %d)" % (n_t, massimo), "poche_righe")]
    return []


# ---------------------------------------------------------------- 4) 🔴
VERBI = set("""firma premi clicca apri scrivi incolla copia pubblica rispondi scegli conferma manda invia controlla dimmi decidi vai entra esci
aspetta chiama metti leggi avvia riavvia sblocca accetta carica scarica salva seleziona aggiungi togli dai fammi dammi usa lancia fai
cambia modifica crea elimina cancella ricarica spegni accendi collega scollega sostituisci porta prendi guarda dai cerca registra
trascina rispondimi autorizza approva rifiuta ferma riprendi connetti ripristina rinomina sposta consegna firmami""".split())


def check_rosso(nome_file, testo):
    out = []
    righe = [(it[1], it[2]) for it in segmenta(testo) if it[0] == "t" and it[2].strip()]
    for i, (n, r) in enumerate(righe):
        if "🔴" not in r:
            continue
        if i != 0 or not r.lstrip().startswith("🔴"):
            out.append(V("ROSSO", nome_file, n, r, "prima_riga"))
            continue
        w = re.sub(r"^[\W_]+", "", r.lstrip()[1:]).split()
        parola = re.sub(r"\W+$", "", w[0]).lower() if w else ""
        if parola not in VERBI:
            out.append(V("ROSSO", nome_file, n, r, "prima_riga"))
    return out


# ---------------------------------------------------------------- 5) prova
RX_PAROLE_PROVA = re.compile(r"\b(?:fatt[oai]|fatta|verificat[oaie]|pubblicat[oaie])\b", re.I)
RX_PAROLE_PROVA_DOC = re.compile(r"\b(?:verificat[oaie]|pubblicat[oaie])\b", re.I)
RX_NEG = re.compile(r"\b(?:non|mai|nulla|niente|nessun\w*|senza|ancora|da|di|il|se|quando|finché|finche)\s+(?:\w+\s+){0,2}$", re.I)
RX_ORA = re.compile(r"\b(?:[01]?\d|2[0-3]):[0-5]\d\b|\balle\s+\d{1,2}[.:][0-5]\d\b|\bore\s+\d{1,2}\b")
RX_DATA = re.compile(r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b")
RX_FONTE = re.compile(r"\b(?:letto|letta|fonte|verifica_lezione|VERDE|git|commit|output|esito|screenshot|registro|foglio|log|controllo|Playwright|Classroom)\b", re.I)


def check_prova(nome_file, testo, documento=False):
    rx = RX_PAROLE_PROVA_DOC if documento else RX_PAROLE_PROVA
    corpo = "\n".join(it[2] for it in segmenta(testo) if it[0] == "t")
    ha_ora = RX_ORA.search(corpo) is not None or (documento and RX_DATA.search(corpo) is not None)
    ha_fonte = RX_FONTE.search(corpo) is not None
    if ha_ora and ha_fonte:
        return []
    out = []
    for it in segmenta(testo):
        if it[0] != "t":
            continue
        r = it[2]
        if re.search(r"non\s+provat", r, re.I):
            continue
        for m in rx.finditer(r):
            if RX_NEG.search(r[:m.start()]):
                continue
            out.append(V("PROVA", nome_file, it[1], r, "prova"))
            break
    return out


# ---------------------------------------------------------------- 6) un file, note interne
RX_NOTE = re.compile(r"NOTA\s+PER\s+(?:TE|NICOLA|L['’]ALTR\w+)|non\s+per\s+Nicola|\bBOZZA\b|\bOK\s*(?:n\b|\d+\b)|nota\s+interna|altra\s+chat|altro\s+Claude", re.I)


def check_un_file(nome_file, testo):
    if KIT_COLORATI_SOSPESI:
        return []
    marcatori = [(it[1], it[2]) for it in segmenta(testo) if it[0] == "t" and RX_FILE.search(it[2])]
    if len(marcatori) > 1:
        return [V("UN-FILE", nome_file, marcatori[1][0], "%d invii di file in un solo messaggio (ne serve uno)" % len(marcatori), "un_file")]
    return []


def check_note_interne(nome_file, testo):
    out = []
    for n, r in enumerate(testo.splitlines(), 1):
        if RX_NOTE.search(r):
            out.append(V("NOTA-INTERNA", nome_file, n, r, "nota_interna"))
    return out


# ---------------------------------------------------------------- 7) post esistente
RX_TITOLO = re.compile(r"\b\d{1,2}/\d{1,2}\s+Ora\s+[1-6]\s*:\s*[^|`\n]+")


def _norm_titolo(t):
    return re.sub(r"\s+", " ", t).strip().lower().rstrip(" .")


def carica_registro(extra_file=None):
    """Titoli gia' pubblicati: righe «post Classroom ... pubblicato» di LINK-UTILI.md, report/*/PUBBLICATI*.md, --post-esistenti."""
    titoli = set()
    fonti = []
    lu = os.path.join(RIS, "report", "LINK-UTILI.md")
    if os.path.exists(lu):
        fonti.append("LINK-UTILI.md")
        for r in open(lu, encoding="utf-8", errors="replace"):
            if re.search(r"post\s+classroom", r, re.I) and re.search(r"pubblicat", r, re.I):
                m = RX_TITOLO.search(r)
                if m:
                    titoli.add(_norm_titolo(m.group(0)))
    for f in glob.glob(os.path.join(RIS, "report", "*", "PUBBLICATI*.md")) + glob.glob(os.path.join(RIS, "report", "PUBBLICATI*.md")):
        fonti.append(os.path.relpath(f, RIS))
        for r in open(f, encoding="utf-8", errors="replace"):
            # solo le righe di tabella con stato «PUBBLICATO...» nell'ultima cella (le righe «non provato» non contano)
            celle = [c.strip() for c in r.strip().strip("|").split("|")]
            if len(celle) < 6 or not celle[-1].upper().startswith("PUBBLICATO"):
                continue
            m = RX_TITOLO.search(celle[3])
            if m:
                titoli.add(_norm_titolo(m.group(0)))
    if extra_file:
        fonti.append(extra_file)
        for r in open(extra_file, encoding="utf-8", errors="replace"):
            r = r.strip()
            if r:
                m = RX_TITOLO.search(r)
                titoli.add(_norm_titolo(m.group(0) if m else r))
    return titoli, fonti


def check_post_esistente(nome_file, testo, registro):
    out = []
    ha_modifica = re.search(r"\bMODIFICA\b", testo) is not None
    for n, r in enumerate(testo.splitlines(), 1):
        for m in RX_TITOLO.finditer(r):
            if _norm_titolo(m.group(0)) in registro and not ha_modifica:
                out.append(V("POST-ESISTENTE", nome_file, n, r, "post_esistente"))
    return out


# ---------------------------------------------------------------- 8) link
def check_link(nome_file, testo, indietro=4):
    out = []
    recenti = []
    for it in segmenta(testo):
        if it[0] == "t":
            r = it[2]
            if RX_URL.search(r):
                out.append(V("LINK", nome_file, it[1], r, "link"))
            if r.strip() and not riga_di("🟩|🟦|🟥", r):
                recenti.append(r)
        else:
            righe = [r for _, r in it[2]]
            urls = [u for r in righe for u in RX_URL.findall(r)]
            if len(urls) >= 2:
                out.append(V("LINK", nome_file, it[1], "%d link in una sola casella (ne serve uno per casella)" % len(urls), "link"))
            puro = urls and all((not r.strip()) or RX_URL.fullmatch(r.strip()) for r in righe)
            if puro and not any(RX_ACCOUNT.search(x) for x in recenti[-indietro:]):
                out.append(V("LINK", nome_file, it[1], "casella con link senza l'account (PIAMARTA/PERSONALE) scritto prima", "link"))
    return out


# ---------------------------------------------------------------- 9) acronimi
SIGLE = ["PUBB", "PFP", "PPP", "PRI", "KPI", "DIDAweb", "Allegato A"]


def _sigla_spiegata(corpo, s):
    e = re.escape(s)
    return bool(re.search(e + r"\s*(?:\(|=|:|—|–|,\s*(?:cioè|ovvero|ossia|il|la|lo|l['’])|\s+(?:significa|vuol\s+dire|cioè|è\s+(?:il|la|lo|l['’]|un|una)\b))", corpo)
                or re.search(r"\(\s*" + e + r"\s*\)", corpo))


def check_acronimi(nome_file, testo):
    out = []
    righe = [(it[1], it[2]) for it in segmenta(testo) if it[0] == "t"]
    corpo = "\n".join(r for _, r in righe)
    for s in SIGLE:
        rx = re.compile(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(s))
        prima = next(((n, r) for n, r in righe if rx.search(r)), None)
        if prima and not _sigla_spiegata(corpo, s):
            out.append(V("ACRONIMO", nome_file, prima[0], "«%s» senza spiegazione nello stesso messaggio: %s" % (s, prima[1]), "acronimi"))
    return out


# ---------------------------------------------------------------- 10) titoli per il registro (max 65 caratteri)
MAX_TITOLO_REGISTRO = 65
RX_SEZ_REGISTRO = re.compile(r"^#+\s.*titol\w*\s+per\s+il\s+registro", re.I)
RX_ETICHETTA_REGISTRO = re.compile(r"^\W*registro\b", re.I)


def check_titolo_registro(nome_file, testo):
    """Titoli per il registro DIDAweb: blocchi «Titoli per il registro», etichette «Registro, ora N», campo registro dei kit.
    I titoli di Classroom («G/M Ora N: ...») non si toccano."""
    out = []
    ctx, sezione = None, False

    def verifica(n, titolo):
        t = titolo.strip().strip("`*").strip()
        if len(t) > MAX_TITOLO_REGISTRO:
            out.append(V("TITOLO-REGISTRO", nome_file, n, "%d caratteri (max %d): %s" % (len(t), MAX_TITOLO_REGISTRO, t), "titolo_registro"))

    for it in segmenta(testo):
        if it[0] == "t":
            r, n = it[2], it[1]
            if RX_SEZ_REGISTRO.match(r):
                sezione, ctx = True, "registro"
            elif re.match(r"^#+\s", r):
                sezione, ctx = False, None
            elif RX_ETICHETTA_REGISTRO.match(r) and len(r) < 120:
                ctx = "registro"
            elif re.search(r"classroom|oggetto|^\W*titolo\b", r, re.I) and not r.lstrip().startswith("|") and len(r) < 120:
                ctx = "classroom"
            elif ctx == "registro" and r.lstrip().startswith("|"):
                celle = [c.strip() for c in r.strip().strip("|").split("|")]
                if len(celle) >= 2 and re.match(r"\d", celle[0]):
                    verifica(n, celle[1])
        else:
            if ctx == "registro":
                for nn, r in it[2]:
                    if r.strip():
                        verifica(nn, r)
                if not sezione:
                    ctx = None
    return out


# ---------------------------------------------------------------- composizione per tipo di file
def check_pagina(nome_file, testo):
    return check_cognome_pagina(nome_file, testo) + check_cognome_vero(nome_file, testo)


def check_messaggio(nome_file, testo, registro, modo="messaggio"):
    out = []
    out += check_cognome_messaggio(nome_file, testo)
    out += check_cornici(nome_file, testo, modo)
    if modo == "messaggio":
        out += check_max_righe(nome_file, testo)
        out += check_rosso(nome_file, testo)
    out += check_prova(nome_file, testo)
    out += check_un_file(nome_file, testo)
    out += check_note_interne(nome_file, testo)
    out += check_post_esistente(nome_file, testo, registro)
    out += check_link(nome_file, testo, 4)
    out += check_acronimi(nome_file, testo)
    out += check_titolo_registro(nome_file, testo)
    return out


def check_pacchetto(nome_file, testo, registro):
    out = []
    out += check_titolo_registro(nome_file, testo)
    out += check_cognome_messaggio(nome_file, testo)
    out += check_prova(nome_file, testo, documento=True)
    out += check_post_esistente(nome_file, testo, registro)
    out += check_link(nome_file, testo, 12)
    out += check_acronimi(nome_file, testo)
    return out


def leggi(percorso):
    return open(percorso, encoding="utf-8", errors="replace").read()


EST_PAGINA = (".html", ".htm", ".js", ".css", ".md", ".json", ".txt")


def file_di(percorso):
    if os.path.isfile(percorso):
        return [percorso]
    out = []
    for radice, _, nomi in os.walk(percorso):
        for n in sorted(nomi):
            p = os.path.join(radice, n)
            if n.lower().endswith(EST_PAGINA) and os.path.getsize(p) < 3_000_000:
                out.append(p)
    return sorted(out)


def rel(p):
    for base in (PUB, RIS):
        if p.startswith(base + os.sep):
            return os.path.relpath(p, base)
    return p


def messaggi_preparati():
    pat = [os.path.join(RIS, "report", "2026-12-01", x) for x in ("MESSAGGIO*", "*BOZZA*", "DOMANDE-DA-FARE*", "messaggi", )]
    out = []
    for p in pat:
        for f in glob.glob(p):
            out += file_di(f) if os.path.isdir(f) else [f]
    out += glob.glob(os.path.join(SCRATCH, "messaggi", "*.txt")) + glob.glob(os.path.join(SCRATCH, "*.msg.txt"))
    return sorted(set(x for x in out if x.lower().endswith((".txt", ".md"))))


def commit_pubblici(n=100):
    try:
        r = subprocess.run(["git", "-C", PUB, "log", "-%d" % n, "--format=%h%x1f%B%x1e"], capture_output=True, text=True, timeout=60)
    except Exception:
        return []
    out = []
    for blocco in r.stdout.split("\x1e"):
        if "\x1f" in blocco:
            h, corpo = blocco.strip("\n").split("\x1f", 1)
            out.append((h.strip(), corpo))
    return out


# ---------------------------------------------------------------- autotest
def _msg_buono():
    return "\n".join(["Firma entro le 14:05, manca la 3a ora.", "🟩🟩🟩🟩🟩", "Account PIAMARTA: apri il registro.",
                      "Poi premi il bottone verde «Firma».", "🟩🟩🟩🟩🟩"])


def _kit_buono():
    return "\n".join(["Il kit dell'ora 2 e' pronto.", "🟥🟥🟥🟥🟥", "TITOLO", "```", "1/12 Ora 2: Prova inventata", "```", "OGGETTO", "```",
                      "Apri il link e fai i passi.", "```", "🟦🟦🟦🟦🟦", "📄 DISPENSA ALLIEVI ORA 2 ⬇️", "[file: dispensa.pdf]", "🟦🟦🟦🟦🟦", "🟥🟥🟥🟥🟥"])


def autotest():
    global RIS
    risultati = []
    reg_vuoto = set()

    def caso(nome, fn, atteso):
        """atteso: None = nessuna violazione; altrimenti insieme di tipi che devono comparire."""
        try:
            v = fn()
        except Exception as e:  # noqa
            risultati.append((nome, False, "eccezione: %s" % e))
            return
        tipi = {x["tipo"] for x in v}
        if atteso is None:
            ok = not v
            det = "nessuna violazione" if ok else "violazioni inattese: %s" % ", ".join(sorted(tipi))
        else:
            ok = atteso <= tipi
            det = "trovate: %s" % (", ".join(sorted(tipi)) or "nessuna")
        risultati.append((nome, ok, det))

    # fonti
    mancanti = [c for r in FONTI for c in cita(r) if c.startswith("FONTE NON TROVATA")]
    risultati.append(("fonti: ogni regola citata si trova ancora nel file sorgente", not mancanti, "; ".join(mancanti) or "tutte trovate"))

    # rubinetto vecchio / nuovo
    try:
        vecchio = subprocess.run(["git", "-C", PUB, "show", "%s:docs/1inf-rubinetto/index.html" % COMMIT_RUBINETTO_VECCHIO],
                                 capture_output=True, text=True, timeout=60).stdout
    except Exception:
        vecchio = ""
    caso("rubinetto VECCHIO (%s) in violazione per «iniziale del cognome»/«Nome I.»" % COMMIT_RUBINETTO_VECCHIO,
         lambda: check_pagina("docs/1inf-rubinetto/index.html@%s" % COMMIT_RUBINETTO_VECCHIO, vecchio) if vecchio else [], {"COGNOME"})
    p_nuovo = os.path.join(PUB, "docs", "1inf-rubinetto", "index.html")
    frammento = ("<p>Scrivi il tuo COGNOME. Se hai lo stesso cognome di un compagno, scrivi anche il nome.</p>\n"
                 "<input id=\"cod\" placeholder=\"COGNOME\">\n")
    nuovo = check_pagina("docs/1inf-rubinetto/index.html", leggi(p_nuovo)) if os.path.exists(p_nuovo) else None
    if nuovo is not None and not nuovo:
        try:
            uguale = subprocess.run(["git", "-C", PUB, "diff", "--quiet", "HEAD", "--", "docs/1inf-rubinetto/index.html"]).returncode == 0
        except Exception:
            uguale = False
        stato = "committata" if uguale else "nel working tree, non ancora committata"
        risultati.append(("rubinetto NUOVO senza violazioni (versione nuova: %s)" % stato, True, "nessuna violazione"))
    else:
        n = "" if nuovo is None else " (il working tree ha ancora %d violazioni)" % len(nuovo)
        risultati.append(("rubinetto NUOVO: versione nuova: non ancora disponibile%s, uso un frammento corretto di esempio" % n,
                          not check_pagina("frammento", frammento), "frammento corretto: nessuna violazione"))
    caso("pagina: «Nome I.» come placeholder = violazione", lambda: check_pagina("t.html", '<input placeholder="Nome I.">'), {"COGNOME"})
    caso("pagina: arabo «الحرف الأول من اسم العائلة» = violazione", lambda: check_pagina("t.html", "اكتب الحرف الأول من اسم العائلة"), {"COGNOME"})
    caso("pagina: cinese «姓的首字母» = violazione", lambda: check_pagina("t.html", "写你的名字和姓的首字母"), {"COGNOME"})
    caso("pagina: cruscotto che mostra «Nome I.» senza contesto di accesso = ok", lambda: check_pagina("t.html", "<h2>Presenti: Nome I.</h2>"), None)

    # cognome vero (nessuna stampa)
    cv = sorted(cognomi_veri())
    if cv:
        caso("cognome vero in una pagina pubblica = violazione (non stampato)", lambda: check_pagina("t.html", "<p>%s ha finito</p>" % cv[0]), {"COGNOME-VERO"})
    else:
        risultati.append(("cognome vero in una pagina pubblica", True, "SKIP: elenco dei cognomi non disponibile nel riservato"))

    # messaggi
    caso("messaggio buono in cornice verde = pulito", lambda: check_messaggio("m", _msg_buono(), reg_vuoto), None)
    caso("messaggio: «Nome I.» = violazione", lambda: check_messaggio("m", _msg_buono() + "\nSara era Nome I.", reg_vuoto), {"COGNOME"})
    caso("messaggio: «COGNOME Nome» (v2.11) = violazione", lambda: check_cognome_messaggio("m", "Mancano COGNOME Nome."), {"COGNOME"})
    caso("messaggio senza cornice verde = violazione", lambda: check_cornici("m", "Prima riga.\nSeconda riga.\nTerza riga.", "messaggio"), {"CORNICE"})
    doc = ["Il report e' pronto.", "🟦🟦🟦", "📄 REPORT ⬇️", "[file: report.pdf]", "🟦🟦🟦", "🟩🟩🟩", "Il report e' il PDF qui sopra.", "🟩🟩🟩"]
    caso("documento: blu poi commento in verde = pulito", lambda: check_messaggio("m", "\n".join(doc), reg_vuoto), None)
    caso("documento: testo tra due righe 🟦 = nessuna violazione (cornici blu sospese 2/12/2026)", lambda: check_cornici("m", "\n".join(["Pronto.", "🟦🟦🟦", "📄 R ⬇️", "Un commento", "[file: r.pdf]", "🟦🟦🟦"]), "messaggio"), None)
    caso("documento: finisce con 🟦 = nessuna violazione (cornici blu sospese 2/12/2026)", lambda: check_cornici("m", "\n".join(doc[:5]), "messaggio"), None)
    caso("cornice VERDE aperta e mai chiusa = violazione (resta attiva)", lambda: check_cornici("m", "Prima riga.\n🟩🟩🟩\nTesto.\nAltro.", "messaggio"), {"CORNICE"})
    caso("kit Classroom corretto (🟥, TITOLO e OGGETTO in riquadri) = pulito", lambda: check_messaggio("k", _kit_buono(), reg_vuoto, "kit"), None)
    caso("kit con testo dopo l'ultima riga rossa = nessuna violazione (kit colorati sospesi 2/12/2026)", lambda: check_cornici("k", _kit_buono() + "\nNon provato: niente.", "kit"), None)
    caso("kit con TITOLO fuori dal riquadro = nessuna violazione (kit colorati sospesi 2/12/2026)", lambda: check_cornici("k", _kit_buono().replace("```\n1/12 Ora 2: Prova inventata\n```", "1/12 Ora 2: Prova inventata"), "kit"), None)
    caso("kit che finisce con 🟦 non e' violazione (i kit rossi sono esclusi)", lambda: check_cornici("k", _kit_buono(), "kit"), None)
    caso("max 5 righe: 6 righe di testo = violazione", lambda: check_max_righe("m", "\n".join("riga %d" % i for i in range(6))), {"MAX-RIGHE"})
    caso("max 5 righe: 5 righe = ok", lambda: check_max_righe("m", "\n".join("riga %d" % i for i in range(5))), None)
    caso("🔴 con verbo in prima riga = ok", lambda: check_rosso("m", "🔴 Firma entro le 14:05"), None)
    caso("🔴 senza verbo = violazione", lambda: check_rosso("m", "🔴 Il PC e' rotto"), {"ROSSO"})
    caso("🔴 non in prima riga = violazione", lambda: check_rosso("m", "Ciao\n🔴 Firma subito"), {"ROSSO"})
    caso("«pubblicato» senza prova = violazione", lambda: check_prova("m", "L'ora 2 e' pubblicato su Classroom."), {"PROVA"})
    caso("«pubblicato» con fonte e ora = ok", lambda: check_prova("m", "Pubblicato, letto da Classroom alle 9:58."), None)
    caso("«non pubblicato» = ok (negazione)", lambda: check_prova("m", "L'ora 3 non pubblicato."), None)
    caso("due invii di file = nessuna violazione (sospeso 2/12/2026)", lambda: check_un_file("m", "[file: a.pdf]\ntesto\n[file: b.pdf]"), None)
    caso("un invio di file = ok", lambda: check_un_file("m", "[file: a.pdf]"), None)
    caso("nota «NOTA PER TE» = violazione", lambda: check_note_interne("m", "NOTA PER TE: non per Nicola"), {"NOTA-INTERNA"})
    caso("etichetta «PER NICOLA 3:» = esclusa (ok)", lambda: check_note_interne("m", "PER NICOLA 3:\nTesto del messaggio"), None)
    caso("nota «BOZZA»/«OK 3» = violazione", lambda: check_note_interne("m", "BOZZA\nrispondi OK 3"), {"NOTA-INTERNA"})
    reg = {_norm_titolo("1/12 Ora 2: Prova inventata")}
    caso("post gia' pubblicato senza «MODIFICA» = violazione", lambda: check_post_esistente("k", _kit_buono(), reg), {"POST-ESISTENTE"})
    caso("post gia' pubblicato con «MODIFICA» = ok", lambda: check_post_esistente("k", "MODIFICA il post.\n" + _kit_buono(), reg), None)
    # registro reale (report/PUBBLICATI-CLASSROOM.md del riservato) e righe «non provato»
    t_reale = "1/12 Ora 2: Quanto ci mette un file? MB e Mbps"
    reg_reale = carica_registro()[0]
    kit_reale = _kit_buono().replace("1/12 Ora 2: Prova inventata", t_reale)
    if os.path.exists(os.path.join(RIS, "report", "PUBBLICATI-CLASSROOM.md")):
        caso("kit con titolo gia' pubblicato (registro reale) senza «MODIFICA» = POST-ESISTENTE", lambda: check_post_esistente("k", kit_reale, reg_reale), {"POST-ESISTENTE"})
        caso("kit con titolo gia' pubblicato (registro reale) con «MODIFICA» = ok", lambda: check_post_esistente("k", "MODIFICA il post.\n" + kit_reale, reg_reale), None)
    else:
        risultati.append(("kit con titolo gia' pubblicato (registro reale)", True, "SKIP: report/PUBBLICATI-CLASSROOM.md non disponibile"))
    import tempfile
    ris_vero = RIS
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, "report"))
        with open(os.path.join(tmp, "report", "PUBBLICATI-CLASSROOM.md"), "w", encoding="utf-8") as fh:
            fh.write("| Data | Ora | Classe | Titolo | Fonte | Stato |\n|---|---|---|---|---|---|\n"
                     "| 1/1 | 9:00 | 1INF | 1/1 Ora 1: Titolo certo | prova | PUBBLICATO (fonte: prova) |\n"
                     "| 1/1 | 10:00 | 1INF | 1/1 Ora 2: Titolo dubbio | prova | non provato |\n")
        RIS = tmp
        try:
            reg_t = carica_registro()[0]
        finally:
            RIS = ris_vero
    risultati.append(("registro: conta solo lo stato PUBBLICATO, non le righe «non provato»",
                      reg_t == {_norm_titolo("1/1 Ora 1: Titolo certo")}, "titoli letti: %d" % len(reg_t)))
    caso("link fuori casella = violazione",lambda: check_link("m", "Apri https://esempio.it/a"), {"LINK"})
    caso("due link in una casella = violazione", lambda: check_link("m", "Account PIAMARTA\n```\nhttps://a.it/x\nhttps://b.it/y\n```"), {"LINK"})
    caso("link in casella senza account = violazione", lambda: check_link("m", "Apri la pagina.\n```\nhttps://a.it/x\n```"), {"LINK"})
    caso("link in casella con account prima = ok", lambda: check_link("m", "Account PIAMARTA, apri:\n```\nhttps://a.it/x\n```"), None)
    caso("sigla PUBB senza spiegazione = violazione", lambda: check_acronimi("m", "Serve PUBB 2."), {"ACRONIMO"})
    caso("sigla PUBB spiegata = ok", lambda: check_acronimi("m", "Serve PUBB (il comando che pubblica l'ora) 2."), None)
    caso("sigla Allegato A senza spiegazione = violazione", lambda: check_acronimi("m", "Vedi l'Allegato A."), {"ACRONIMO"})

    t43 = "Packet Tracer: progetto logico della rete"
    t65, t66 = "Packet Tracer: " + "a" * 50, "Packet Tracer: " + "a" * 51   # 65 e 66 caratteri
    t66 = t66 if len(t66) == 66 else "x" * 66
    caso("titolo registro «Packet Tracer: progetto logico della rete» (%d caratteri) = ok" % len(t43), lambda: check_titolo_registro("p", "## 03 Titoli per il registro\n\n```\n%s\n```" % t43), None)
    caso("titolo registro di 65 caratteri = ok (limite incluso)", lambda: check_titolo_registro("p", "## 03 Titoli per il registro\n\n```\n%s\n```" % t65), None)
    caso("titolo registro di 66 caratteri = violazione", lambda: check_titolo_registro("p", "## 03 Titoli per il registro\n\n```\n%s\n```" % t66), {"TITOLO-REGISTRO"})
    caso("«Registro, ora 2» con 66 caratteri = violazione", lambda: check_titolo_registro("p", "Registro, ora 2 (9-10):\n\n```\n%s\n```" % t66), {"TITOLO-REGISTRO"})
    caso("tabella dei titoli registro: riga di 66 caratteri = violazione", lambda: check_titolo_registro("p", "## 03 Titoli per il registro\n| 3 (10-11) | %s | voce |" % t66), {"TITOLO-REGISTRO"})
    caso("titolo Classroom lungo (G/M Ora N) non e' toccato", lambda: check_titolo_registro("p", "## 01 Titoli per il registro e per Classroom\n\nClassroom, ora 1:\n\n```\n1/12 Ora 1: %s\n```" % t66), None)

    fallite = 0
    for nome, ok, det in risultati:
        print("%s  %s  [%s]" % ("PASS" if ok else "FAIL", nome, det))
        fallite += 0 if ok else 1
    print("\nAUTOTEST: %d prove, %d PASS, %d FAIL" % (len(risultati), len(risultati) - fallite, fallite))
    return 1 if fallite else 0


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Controllo meccanico delle regole di comunicazione e di pagina (v%s)" % VERSIONE)
    ap.add_argument("--pagine", action="append", metavar="DIR_O_FILE")
    ap.add_argument("--messaggio", action="append", metavar="FILE_TESTO")
    ap.add_argument("--kit", action="append", metavar="FILE")
    ap.add_argument("--pacchetto", action="append", metavar="FILE")
    ap.add_argument("--post-esistenti", metavar="FILE.txt", help="titoli gia' pubblicati, uno per riga")
    ap.add_argument("--tutto", action="store_true")
    ap.add_argument("--autotest", action="store_true")
    a = ap.parse_args()
    if a.autotest:
        return autotest()
    if not (a.pagine or a.messaggio or a.kit or a.pacchetto or a.tutto):
        ap.print_help()
        return 2

    registro, fonti_reg = carica_registro(a.post_esistenti)
    pagine, messaggi, kit, pacchetti = list(a.pagine or []), list(a.messaggio or []), list(a.kit or []), list(a.pacchetto or [])
    extra = []
    if a.tutto:
        for d in sorted(glob.glob(os.path.join(PUB, "docs", "1inf-*"))) + sorted(glob.glob(os.path.join(PUB, "docs", "anteprima", "4ti-*"))):
            pagine.append(d)
        pacchetti += sorted(glob.glob(os.path.join(RIS, "report", "2026-12-01", "PACCHETTO-*.md")))
        messaggi += messaggi_preparati()
    viol, n_file = [], 0
    for p in pagine:
        for f in file_di(p):
            n_file += 1
            viol += check_pagina(rel(f), leggi(f))
    for f in messaggi:
        n_file += 1
        viol += check_messaggio(rel(f), leggi(f), registro, "messaggio")
    for f in kit:
        n_file += 1
        viol += check_messaggio(rel(f), leggi(f), registro, "kit")
    for f in pacchetti:
        n_file += 1
        viol += check_pacchetto(rel(f), leggi(f), registro)
    if a.tutto:
        for h, corpo in commit_pubblici():
            n_file += 1
            viol += check_cognome_vero("commit %s" % h, corpo)
        for f in ("strumenti/controllo_regole.py", "strumenti/LEGGIMI-controllo_regole.md", "REGOLE-CONTROLLATE-DA-controllo_regole.md"):
            p = os.path.join(PUB, f)
            if os.path.exists(p):
                n_file += 1
                viol += check_cognome_vero(f, leggi(p))

    for v in viol:
        stampa(v)
    print("\n=== controllo_regole v%s: %d elementi controllati, %d violazioni" % (VERSIONE, n_file, len(viol)))
    print("    registro post gia' pubblicati: %d titoli (fonti: %s)" % (len(registro), ", ".join(fonti_reg) or "nessuna"))
    conteggio = {}
    for v in viol:
        conteggio[v["tipo"]] = conteggio.get(v["tipo"], 0) + 1
    for t in sorted(conteggio):
        print("    %-14s %d" % (t, conteggio[t]))
    return 1 if viol else 0


if __name__ == "__main__":
    sys.exit(main())
