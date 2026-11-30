#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regole dei messaggi al docente v1.0 (30/11/2026, ordine via «Utilizzo Claude» per conto del docente: «perdo il 50% del tempo con
domande inutili ed errori», «è troppo lungo»; il 50% è una STIMA del docente, non una misura).

Una libreria, tre usi: l'hook Stop (controllo-messaggio.py) la chiama prima che il messaggio arrivi al docente; lo script di fine
giornata del riservato (strumenti/rileggi_messaggi_giornata_v1.0.py) la applica ai messaggi già scritti; le prove la provano.
Quattro controlli, ognuno BLOCCA con una riga «perché» e una riga «togli»:
  1 lunghezza   più di `max_righe_testo` righe (default 5, config/soglie-messaggi.json del riservato) di testo fuori dai riquadri di
                codice, dalle righe-cornice (🟩🟦🟥…) e dalle etichette dei riquadri («1INF 8-9:» prima di un riquadro). NON si
                applica ai pacchetti/kit/documenti con cornice rossa o blu (filtro_buon_senso.e_pacchetto).
  2 sigle       un nome o una sigla dell'elenco config/glossario-messaggi.json del riservato (Fabbrica, PUBB, R-A, Esiti, PFP,
                Allegato A, cruscotto, ponte, motore, hook, banco…) senza spiegazione di 3+ parole la PRIMA volta nel messaggio.
  3 rosso       c'è 🔴 ma nel testo non c'è nessuna azione del docente di oggi (un verbo all'imperativo: «Clicca», «Mandami»…).
  4 citazione   «discrepanza» o «errore» senza un file e una riga nello stesso messaggio («nomefile riga N» o «nomefile.md:N»).
Funzioni pure: valuta(testo, ris) non scrive niente e non lancia eccezioni.
Prova: .claude/hooks/prove/prova_regole_messaggio.py
"""
import importlib.util
import json
import os
import re

QUI = os.path.dirname(os.path.abspath(__file__))
RIS = "/home/user/corso-informatica-riservato"
MAX_RIGHE_DEFAULT = 5

RE_RECINTO = re.compile(r"^\s*(```|~~~)")
RE_CORNICE = re.compile(r"^\s*(?:[🟩🟦🟥🟨🟧🟪⬛⬜]\s*){3,}$")
RE_URL_SOLO = re.compile(r"^\s*(?:[-*•]\s*)?<?https?://\S+>?\s*$")


def _fb():
    spec = importlib.util.spec_from_file_location("filtro_buon_senso", os.path.join(QUI, "filtro_buon_senso.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _json(percorso, default):
    try:
        with open(percorso, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def soglia_righe(ris=RIS):
    v = _json(os.path.join(ris, "config", "soglie-messaggi.json"), {}).get("max_righe_testo", MAX_RIGHE_DEFAULT)
    return v if isinstance(v, int) and v > 0 else MAX_RIGHE_DEFAULT


def glossario(ris=RIS):
    return _json(os.path.join(ris, "config", "glossario-messaggi.json"), {}).get("termini") or []


# ------------------------------------------------------------------ utilità sul testo

def righe_testo(grezzo):
    """Righe di testo contate: fuori dai riquadri, non vuote, non cornici, non etichette di riquadro, non link soli."""
    fuori, dentro, chiusura = [], False, None
    for r in grezzo.splitlines():
        m = RE_RECINTO.match(r)
        if not dentro and m:
            dentro, chiusura = True, m.group(1)
            fuori.append("\0RIQUADRO")
            continue
        if dentro and r.strip().startswith(chiusura):
            dentro = False
            continue
        if not dentro:
            fuori.append(r)
    out = []
    for i, r in enumerate(fuori):
        if not r.strip() or r == "\0RIQUADRO" or RE_CORNICE.match(r) or RE_URL_SOLO.match(r):
            continue
        # etichetta di un riquadro: riga breve che finisce con «:» e subito dopo (righe vuote escluse) c'è un riquadro
        if r.rstrip().endswith(":") and len(r.strip()) <= 90:
            dopo = next((x for x in fuori[i + 1:] if x.strip()), "")
            if dopo == "\0RIQUADRO":
                continue
        out.append(r)
    return out


def _fuori(grezzo):
    dentro, chiusura = False, None
    for r in grezzo.splitlines():
        m = RE_RECINTO.match(r)
        if not dentro and m:
            dentro, chiusura = True, m.group(1)
            continue
        if dentro and r.strip().startswith(chiusura):
            dentro = False
            continue
        if not dentro:
            yield r


# ------------------------------------------------------------------ 1 lunghezza

def lunghezza(grezzo, ris=RIS, docente=None):
    if _fb().e_pacchetto(grezzo):
        return []
    n, lim = len(righe_testo(grezzo)), soglia_righe(ris)
    if n <= lim:
        return []
    return ["Regole messaggi (1, lunghezza): il messaggio ha %d righe di testo fuori dai riquadri (limite %d, config/soglie-messaggi.json): "
            "il docente perde tempo a leggere. TOGLI: tutto tranne la cosa bloccante, il riquadro da copiare e il prossimo passo; "
            "il resto va in un file (R4.2)." % (n, lim)]


# ------------------------------------------------------------------ 2 sigle non spiegate

def _spiegato(testo, m, voce):
    """True se la prima occorrenza `m` ha una spiegazione di almeno 3 parole nella stessa frase."""
    ok_se = voce.get("ok_se")
    if ok_se and re.search(ok_se, testo):
        return True
    dopo = testo[m.end():m.end() + 120].split("\n")[0]
    # «Termine (almeno tre parole)»
    p = re.match(r"\s*\(([^)]{6,})\)", dopo)
    if p and len(re.findall(r"\w+", p.group(1))) >= 3:
        return True
    # «Termine: …», «Termine, cioè …», «Termine = …», «Termine è …», «Termine — …»
    q = re.match(r"\s*(?:[:=–—-]|,\s*(?:cioè|ossia|ovvero|che\s+è|cio[eè]|è)|\s+(?:cioè|ossia|ovvero|significa|vuol\s+dire|è\s+(?:il|la|lo|l['’]|un|una)))\s*([^.!?\n]{6,})", dopo)
    if q and len(re.findall(r"\w+", q.group(1))) >= 3:
        return True
    # spiegazione prima: «il programma che crea i post (Fabbrica)» / «…, la Fabbrica»: parentesi con il termine dentro
    prima = testo[max(0, m.start() - 60):m.start()]
    if re.search(r"\w+\s+\w+\s+\w+[^()\n]*\(\s*$", prima) and testo[m.end():m.end() + 1] == ")":
        return True
    return False


def sigle(grezzo, ris=RIS, docente=None):
    """`docente` = testo dell'ultimo messaggio del docente (facoltativo): una parola che il docente ha appena usato lui non va spiegata."""
    testo = "\n".join(_fuori(grezzo))
    non_spiegate = []
    for voce in glossario(ris):
        try:
            m = re.search(voce["regex"], testo)
            if m and docente and re.search(voce["regex"], docente):
                continue
        except Exception:
            continue
        if m and not _spiegato(testo, m, voce):
            non_spiegate.append((voce.get("nome", m.group(0)), voce.get("glossa", "")))
    if not non_spiegate:
        return []
    elenco = "; ".join("«%s» (per esempio: %s)" % (n, g) for n, g in non_spiegate[:4])
    return ["Regole messaggi (2, sigle): %d nome/i o sigla/e tua/e senza spiegazione nel messaggio: %s. Il docente non deve ricordarsele. "
            "TOGLI la sigla o spiegala in 5-8 parole la prima volta (con un esempio nel riquadro)." % (len(non_spiegate), elenco)]


# ------------------------------------------------------------------ 3 rosso senza azione del docente

IMPERATIVI = ("mandami", "mandaci", "clicca", "premi", "scrivi", "scrivimi", "firma", "apri", "rispondi", "rispondimi", "copia", "incolla",
              "scegli", "controlla", "dimmi", "vai", "conferma", "carica", "invia", "chiama", "leggi", "accedi", "seleziona", "salva",
              "esegui", "lancia", "inserisci", "pubblica", "dammi", "digita", "cerca", "stampa", "avvisa", "decidi", "approva", "ricorda",
              "scarica", "condividi", "attiva", "disattiva", "riavvia", "spegni", "accendi", "sblocca", "metti", "togli", "aggiungi",
              "prendi", "passami", "indicami", "ordina", "trascina", "entra", "esci", "fai", "usa", "verifica", "dai", "dici", "decide")
RE_IMPERATIVO_VICINO = re.compile(r"🔴[^\n]{0,25}?\b(?:%s)\b" % "|".join(IMPERATIVI), re.I)
RE_IMPERATIVO = re.compile(r"(?:^|[.:;!?»”]\s+|^\s*(?:\d+[.)]|[-*•])\s*(?:\*\*)?)(?:%s)\b" % "|".join(IMPERATIVI), re.I | re.M)


def rosso_senza_azione(grezzo, ris=RIS, docente=None):
    testo = "\n".join(_fuori(grezzo))
    if "🔴" not in testo:
        return []
    if RE_IMPERATIVO.search(testo) or RE_IMPERATIVO_VICINO.search(testo):
        return []
    return ["Regole messaggi (3, rosso): c'è 🔴 ma nel messaggio non c'è nessuna azione tua di oggi per il docente (un verbo all'imperativo: "
            "«Mandami», «Clicca», «Scrivi», «Firma», «Apri», «Rispondi»…). TOGLI il 🔴, oppure scrivi il passo che il docente deve fare oggi."]


# ------------------------------------------------------------------ 4 «discrepanza» / «errore» senza file e riga

RE_PAROLA = re.compile(r"(?<![\w\-./#_])(?:discrepanz[ae]|errore|errori)(?![\w\-/_])", re.I)
RE_ESCLUSA = re.compile(r"(?:nessun|senza|zero|nessuno)\s+error[ei]\b|(?:banco|registro|registro\s+degli|controllo|controlli)\s+(?:degli\s+)?errori", re.I)
RE_CITAZIONE = re.compile(r"[\w\-./]+\.\w{1,5}(?::\d+|\s+(?:riga|righe|r\.)\s*\d+)|[\w\-./]*[\w]\s+riga\s+\d+", re.I)


def citazione(grezzo, ris=RIS, docente=None):
    testo = "\n".join(_fuori(grezzo))
    pulito = RE_ESCLUSA.sub(" ", testo)
    m = RE_PAROLA.search(pulito)
    if not m:
        return []
    if RE_CITAZIONE.search(testo) or RE_CITAZIONE.search("\n".join(grezzo.splitlines())):
        return []
    return ["Regole messaggi (4, citazione): scrivi «%s» senza dire dove: nessun file e nessuna riga nel messaggio. "
            "TOGLI la parola, oppure cita la fonte nel formato «nomefile riga N» o «nomefile.md:N»." % m.group(0).lower()]


# ------------------------------------------------------------------ insieme

CONTROLLI = (("lunghezza", lunghezza), ("sigle", sigle), ("rosso", rosso_senza_azione), ("citazione", citazione))


def valuta(grezzo, ris=RIS, docente=None):
    """-> lista di (nome_controllo, motivo). Vuota se il messaggio va bene. Mai eccezioni."""
    out = []
    for nome, f in CONTROLLI:
        try:
            for m in f(grezzo, ris, docente):
                out.append((nome, m))
        except Exception:
            pass
    return out
