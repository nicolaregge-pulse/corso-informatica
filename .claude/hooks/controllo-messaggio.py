#!/usr/bin/env python3
"""Hook Stop: controlla l'ultimo messaggio di Claude prima che arrivi al docente.

Versione ridotta del 04/11/2026 (decisioni del docente su REGOLE-DA-DECIDERE.md): da 35
controlli ai controlli essenziali. Se ne trova uno, blocca la fine del turno con
{"decision": "block", "reason": ...}: Claude deve riscrivere il messaggio.
1. (a) Ordine copia/incolla sbagliato (#50, #138): dopo un «Ctrl+C» del contenuto di una
       pagina compare un riquadro da copiare (o un'altra copia) prima del «Ctrl+V». (R4)
2. (b) Cosa bloccante non in prima riga (#137): firma, scadenza, 14:05, uscita, PC rotto,
       non compila, PUBB n non riuscito, fuori dalle prime 2 righe. Il promemoria della firma
       non vale se FIRME-REGISTRO dice che oggi è tutto firmato (ex controllo m). (R4, R5)
3. (d) «pubblicat…», «è tutto pronto», «è online», «possono cominciare» riferiti a una classe
       senza dati/verifiche-lezione/<oggi>_<CLASSE>.json VERDE e di meno di 15 minuti. (R2, R7)
4. (e) Link al sito senza «PUBBLICATO» delle ultime modifiche di docs/ (#79); link al
       riservato senza la finestra PERSONALE, script copiato dal riservato (ex o, #48). (R7)
5. (gg) Il docente ha nominato un'ora della giornata («prima ora», «3ª ora», «PUBB 2») e la
       risposta non scrive l'orario (8-9…) (#159). Vale SOLO se il docente ha davvero parlato
       di un'ora: le cifre senza «ª» («tra 1 ora») e i quiz di Sicurezza non contano. (R2)
6. (ff) Formato dei kit e dei documenti (12/11/2026, chiude la famiglia #282, #285-#289, #293,
       #309, #311): legge l'ultimo turno dell'assistente dalla trascrizione (blocchi text e
       tool_use in ordine, dall'ultimo messaggio del docente) e controlla R-A cornice blu intorno
       a ogni SendUserFile di documento, R-B un solo PDF per risposta con i kit, R-C kit in turno
       pulito, R-D kit Classroom (rosso, TITOLO e OGGETTO in riquadri, chiusura rossa), R-E frase
       vietata nell'oggetto, R-F cornice verde nei messaggi che non sono kit. (GUIDA-MESSAGGI 03octies)
7. (hh) «non ha consegnato» / «non hanno consegnato» / «non ha fatto il quiz» detto come un fatto, senza
       fonte e ora del dato, oppure con un dato più vecchio di 3 minuti (12/11/2026, errore #314: «un allievo
       non ha consegnato» scritto con un dato di 6 minuti prima, consegna arrivata 13:54:56). Con un dato non
       fresco la frase giusta è «non risulta consegnato nel dato delle HH:MM (N minuti fa)» o «non provato». (R7.1, R8.4)
8. (ii) Messaggio troppo lungo (16/11/2026, errori #242, #250, #342; R4.2): più di 10 righe o 160 parole di testo
       fuori dai riquadri di codice. Avviso NON bloccante (systemMessage), vale per ogni messaggio.
10. Controlli RIMESSI il 23/11/2026 (ordine del docente; v. LEGGIMI-controlli.md capitolo 13, MAPPA-REGOLE-CONTROLLI.md v1.33 sez. 08):
   libreria controlli_ripristinati.py (BLOCCO per R4, R5, R7: «risolto/a posto/funziona» senza prova, conteggi senza fonte, «non ha
   caricato» senza ricerca, ?prova=1, rimando a riquadri di prima, firma ricordata se è tutto firmato, più file senza «a che serve»,
   «alza la mano» nel kit; AVVISO per il resto), controllo_nomi.avviso_nome_solo (#281). Versione del file: v2.1 (23/11/2026; v2.2: filtro di buon senso, punto 11).
11. FILTRO DI BUON SENSO (23/11/2026, errore #390, ordine del docente: «prima di darmi le risposte un controllo da togliere le cose che
   non hanno senso»; «io perdo il 50% del tempo con te o a gestire domande inutili o a gestire i tuoi errori», stima del docente).
   Libreria filtro_buon_senso.py, BLOCCA: 1 dato già nei file o del giorno corrente/passato chiesto al docente; 2 domande e decisioni mentre
   config/modalita-assenza.json del riservato (date lette dal file) dice che è assente, salvo firma, PC rotto, decisione solo sua che scade
   oggi; 3 oltre 12 righe o 900 caratteri fuori dai riquadri se non è un kit; 4 più di una domanda; 5 frasi già dette nel messaggio
   precedente (memoria in un file temporaneo); 6 elenco di conteggi senza fonte. Ogni blocco dice il perché e che cosa togliere.
   Prova: prove/prova_filtro_buon_senso.py. Controllo 7 (#391): conferma chiesta su un ordine già dato. Versione del file: v2.3 (23/11/2026).
13. REGOLE DEI MESSAGGI (30/11/2026, ordine del docente via «Utilizzo Claude»): libreria regole_messaggio.py, BLOCCA: 1 oltre 5 righe di
   testo fuori dai riquadri, dalle cornici e dalle etichette (soglia in config/soglie-messaggi.json del riservato; esclusi i pacchetti con
   cornice rossa o blu); 2 nome o sigla dell'elenco config/glossario-messaggi.json non spiegata la prima volta; 3 🔴 senza un'azione del
   docente di oggi (verbo imperativo); 4 «errore»/«discrepanza» senza «nomefile riga N» o «nomefile.md:N». Prova: prove/prova_regole_messaggio.py.
Controlli tolti il 04/11/2026 (elenco completo in LEGGIMI-controlli.md, capitolo 05):
c, f, g, h, i, j, k, l, n, p, q, r, s, t, u, v, w, x, y, z, aa, bb, cc, dd, ee, ff, hh, ii.
Il controllo dei cognomi nel PUBBLICO NON sta qui (in chat gli allievi sono indicati con COGNOME e nome, R1.4 e R7.4): sta
in limite-comandi.py + controllo_nomi.py, sui commit e sui push del repository pubblico (R1).
Contro i cicli: se stop_hook_active è true non blocca di nuovo.
Robusto: per qualunque errore interno esce 0 senza output.
12. (nn) Più valori in UN riquadro (30/11/2026, errore #420, R4.4): 2+ righe di titoli («1INF 8-9: …») o 2+ righe brevi senza punto
   in un riquadro, con «titol…»/«registro»/«Classroom» prima: BLOCCA con un esempio. Testi lunghi, scalette e script passano (R4 3ter).
9. (kk) «PUBB n» / «dati per Classroom» del docente e la risposta senza il pacchetto nel formato rosso/blu con TITOLO e OGGETTO
   in riquadri (23/11/2026, errore #386). (ll) File xlsx/docx/csv/md mandato con SendUserFile senza che il docente abbia chiesto
   quel formato: il predefinito è il PDF (errore #388). (mm) «il cruscotto è pronto/aggiornato/live» per una classe che oggi ha
   lezione già iniziata e il cui ultimo dato non è di oggi, senza avvisare «DATI VECCHI» (errore #389). Libreria:
   strumenti/controlli_consegna.py; prove: prove/prova_consegna.py. I testi dei post (#387) li controlla controlla_kit.py v1.4.
"""
import datetime
import importlib.util
import json
import os
import re
import sys
import tempfile
import time
from zoneinfo import ZoneInfo

# ---------------------------------------------------------------- utilità

RE_RECINTO = re.compile(r"^\s*(```|~~~)")


def segmenta(testo):
    """Divide il messaggio in segmenti ('testo', righe) e ('riquadro', righe)."""
    segmenti = []
    corrente, tipo, chiusura = [], "testo", None
    for riga in testo.splitlines():
        m = RE_RECINTO.match(riga)
        if tipo == "testo" and m:
            if corrente:
                segmenti.append(("testo", corrente))
            corrente, tipo, chiusura = [], "riquadro", m.group(1)
            continue
        if tipo == "riquadro" and riga.strip().startswith(chiusura):
            segmenti.append(("riquadro", corrente))
            corrente, tipo = [], "testo"
            continue
        corrente.append(riga)
    if corrente:
        segmenti.append((tipo, corrente))
    return segmenti


def senza_riquadri(testo):
    return "\n".join("\n".join(r) for t, r in segmenta(testo) if t == "testo")


def senza_codice_in_linea(testo):
    return re.sub(r"`[^`\n]*`", " ", testo)


def senza_citazioni(testo):
    """Toglie le parole tra virgolette («fatto», "funziona"): sono citate, non dette."""
    testo = re.sub(r"«[^»\n]{0,200}»", " ", testo)
    testo = re.sub(r"“[^”\n]{0,200}”", " ", testo)
    testo = re.sub(r"\"[^\"\n]{0,200}\"", " ", testo)
    return testo


# ------------------------------------------------- (a) ordine copia/incolla

RE_COPIA_PAGINA = re.compile(
    r"ctrl\s*\+\s*c\b|\bcopia\s+(?:tutto|tutta|tutti|l['’]intero|l['’]intera)\b",
    re.I)
RE_INCOLLA_ESPLICITO = re.compile(r"ctrl\s*\+\s*v\b", re.I)
RE_INCOLLA_PAROLA = re.compile(r"\bincoll\w*", re.I)


def controllo_copia_incolla(testo):
    segmenti = segmenta(testo)
    # righe di testo che introducono un riquadro: l'ultima riga non vuota
    # prima di un riquadro parla di QUEL riquadro («incolla questo:»)
    eventi = []  # (tipo, riga)
    for i, (tipo, righe) in enumerate(segmenti):
        if tipo == "riquadro":
            eventi.append(("RIQUADRO", (righe[0] if righe else "").strip()[:80]))
            continue
        prossimo_riquadro = i + 1 < len(segmenti) and segmenti[i + 1][0] == "riquadro"
        idx_intro = None
        if prossimo_riquadro:
            for j in range(len(righe) - 1, -1, -1):
                if righe[j].strip():
                    idx_intro = j
                    break
        for j, riga in enumerate(righe):
            pulita = senza_codice_in_linea(riga)
            trovati = []
            for m in RE_COPIA_PAGINA.finditer(pulita):
                trovati.append((m.start(), "COPIA"))
            for m in RE_INCOLLA_ESPLICITO.finditer(pulita):
                trovati.append((m.start(), "INCOLLA"))
            if j != idx_intro:
                for m in RE_INCOLLA_PAROLA.finditer(pulita):
                    trovati.append((m.start(), "INCOLLA"))
            trovati.sort()
            ultimo = None
            for _, t in trovati:
                if t == ultimo:
                    continue  # «copia tutto (Ctrl+A e Ctrl+C)» = una copia sola
                eventi.append((t, riga.strip()[:120]))
                ultimo = t

    in_attesa = None  # riga della copia non ancora incollata
    for tipo, riga in eventi:
        if tipo == "COPIA":
            if in_attesa is not None:
                return ("Ordine copia/incolla sbagliato (#50, #138): dopo «%s» chiedi una "
                        "seconda copia («%s») prima del Ctrl+V: la seconda copia cancella "
                        "la prima dagli appunti." % (in_attesa, riga))
            in_attesa = riga
        elif tipo == "INCOLLA":
            in_attesa = None
        elif tipo == "RIQUADRO" and in_attesa is not None:
            return ("Ordine copia/incolla sbagliato (#50, #138): dopo «%s» c'è un riquadro "
                    "da copiare prima del Ctrl+V; copiare il riquadro cancella dagli appunti "
                    "il testo copiato dalla pagina. Riscrivi i passi in quest'ordine: "
                    "1) apri la pagina dove si incolla e incolla lì gli indirizzi o i "
                    "riquadri che servono; 2) apri la pagina da copiare e premi Ctrl+A e "
                    "Ctrl+C; 3) torna sulla prima pagina e premi Ctrl+V. Nessun riquadro "
                    "tra il Ctrl+C e il Ctrl+V." % in_attesa)
    return None


# --------------------------------------------- (b) bloccante in prima riga

PAROLE_BLOCCANTI = [
    ("firma", re.compile(r"\bfirm(?:a|are|ate|arle|ala)\b|non\s+firmat\w*", re.I)),
    ("scadenza", re.compile(r"scadenz\w*", re.I)),
    ("14:05", re.compile(r"14[:.]05")),
    ("uscita", re.compile(r"\buscit\w*", re.I)),
    ("PC rotto", re.compile(r"\bPC\s+rott\w*", re.I)),
    ("non compila", re.compile(r"non\s+compila", re.I)),
    ("PUBB non riuscito", re.compile(r"PUBB\s*[1-6]?\s+NON\s+riuscit\w*", re.I)),
]


def controllo_bloccanti(testo):
    righe = [r for r in senza_citazioni(senza_riquadri(testo)).splitlines() if r.strip()]
    if not righe:
        return None
    cima = "\n".join(righe[:2])
    resto = "\n".join(righe[2:])
    mancanti = []
    firmato = ore_di_oggi_tutte_firmate(datetime.datetime.now(TZ_ROMA))
    for nome, rx in PAROLE_BLOCCANTI:
        if nome == "firma" and firmato:
            continue  # ore di oggi tutte firmate: la firma non è più bloccante (ex controllo m)
        m = rx.search(resto)
        if m and not rx.search(cima):
            riga = next((r for r in righe[2:] if rx.search(r)), "")
            mancanti.append("«%s» (riga: «%s»)" % (nome, riga.strip()[:100]))
    if not mancanti:
        return None
    return ("Cosa bloccante non in cima (#137): nel messaggio c'è %s ma non nelle prime 2 "
            "righe. Riscrivi il messaggio mettendo la cosa bloccante da sola nella PRIMA "
            "riga, prima di tutto il resto (es. «FIRMA: ...», «USCITA: ...»); se non è "
            "bloccante, togli la parola o spostala in cima." % "; ".join(mancanti))


# ------------------------------- (d) «pubblicato» senza verifica_lezione.py

RIS = "/home/user/corso-informatica-riservato"
RE_PRONTO = re.compile(
    r"pubblicat\w*|(?:è|e')\s+tutto\s+pronto|tutto\s+a\s+posto|(?:è|sono)\s+online|"
    r"possono\s+(?:cominciare|iniziare)", re.I)
RE_NEGAZIONE = re.compile(r"\b(?:non|mai|nulla|niente|nessun\w*|senza|ancora\s+da|da)\s+(?:\w+\s+){0,2}$", re.I)   # 26/11: «nulla pubblicato» e «nessuna ora pubblicata» sono negazioni (falso allarme del mattino)
RE_CLASSE = re.compile(r"\b([1-4])\s*(INF|INFO|TI)\b", re.I)


def classi_in(testo):
    out = []
    for m in RE_CLASSE.finditer(testo):
        c = m.group(1) + ("TI" if m.group(2).upper() == "TI" else "INF")
        if c not in out:
            out.append(c)
    return out


def stato_verifica(classe, oggi, adesso):
    """None se la verifica c'è, è VERDE e ha meno di 15 minuti; altrimenti il problema."""
    nomi = [classe] + (["4TI", "4INF"] if classe in ("4TI", "4INF") else [])
    for nome in nomi:
        f = os.path.join(RIS, "dati", "verifiche-lezione", "%s_%s.json" % (oggi, nome))
        if not os.path.exists(f):
            continue
        d = json.load(open(f, encoding="utf-8"))
        ora = datetime.datetime.fromisoformat(d["ora"])
        eta = (adesso - ora).total_seconds() / 60
        if eta > 15:
            return "la verifica della %s è di %d minuti fa (massimo 15)" % (classe, eta)
        if d.get("esito") != "VERDE":
            return "la verifica della %s non è VERDE: %s" % (classe, d.get("riga", d.get("esito")))
        return None
    return "manca dati/verifiche-lezione/%s_%s.json nel riservato" % (oggi, classe)


def controllo_pronto_senza_verifica(testo):
    if not os.path.isdir(RIS):
        return None
    base = senza_citazioni(senza_codice_in_linea(senza_riquadri(testo)))
    classi_messaggio = classi_in(base)
    if not classi_messaggio:
        return None
    da_verificare, frase = [], None
    for riga in base.splitlines():
        for m in RE_PRONTO.finditer(riga):
            if RE_NEGAZIONE.search(riga[max(0, m.start() - 25):m.start()]):
                continue
            frase = frase or m.group(0)
            for c in (classi_in(riga) or classi_messaggio):
                if c not in da_verificare:
                    da_verificare.append(c)
    if not da_verificare:
        return None
    adesso = datetime.datetime.now(ZoneInfo("Europe/Rome"))
    oggi = adesso.strftime("%Y-%m-%d")
    problemi = []
    for c in da_verificare:
        p = stato_verifica(c, oggi, adesso)
        if p:
            problemi.append(p)
    if not problemi:
        return None
    return ("Pubblicazione non verificata (#63 #83 #104 #105 #115 #120 #127 #128 #135): hai scritto "
            "«%s» per la %s, ma %s. Prima lancia (una riga per classe):\n"
            "python3 /home/user/corso-informatica-riservato/generatori/verifica_lezione.py %s\n"
            "e scrivi «pubblicato» / «è tutto pronto» solo se stampa VERDE; con GIALLO o ROSSO "
            "riscrivi il messaggio dicendo che cosa manca."
            % (frase, ", ".join(da_verificare), "; ".join(problemi), da_verificare[0]))


PUB = "/home/user/corso-informatica"
TZ_ROMA = ZoneInfo("Europe/Rome")


def _git(*arg):
    import subprocess
    r = subprocess.run(["git", "-C", PUB] + list(arg), capture_output=True, text=True, timeout=5)
    return r.returncode, r.stdout.strip()


# (e) link al sito (assorbe il vecchio controllo o, link al riservato)
# (e) link al sito senza «PUBBLICATO» (#79, #78)
RE_LINK_SITO = re.compile(r"nicolaregge-pulse\.github\.io/corso-informatica", re.I)


def controllo_link_senza_pubblicato(testo):
    if not RE_LINK_SITO.search(testo) or not os.path.isdir(PUB):
        return None
    consiglio = ("Prima: bash /home/user/corso-informatica/strumenti/aspetta_pubblicazione.sh (dalla "
                 "cartella del pubblico) e il link solo dopo «PUBBLICATO» (#79).")
    rc, sporchi = _git("status", "--porcelain", "--", "docs")
    if rc == 0 and sporchi:
        return "Link al sito con pagine di docs/ non ancora committate e pushate (#79). " + consiglio
    rc, avanti = _git("diff", "--name-only", "origin/main", "HEAD", "--", "docs")
    if rc == 0 and avanti:
        return "Link al sito con pagine di docs/ non ancora pushate (#79). " + consiglio
    rc, ultimo = _git("log", "-1", "--format=%ct", "--", "docs")
    if rc != 0 or not ultimo:
        return None
    if datetime.datetime.now().timestamp() - int(ultimo) > 2 * 3600:
        return None  # nessuna modifica alle pagine nelle ultime 2 ore
    rc, cartella_git = _git("rev-parse", "--absolute-git-dir")
    timbro = os.path.join(cartella_git, "ultimo-pubblicato") if rc == 0 else ""
    sha = open(timbro).read().strip() if timbro and os.path.exists(timbro) else ""
    if sha:
        rc, dopo = _git("diff", "--name-only", sha, "HEAD", "--", "docs")
        if rc == 0 and not dopo:
            return None
    return ("Link al sito dato senza «PUBBLICATO» per le ultime modifiche alle pagine (#79): il docente "
            "vedrebbe la versione vecchia. " + consiglio)


# (o) link al riservato senza profilo personale; script dal riservato (#48; 07/10 n. 29)
RE_LINK_RISERVATO = re.compile(r"github\.com/nicolaregge-pulse/corso-informatica-riservato\S*", re.I)


def controllo_link_riservato(testo):
    m = RE_LINK_RISERVATO.search(testo)
    if not m:
        return None
    if "automazione-corso.gs" in m.group(0):
        return ("Script da copiare dal repository riservato (#48): nella finestra PIAMARTA dà 404. Si "
                "copia dal link pubblico https://raw.githubusercontent.com/nicolaregge-pulse/"
                "corso-informatica/main/strumenti/automazione-corso.gs (regola 10).")
    if not re.search(r"personale", testo, re.I):
        return ("Link al repository riservato senza il passo «apri la finestra Chrome dell'account "
                "PERSONALE» prima (07/10 n. 29, #48): nella finestra PIAMARTA dà 404.")
    return None


# (m) firma ricordata per ore già firmate (#36, #52, #87, #96; 05/10 n. 11)
RE_RICORDA_FIRMA = re.compile(
    r"(?:ricorda(?:ti)?\s+(?:di\s+)?|devi\s+|vanno\s+|va\s+)firm\w*|firma\s+(?:le|l['’]|la)\s*or|"
    r"non\s+(?:risulta|risultano|sono|è)\s+(?:ancora\s+)?firmat\w*|firmare\s+entro|(?<!niente )da\s+firmare",
    re.I)


def ore_di_oggi_tutte_firmate(adesso):
    f = os.path.join(PUB, "FIRME-REGISTRO-2026-27.md")
    if not os.path.exists(f):
        return False
    data = adesso.strftime("%d/%m/%Y")
    righe, dentro = [], False
    for r in open(f, encoding="utf-8"):
        if r.startswith("## "):
            dentro = data in r
            continue
        if dentro and re.search(r"\bor[ae]\b", r, re.I):
            righe.append(r)
    if not righe:
        return False
    return all(re.search(r"firmat", r, re.I) and not re.search(r"non\s+firmat|da\s+firmare|manca", r, re.I)
               for r in righe)


def ultimo_messaggio_docente(transcript_path, max_byte=8 * 1024 * 1024):
    try:
        with open(os.path.expanduser(transcript_path), "rb") as f:
            f.seek(0, os.SEEK_END)
            dim = f.tell()
            f.seek(max(0, dim - max_byte))
            righe = f.read().split(b"\n")
    except Exception:
        return ""
    for r in reversed(righe):
        try:
            d = json.loads(r)
        except Exception:
            continue
        if d.get("type") != "user" or d.get("isSidechain") or d.get("isMeta"):
            continue
        c = (d.get("message") or {}).get("content")
        if isinstance(c, str):
            return c
        if isinstance(c, list):
            testi = [x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text"]
            if testi:
                return "\n".join(testi)
    return ""


# (gg) «prima ora» del docente: si dice l'orario (#159)
# 04/11/2026: solo ordinali veri («prima ora», «3ª ora») e il comando «PUBB n»; «tra 1 ora» non conta.
RE_ORA_ORDINALE = re.compile(r"\b(?:prima|seconda|terza|quarta|quinta|sesta)\s+ora\b|\b[1-6]\s*[ª°]\s*ora\b|"
                             r"\b[1-6]a\s+ora\b|^\s*PUBB\s+[1-6]\b", re.I | re.M)
RE_ORARIO = re.compile(r"\b(?:[01]?\d|2[0-3])(?::\d{2})?\s*[-–]\s*(?:[01]?\d|2[0-3])(?::\d{2})?\b|\bdalle\s+\d{1,2}\b|\balle\s+\d{1,2}\b")


def controllo_ora_ordinale(testo, data):
    richiesta = ultimo_messaggio_docente(data.get("transcript_path") or "")
    m = RE_ORA_ORDINALE.search(richiesta or "")
    if not m or re.search(r"sicurezza|quiz\s+della|[1-5]ª\s+ora\s+di\s+sicurezza", richiesta, re.I):
        return None
    if RE_ORARIO.search(senza_riquadri(testo)):
        return None
    return ("Il docente ha detto «%s» (#159): «prima ora» è l'ora della GIORNATA. Nella risposta si scrive l'orario "
            "(per esempio «8-9») così l'equivoco si vede subito; nel dubbio si fa in entrambe." % m.group(0))



# ------------------------------------- (ff) formato kit e documenti (12/11/2026)
# Chiude la famiglia di errori sul formato: #282, #285-#289, #293, #309, #311 (GUIDA-MESSAGGI 03sexies-03octies).
# Il controllo vede solo i blocchi (text, tool_use) della trascrizione, NON come l'app li mostra.
import hashlib
import tempfile

STATO_FORMATO = os.environ.get("CORSO_STATO_FORMATO",
                               os.path.join(tempfile.gettempdir(), "corso-controllo-formato-stato.json"))  # "" = nessuna memoria
EST_DOCUMENTO = (".pdf", ".docx", ".xlsx", ".csv", ".zip")

# 02/12/2026, decisione scritta di Nicola: «togliamo il problema delle cornici colorate: teniamo solo la verde per quando ci
# sono le comunicazioni e tutto il resto andrà su una pagina HTML dedicata, navigabile, protetta da password su GitHub pubblico».
# Finché è True i kit con cornici rosse 🟥 e blu 🟦 sono SOSPESI: R-A, A2, R-B, R-C, R-D (D1-D3) non bloccano e non avvisano.
# Restano attivi R-E (frase vietata) e R-F (cornice verde obbligatoria). Per riattivare i vecchi controlli: False.
KIT_COLORATI_SOSPESI = True


def _riga_di(simbolo, riga):
    return re.match(r"^\s*(?:%s\s*){3,}$" % simbolo, riga) is not None


def _righe(testo):
    return [r for r in testo.splitlines() if r.strip()]


def e_kit(testo):
    """Testo di un kit: righe rosse 🟥🟥 e TITOLO, OGGETTO o un link in un riquadro."""
    if "🟥🟥" not in testo:
        return False
    if re.search(r"\bTITOLO\b|\bOGGETTO\b", testo):
        return True
    return any(t == "riquadro" and any(re.search(r"https?://", r) for r in righe)
               for t, righe in segmenta(testo))


def e_kit_classroom(testo):
    """Kit Classroom: TITOLO e OGGETTO (maiuscoli) con righe rosse o almeno due riquadri."""
    if not (re.search(r"\bTITOLO\b", testo) and re.search(r"\bOGGETTO\b", testo)):
        return False
    return "🟥🟥" in testo or sum(1 for t, _ in segmenta(testo) if t == "riquadro") >= 2


def etichetta_in_riquadro(testo, etichetta):
    righe = testo.splitlines()
    dentro, chiusura = False, None
    for i, r in enumerate(righe):
        m = RE_RECINTO.match(r)
        if not dentro and m:
            dentro, chiusura = True, m.group(1)
            continue
        if dentro and r.strip().startswith(chiusura):
            dentro = False
            continue
        if re.search(r"\b%s\b" % etichetta, r):
            if dentro:
                return True
            for s in righe[i + 1:]:
                if s.strip():
                    if RE_RECINTO.match(s):
                        return True
                    break
    return False


def file_del_comando(inp):
    """Percorsi passati a SendUserFile (file_path, files: elenco di stringhe o di oggetti)."""
    if not isinstance(inp, dict):
        return []
    out = []
    for k in ("file_path", "path"):
        if isinstance(inp.get(k), str):
            out.append(inp[k])
    f = inp.get("files")
    if isinstance(f, str):
        out.append(f)
    elif isinstance(f, list):
        for x in f:
            if isinstance(x, str):
                out.append(x)
            elif isinstance(x, dict):
                v = x.get("path") or x.get("file_path")
                if isinstance(v, str):
                    out.append(v)
    return out


def documenti_del_comando(inp):
    return [f for f in file_del_comando(inp) if f.lower().endswith(EST_DOCUMENTO)]


def _tail_righe(path, n):
    with open(os.path.expanduser(path), "rb") as f:
        f.seek(0, os.SEEK_END)
        dim = f.tell()
        f.seek(max(0, dim - n))
        righe = f.read().split(b"\n")
    return righe[1:] if dim > n else righe  # la prima riga può essere tagliata


def e_messaggio_docente(d):
    """True per un messaggio vero del docente (non risultato di strumento, notifica, feedback di hook)."""
    if d.get("type") != "user" or d.get("isSidechain") or d.get("isMeta"):
        return False
    c = (d.get("message") or {}).get("content")
    if isinstance(c, str):
        testo = c
    elif isinstance(c, list):
        if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
            return False
        testo = "\n".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
    else:
        return False
    origine = d.get("origin")
    genere = origine.get("kind") if isinstance(origine, dict) else None
    if genere:
        return genere == "human"
    t = testo.lstrip()
    return bool(t) and not t.startswith(("Stop hook feedback", "<task-notification", "<system-reminder",
                                         "<command-", "[Image:"))


def eventi_ultimo_turno(transcript_path):
    """([eventi], chiave_turno): i blocchi dell'assistente dall'ultimo messaggio del docente, in ordine.
    Evento = ('text', testo, chiave) oppure ('tool', nome, input, id). Mai un errore: in caso di problemi ([], '')."""
    if not transcript_path:
        return [], ""
    try:
        for n in (1024 * 1024, 8 * 1024 * 1024):
            eventi, chiave, trovato = [], "", False
            for r in reversed(_tail_righe(transcript_path, n)):
                try:
                    d = json.loads(r)
                except Exception:
                    continue
                if d.get("isSidechain"):
                    continue
                if d.get("type") == "assistant":
                    blocchi = (d.get("message") or {}).get("content") or []
                    if isinstance(blocchi, list):
                        for j in range(len(blocchi) - 1, -1, -1):
                            x = blocchi[j]
                            if not isinstance(x, dict):
                                continue
                            if x.get("type") == "text" and (x.get("text") or "").strip():
                                eventi.append(("text", x["text"], "%s/%d" % (d.get("uuid", len(eventi)), j)))
                            elif x.get("type") == "tool_use":
                                eventi.append(("tool", x.get("name", ""), x.get("input") or {},
                                               x.get("id") or "%s/%d" % (d.get("uuid", len(eventi)), j)))
                elif e_messaggio_docente(d):
                    c = (d.get("message") or {}).get("content")
                    testo = c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)[:500]
                    chiave = str(d.get("uuid") or hashlib.sha1(testo.encode("utf-8")).hexdigest()[:12])
                    trovato = True
                    break
            if trovato:
                break
        eventi.reverse()
        return eventi, chiave
    except Exception:
        return [], ""


def _allinea_finale(eventi, finale):
    """Il messaggio finale (last_assistant_message) può non essere ancora scritto nella trascrizione."""
    eventi = list(eventi)
    if finale.strip() and not (eventi and eventi[-1][0] == "text" and eventi[-1][1].strip() == finale.strip()):
        eventi.append(("text", finale, "finale"))
    return eventi


def _h(testo):
    return hashlib.sha1(testo.encode("utf-8")).hexdigest()[:10]


def _testo_dopo_file_sbagliato(ev, i):
    """Messaggio d'errore se il testo dopo il SendUserFile ev[i] sta tra due righe 🟦 o fuori da una cornice 🟩
    (GUIDA-MESSAGGI 03bis/03ter, #422); None se va bene. Il blu incornicia SOLO il documento, il testo è un comunicato."""
    dopo = ev[i + 1] if i + 1 < len(ev) else None
    if dopo is None or dopo[0] != "text" or "🟥🟥" in dopo[1]:
        return None  # niente testo (lo dice l'errore A) oppure kit rosso: vale 03sexies (R-D)
    r = _righe(dopo[1])
    if not r or not _riga_di("🟦", r[0]):
        return None  # lo dice l'errore A
    resto = r[1:]
    nxt = ev[i + 2] if i + 2 < len(ev) else None
    if nxt and nxt[0] == "tool" and nxt[1] == "SendUserFile" and documenti_del_comando(nxt[2]):
        # questo testo è anche l'apertura del documento dopo: finisce con la riga 🟦 e la riga 📄
        if len(resto) >= 2 and _riga_di("🟦", resto[-2]) and re.match(r"^[\s*_>#\-]*📄", resto[-1]):
            resto = resto[:-2]
    if not resto:
        return None
    if len(resto) >= 3 and _riga_di("🟩", resto[0]) and _riga_di("🟩", resto[-1]):
        return None
    return ("Testo dopo il documento nella cornice sbagliata (#422, GUIDA-MESSAGGI 03bis e 03ter): il blu 🟦 incornicia SOLO "
            "il file, il testo che segue è un comunicato e va in cornice VERDE 🟩, e non finisce mai con una riga 🟦. Dopo "
            "SendUserFile la PRIMA riga è 🟦 (chiude il documento), poi la riga 🟩, il testo, la riga 🟩. Esempio: "
            "«🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦» / «🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩» / «Il PDF qui sopra contiene i voti.» / "
            "«🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩». Eccezione: nei kit Classroom (🟥) dopo il file va 🟦 e poi le righe rosse.")


def analizza_formato(eventi, finale):
    """Lista di (codice, chiave, messaggio) per l'ultimo turno. Regole R-A..R-F (GUIDA-MESSAGGI 03octies)."""
    ev = _allinea_finale(eventi, finale)
    testi = [e for e in ev if e[0] == "text"]
    errori = []
    # kit colorati sospesi (Nicola 2/12/2026): R-A, A2, R-B, R-C e R-D lavorano su una lista vuota
    ev_kit = [] if KIT_COLORATI_SOSPESI else ev

    # R-A: ogni documento ha la cornice blu (testo con 🟦 e 📄 prima, testo con 🟦 dopo) (#309, #285)
    for i, e in enumerate(ev_kit):
        if e[0] != "tool" or e[1] != "SendUserFile":
            continue
        docs = documenti_del_comando(e[2])
        if not docs:
            continue  # immagini e altri file: fuori dalla regola
        prima = ev[i - 1] if i > 0 else None
        dopo = ev[i + 1] if i + 1 < len(ev) else None
        mancano = []
        if prima is None or prima[0] != "text":
            mancano.append("subito prima del file non c'è un testo (c'è uno strumento o niente)")
        else:
            r = _righe(prima[1])
            if not (len(r) >= 2 and _riga_di("🟦", r[-2]) and re.match(r"^[\s*_>#\-]*📄", r[-1])):
                mancano.append("il testo prima del file non finisce con una riga di quadratini blu 🟦 seguita da una riga "
                               "che comincia con 📄")
        if dopo is None or dopo[0] != "text":
            mancano.append("subito dopo il file non c'è un testo (c'è uno strumento o niente)")
        else:
            r = _righe(dopo[1])
            if not (r and _riga_di("🟦", r[0])):
                mancano.append("il testo dopo il file non comincia con una riga di quadratini blu 🟦")
        # A2 (30/11/2026): dopo il file la PRIMA riga è 🟦 (chiusura); il testo successivo sta in cornice 🟩 e non finisce con 🟦
        dopo_a2 = _testo_dopo_file_sbagliato(ev, i)
        if dopo_a2:
            errori.append(("A2", e[3] + "/dopo", dopo_a2))
        if mancano:
            errori.append(("A", e[3], "Documento senza cornice blu (#309, #285): per «%s» %s. Formato: testo che FINISCE "
                           "con una riga 🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦 e una riga «📄 NOME DEL DOCUMENTO ⬇️»; subito dopo "
                           "SendUserFile (stesso file, nessun altro strumento in mezzo); subito dopo un testo che COMINCIA con "
                           "una riga 🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦. Rimanda il file così, mai una scheda da sola. COME RIMANDARE, in 3 passi di fila: "
                           "(1) scrivi una frase che dice a che serve, poi la riga 🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦 e la riga «📄 NOME ⬇️»; "
                           "(2) subito SendUserFile dello stesso file; (3) scrivi la riga 🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦 (chiude il file) e, "
                           "se serve un commento, una cornice VERDE 🟩 con il testo (mai tra due righe blu, #422); nessun'altra riga o strumento tra (1), (2) e (3)."
                           % (os.path.basename(docs[0]), "; ".join(mancano))))

    # R-B: un solo PDF per risposta quando ci sono i kit rossi (#311)
    n_pdf = sum(1 for e in ev if e[0] == "tool" and e[1] == "SendUserFile"
                for f in file_del_comando(e[2]) if f.lower().endswith(".pdf"))
    if not KIT_COLORATI_SOSPESI and n_pdf >= 2 and any("🟥🟥" in t[1] for t in testi):
        errori.append(("B", "turno", "Due kit/due PDF nella stessa risposta (il testo sparisce) (#311): nel turno ci sono %d "
                       "PDF mandati con SendUserFile e righe rosse 🟥🟥: l'app sostituisce con un riassunto il testo scritto "
                       "prima di ogni scheda e il kit non si vede. Un solo kit e un solo PDF per risposta: manda ora il "
                       "primo kit nel formato giusto e il secondo nel messaggio dopo." % n_pdf))

    # R-C: il kit si consegna in un turno pulito (#293)
    for i, e in enumerate(ev_kit):
        if e[0] == "text" and e_kit(e[1]):
            sporchi = []
            for x in ev[:i]:
                if x[0] == "tool" and x[1] != "SendUserFile" and x[1] not in sporchi:
                    sporchi.append(x[1])
            if sporchi:
                errori.append(("C", "turno", "Kit in turno sporco (#293, GUIDA-MESSAGGI 03octies «turno pulito»): prima del "
                               "kit, in questo turno, ci sono stati strumenti (%s) e l'app non mostra il testo del kit. "
                               "NON mandare il kit adesso e NON usare le cornici colorate: rispondi in testo semplice, una "
                               "riga, dicendo che il kit arriva nel prossimo messaggio; nel turno pulito successivo "
                               "consegnalo senza nessuno strumento prima (comandi, controlli, agenti si fanno prima)."
                               % ", ".join(sporchi[:6])))
            break

    # R-D: kit Classroom nello standard 03sexies (#287-#289)
    for i, e in enumerate(ev_kit):
        if e[0] == "text" and e_kit_classroom(e[1]):
            k = _h(e[1])
            r = _righe(e[1])
            if not (r and _riga_di("🟥", r[0])):
                errori.append(("D1", k, "Kit Classroom senza cornice rossa in testa (#289): il primo blocco deve cominciare "
                               "con una riga di quadratini rossi 🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥, poi TITOLO e OGGETTO."))
            if not (etichetta_in_riquadro(e[1], "TITOLO") and etichetta_in_riquadro(e[1], "OGGETTO")):
                errori.append(("D2", k, "Kit Classroom con TITOLO e OGGETTO fuori dai riquadri (#282, #289): ognuno va in un "
                               "riquadro di codice (tre apici ```) da copiare, uno per valore, subito dopo la sua etichetta."))
            ultimo = testi[-1][1]
            rf = _righe(ultimo)
            if not (rf and _riga_di("🟥", rf[-1])):
                errori.append(("D3", k, "Kit Classroom con testo dopo la riga rossa finale, o senza (#288, #289, #293): l'ultimo "
                               "testo del kit (quello dopo il PDF) deve avere come ULTIMA cosa una riga di quadratini rossi "
                               "🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥; niente registro, quiz o «Non provato» dopo (solo righe vuote)."))
            break

    # R-E: frase vietata nell'oggetto (#289, 03octies)
    for t in testi:
        if (e_kit(t[1]) or e_kit_classroom(t[1])) and re.search(r"lo\s+facciamo\s+quando\s+lo\s+dico\s+io", t[1], re.I):
            errori.append(("E", _h(t[1]), "Frase vietata nell'oggetto (03octies): togli «lo facciamo quando lo dico io». Al "
                           "massimo «Seguirà il quiz.», oppure niente."))
            break

    # R-F: ogni messaggio che non è un kit ha la cornice verde (#291)
    e_un_kit = any(e_kit(t[1]) or e_kit_classroom(t[1]) for t in testi)
    f = finale.strip()
    rf = _righe(f)
    if (not e_un_kit and len(f) >= 60 and len(rf) >= 2 and not f.startswith(("🔴", "🟥", "🟦"))
            and "🟩🟩🟩" not in f):
        errori.append(("F", _h(f), "Messaggio senza cornice verde (#291): ogni messaggio per il docente che non è un kit "
                       "sta in una cornice verde, con una riga di quadratini verdi 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 sopra e "
                       "una sotto (la prima riga resta la cosa bloccante, R4). Eccezioni: risposte che cominciano con 🔴 o "
                       "con una riga 🟥/🟦, e risposte brevi (sotto i 60 caratteri)."))
    return errori


def _nuovi_errori(chiave_turno, errori):
    """Toglie gli errori già segnalati in questo turno (un SendUserFile vecchio non fa bloccare per sempre)."""
    if not STATO_FORMATO or not chiave_turno:
        return errori
    try:
        try:
            stato = json.load(open(STATO_FORMATO, encoding="utf-8"))
        except Exception:
            stato = {}
        visti = set(stato.get(chiave_turno, []))
        nuovi = [e for e in errori if "%s|%s" % (e[0], e[1]) not in visti]
        if nuovi:
            stato[chiave_turno] = sorted(visti | {"%s|%s" % (e[0], e[1]) for e in nuovi})
            for k in list(stato)[:-30]:
                del stato[k]
            json.dump(stato, open(STATO_FORMATO, "w", encoding="utf-8"))
        return nuovi
    except Exception:
        return errori


def controllo_formato(testo, data):
    if "last_assistant_message" in data and not (data.get("last_assistant_message") or "").strip():
        return None  # turno senza testo per il docente (per esempio notifica di un agente): niente da controllare
    eventi, chiave = eventi_ultimo_turno(data.get("transcript_path") or "")
    errori = _nuovi_errori(chiave, analizza_formato(eventi, testo))
    if not errori:
        return None
    return ("Formato dei kit e dei documenti sbagliato (GUIDA-MESSAGGI 03sexies-03octies; famiglia #282, #285-#289, #293, "
            "#309, #311). Tu non vedi come l'app mostra la risposta: segui questo schema.\n"
            + "\n".join("   - [%s] %s" % (e[0], e[2]) for e in errori))


# ------------------------------------------------------------- transcript

def ultimo_testo_assistente(transcript_path, max_righe=4000):
    try:
        with open(os.path.expanduser(transcript_path), "rb") as f:
            f.seek(0, os.SEEK_END)
            dim = f.tell()
            f.seek(max(0, dim - 8 * 1024 * 1024))
            righe = f.read().split(b"\n")[-max_righe:]
    except Exception:
        return ""
    for r in reversed(righe):
        try:
            d = json.loads(r)
        except Exception:
            continue
        if d.get("isSidechain") or d.get("type") != "assistant":
            continue
        parti = [x.get("text", "") for x in (d.get("message") or {}).get("content") or []
                 if isinstance(x, dict) and x.get("type") == "text"]
        testo = "\n".join(p for p in parti if p)
        if testo.strip():
            return testo
    return ""


# (hh) «non ha consegnato» senza dato fresco (#314, 12/11/2026)
RE_NON_CONSEGNATO = re.compile(
    r"\bnon\s+(?:ha|hanno)\s+(?:ancora\s+)?consegnat\w*|\bnon\s+(?:ha|hanno)\s+(?:ancora\s+)?fatto\s+(?:il|i)\s+quiz",
    re.I)
RE_ORA_DATO = re.compile(
    r"(?:letto|letta|lette|letti|scaricat\w+|aggiornat\w+|ultim[ao]\s+\w+|dato|dati|screenshot|fonte)"
    r"[^.\n;]{0,60}?\b(?:alle|delle)\s+(\d{1,2})[:.](\d{2})(?::(\d{2}))?", re.I)
SOGLIA_DATO_MIN = 3


def controllo_dato_vecchio(testo, adesso=None):
    t = senza_citazioni(senza_codice_in_linea(senza_riquadri(testo)))
    m = RE_NON_CONSEGNATO.search(t)
    if not m or re.search(r"non\s+provat", t, re.I):
        return None
    adesso = adesso or datetime.datetime.now(TZ_ROMA)
    orari = []
    for g in RE_ORA_DATO.finditer(t):
        try:
            orari.append(adesso.replace(hour=int(g.group(1)), minute=int(g.group(2)),
                                        second=int(g.group(3) or 0), microsecond=0))
        except ValueError:
            continue
    frase = t[max(0, m.start() - 30):m.end() + 30].replace("\n", " ").strip()
    if not orari:
        return ("«Non ha consegnato» senza fonte e ora del dato (#314, R7.1): «...%s...». Scrivi la fonte e l'ora "
                "(per esempio «letto dal foglio alle 13:58») oppure «non provato»." % frase)
    eta = (adesso - min(orari)).total_seconds() / 60.0
    if eta > SOGLIA_DATO_MIN:
        return ("«Non ha consegnato» con un dato di %d minuti fa (#314, R7.1, R8.4): «...%s...». Una consegna può "
                "essere arrivata dopo. Rileggi la fonte adesso, oppure scrivi «non risulta consegnato nel dato delle "
                "%s (%d minuti fa), può essere cambiato»." % (round(eta), frase, min(orari).strftime("%H:%M"), round(eta)))
    return None


def controllo_link(testo):
    return controllo_link_senza_pubblicato(testo) or controllo_link_riservato(testo)


# (kk)(ll)(mm) Controlli del 23/11/2026 (errori #386-#389, libreria strumenti/controlli_consegna.py)
def _consegna():
    """La libreria dei controlli; None se manca (il resto dell'hook gira lo stesso)."""
    try:
        sys.path.insert(0, os.path.join(PUB, "strumenti"))
        import controlli_consegna
        return controlli_consegna
    except Exception:
        return None


def testo_ultimo_docente(transcript_path, max_byte=4 * 1024 * 1024):
    """Testo dell'ultimo messaggio vero del docente (non risultati di strumenti, notifiche, feedback di hook)."""
    for r in reversed(_tail_righe(transcript_path, max_byte) if transcript_path else []):
        try:
            d = json.loads(r)
        except Exception:
            continue
        if e_messaggio_docente(d):
            c = (d.get("message") or {}).get("content")
            if isinstance(c, str):
                return c
            return "\n".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
    return ""


def controllo_pacchetto_pubb(testo, data):
    """(kk) #386: «PUBB n» / «dati per Classroom» e la risposta non ha il pacchetto nel formato rosso/blu con TITOLO e OGGETTO."""
    lib = _consegna()
    if lib is None:
        return None
    tp = data.get("transcript_path") or ""
    docente = testo_ultimo_docente(tp)
    if not lib.richiesta_di_pacchetto(docente):
        return None
    eventi, chiave = eventi_ultimo_turno(tp)
    testi = [e[1] for e in _allinea_finale(eventi, testo) if e[0] == "text"]
    frase = lib.pacchetto_pubb_mancante(docente, testi)
    if not frase:
        return None
    return frase if _nuovi_errori(chiave, [("PUBB", "pacchetto", frase)]) else None


def controllo_file_predefinito(testo, data):
    """(ll) #388: file xlsx/docx/csv/md mandato senza che il docente abbia chiesto quel formato (il predefinito è il PDF)."""
    lib = _consegna()
    if lib is None:
        return None
    tp = data.get("transcript_path") or ""
    eventi, chiave = eventi_ultimo_turno(tp)
    percorsi = [f for e in eventi if e[0] == "tool" and e[1] == "SendUserFile" for f in file_del_comando(e[2])]
    if not percorsi:
        return None
    testi = [e[1] for e in _allinea_finale(eventi, testo) if e[0] == "text"]
    frase = lib.file_non_pdf_non_richiesto(percorsi, testo_ultimo_docente(tp), testi)
    if not frase:
        return None
    return frase if _nuovi_errori(chiave, [("PDF", "formato", frase)]) else None


def controllo_cruscotto_oggi(testo, data=None, adesso=None, pub=None):
    """(mm) #389: «il cruscotto è pronto/aggiornato/live» per una classe che oggi ha lezione (già iniziata) e il cui ultimo dato
    non è di oggi, senza dirlo («DATI VECCHI», «ultimo dato del 05/11», «non provato»)."""
    lib = _consegna()
    if lib is None:
        return None
    base = senza_citazioni(senza_codice_in_linea(senza_riquadri(testo)))
    classi, frase = lib.messaggio_dice_cruscotto_pronto(base)
    if not classi:
        return None
    adesso = adesso or datetime.datetime.now(TZ_ROMA)
    oggi = adesso.strftime("%Y-%m-%d")
    pub = pub or PUB
    try:
        spec = importlib.util.spec_from_file_location("cc_consegna", os.path.join(PUB, "strumenti", "controlla_controlli.py"))
        cc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cc)
        lezioni, coperto = cc.lezioni_di(oggi, pub)
        inizio = {v["classe"]: v["da"] for v in reversed(cc._lezioni_da_testi(oggi, pub))}
    except Exception:
        return None
    problemi = []
    for c in classi:
        if c not in [l[0] for l in lezioni]:
            continue   # oggi la classe non ha lezione: il cruscotto di oggi non esiste
        da = inizio.get(c, "08:00")
        if adesso.strftime("%H:%M") < da:
            continue   # la lezione non è ancora cominciata
        p = lib.cruscotto_senza_dati_di_oggi(c, oggi, pub)
        if p:
            problemi.append(p)
    if not problemi:
        return None
    return ("Cruscotto senza i dati di oggi (#389, R8.4): hai scritto «%s» ma %s. Il cruscotto è «pronto» solo con un dato di oggi; "
            "altrimenti scrivi «DATI VECCHI» con l'ora dell'ultimo dato (R8.4) o «non provato», e dì che cosa serve per avere "
            "il dato di oggi (giro automatico ogni 2 minuti, R9.3)." % (frase.strip(), "; ".join(problemi)))


# (ii) Messaggio troppo lungo (R4.2; errori #242, #250, #342; 16/11/2026): avviso NON bloccante.
# Il docente cammina tra i banchi: «se ho da leggere più di 10 righe non ne ho il tempo».
# Si contano le righe di testo fuori dai riquadri di codice (i riquadri da copiare non contano).
MAX_RIGHE_TESTO = 10
MAX_PAROLE_TESTO = 160


def avviso_lunghezza(testo):
    t = senza_citazioni(senza_riquadri(testo))
    righe = [r for r in t.splitlines() if r.strip()]
    parole = len(re.findall(r"\w+", t))
    if len(righe) <= MAX_RIGHE_TESTO and parole <= MAX_PAROLE_TESTO:
        return None
    return ("Avviso (non blocca, R4.2, #242/#250/#342, 16/11/2026): il messaggio ha %d righe e %d parole fuori dai "
            "riquadri (limite %d righe, %d parole). Il docente non ha il tempo di leggere di più: dai solo la cosa "
            "bloccante, il riquadro da copiare e il prossimo passo; il resto va in un file." %
            (len(righe), parole, MAX_RIGHE_TESTO, MAX_PAROLE_TESTO))


# (jj) Codice non in fondo (R4 3ter; errore #350, 17/11/2026): avviso NON bloccante.
# Il codice o il testo da copiare sta in UN riquadro in fondo (o in testa): i passi numerati vanno tutti prima.
RE_PASSO_NUMERATO = re.compile(r"^\s*\d+[.)]\s+\S")


def avviso_codice_non_in_fondo(testo):
    seg = segmenta(testo)
    ultimo = None
    for i, (t, _r) in enumerate(seg):
        if t == "riquadro":
            ultimo = i
    if ultimo is None:
        return None
    dopo = [r for t, righe in seg[ultimo + 1:] if t == "testo" for r in righe]
    passi = [r for r in dopo if RE_PASSO_NUMERATO.match(r)]
    if not passi:
        return None
    return ("Avviso (non blocca, R4 3ter, #350, 17/11/2026): codice non in fondo: dopo il riquadro da copiare ci sono "
            "ancora passi numerati (%d). Il codice sta in UN riquadro da solo, in FONDO al messaggio; i passi stanno "
            "tutti prima, scritti per intero." % len(passi))


# (oo) «Non posso creare il Moduli» (errore #375, ricorrenze 19/11 e 02/12/2026): avviso NON bloccante.
# Il Moduli si crea con la Fabbrica (strumenti/crea_quiz_fabbrica.py + SPEC): passo in INFO-PIU-USATE sezione 9 (riservato).
RE_NON_POSSO_MODULI = re.compile(r"non\s+posso\s+creare\s+(?:il|un)\s+modul[oi]|nessuno\s+strumento\s+moduli", re.I)


def avviso_non_posso_moduli(testo):
    t = senza_citazioni(senza_riquadri(testo))
    m = RE_NON_POSSO_MODULI.search(t)
    if not m:
        return None
    return ("Avviso (non blocca, #375, 19/11 e 02/12/2026): hai scritto «%s». Il Moduli lo crei tu con la Fabbrica: "
            "leggi INFO-PIU-USATE-v1.2.md sezione 9 (riservato) e lancia strumenti/crea_quiz_fabbrica.py con la SPEC; "
            "non chiedere al docente di lanciare uno script." % m.group(0))


# (pp) DIDAweb a mano con F12/Console (errore #486, 14/12/2026; ricorrenza di #350/#367): avviso NON bloccante.
# I voti su DIDAweb = SOLO i segnalibri «Voti DIDAweb AUTO» + il pacchetto (INFO-PIU-USATE sezione 2, riservato).
RE_DIDAWEB_VOTI = re.compile(r"didaweb|did[a]?\s*web", re.I)
RE_F12_CONSOLE = re.compile(r"\bF12\b|\bconsole\b", re.I)


def avviso_didaweb_f12(testo):
    t = senza_citazioni(testo)
    if not (RE_DIDAWEB_VOTI.search(t) and re.search(r"\bvot[oi]\b", t, re.I)):
        return None
    m = RE_F12_CONSOLE.search(t)
    if not m:
        return None
    return ("Avviso (non blocca, #486, 14/12/2026): hai scritto «%s» parlando di DIDAweb e voti. Gli script dei voti sono SEMPRE E SOLO "
            "i segnalibri di Chrome (cartella DidaWeb): leggi INFO-PIU-USATE sezione 2 (riservato) e dai SOLO il segnalibro "
            "«Voti DIDAweb AUTO» + il pacchetto (GG/MM/AAAA h N | Argomento max 65 caratteri | Cognome Nome;voto ...), "
            "senza F12, Console o script nuovi." % m.group(0))


# (nn) Più valori in UN riquadro (30/11/2026, errore #420; R4.4 «un valore per riquadro», GUIDA-MESSAGGI 02ter): i titoli (registro,
# Classroom) vanno ciascuno in una casella a parte. Un TESTO lungo o uno script (scaletta, codice) resta in UN riquadro (R4 3ter).
RE_TITOLO_CLASSE = re.compile(r"^\s*[1-4]\s*(?:INF|INFO|TI)\b[^\n]{0,40}?:", re.I)
RE_CONTESTO_TITOLI = re.compile(r"titol|registro|classroom", re.I)
RE_CONTESTO_TITOLO_SOLO = re.compile(r"\btitol[oi]\b", re.I)
RE_ELENCO_NUMERATO = re.compile(r"^\s*\d+[.)]\s+\S")
RE_CARATTERI_CODICE = re.compile(r"[{}<>;=$#\\|\[\]()`]|://|^\s*(?:def|import|git|python3?|bash|cd|ls|sudo|var|let|const|function)\b")
RE_NON_LATINO = re.compile(r"[\u0590-\u08FF\u3000-\u9FFF\uAC00-\uD7AF]")


def _valori_separati(righe):
    """«classe» / «generico» se le righe di un riquadro sembrano 2+ valori brevi (titoli) da mettere in caselle diverse."""
    pieni = [r.strip() for r in righe if r.strip()]
    if len(pieni) < 2 or len(pieni) > 12 or any(len(r) > 120 for r in pieni):
        return None
    if len(righe) != len(pieni):
        return None   # righe vuote = paragrafi = testo lungo
    if sum(1 for r in pieni if RE_TITOLO_CLASSE.match(r)) >= 2:
        return "classe"
    return "generico" if _generico_titoli(pieni) else None


def _generico_titoli(pieni):
    if any(len(r) >= 80 for r in pieni) or sum(len(r) for r in pieni) / len(pieni) > 60:
        return False
    if any(RE_ELENCO_NUMERATO.match(r) or RE_CARATTERI_CODICE.search(r) or RE_NON_LATINO.search(r) for r in pieni):
        return False
    if any(re.search(r"[.!?:]\s*$", r) for r in pieni):
        return False
    return True


def controllo_valori_in_un_riquadro(testo):
    prima = []
    for tipo, righe in segmenta(testo):
        if tipo == "testo":
            prima.append("\n".join(righe))
            continue
        contesto = "\n".join(prima)
        gen = _valori_separati(righe)
        if gen == "classe" and RE_CONTESTO_TITOLI.search(contesto):
            pass
        elif gen == "generico" and RE_CONTESTO_TITOLO_SOLO.search(contesto):
            pass
        else:
            continue
        n = len([r for r in righe if r.strip()])
        return ("Più valori in UN riquadro (R4.4, errore #420, 30/11/2026, docente: «I titoli devono essere copiati separatamente quindi 5 "
                "caselle di testo diverse»): il riquadro ha %d righe, ognuna è un valore da incollare in un campo diverso (titoli, nomi, "
                "link). Un valore = UNA casella di codice, ciascuna col suo passo: per esempio «1INF 8-9» → una casella con solo il "
                "titolo, poi «1INF 9-10» → un'altra casella con solo il suo titolo. Fanno eccezione un testo lungo o uno script (R4 3ter): "
                "quelli restano in UN riquadro." % n)
    return None


# ---------------------------------------------------------------- controlli rimessi il 23/11/2026 (ordine del docente)
# Libreria controlli_ripristinati.py (testo) + qui i controlli che servono lo stato (firme, trascrizione).
def _ripristinati():
    try:
        spec = importlib.util.spec_from_file_location(
            "controlli_ripristinati", os.path.join(os.path.dirname(os.path.abspath(__file__)), "controlli_ripristinati.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m
    except Exception:
        return None


def controllo_firma_ricordata(testo, adesso=None):
    """R5.1 (ex (m); errori #87 #96): si ricorda la firma solo per le ore che FIRME-REGISTRO non dà come firmate. BLOCCO.
    Non vale se il messaggio parla di un'altra data (per esempio la firma di ieri ancora da confermare)."""
    t = senza_citazioni(senza_codice_in_linea(senza_riquadri(testo)))
    adesso = adesso or datetime.datetime.now(TZ_ROMA)
    m = RE_RICORDA_FIRMA.search(t)
    if not m or not ore_di_oggi_tutte_firmate(adesso):
        return None
    oggi = adesso.strftime("%d/%m")
    for d in re.findall(r"\b(\d{1,2})/(\d{1,2})\b", t):
        if "%02d/%02d" % (int(d[0]), int(d[1])) != oggi:
            return None
    return ("Firma ricordata per ore già firmate (R5.1, errori #87 e #96): «%s». FIRME-REGISTRO-2026-27.md dà tutte le ore di oggi "
            "come firmate (colonna Firma con data e ora, o «FIRMA ✓» in verde = firmata). Togli il promemoria della firma, o "
            "scrivi solo per quali ore non risulta firmata." % t[max(0, m.start() - 20):m.end() + 40].replace("\n", " ").strip())


def controllo_firma_presto(testo, adesso=None, richiesta_docente=""):
    """R5.1, errore #470 (10/12/2026): il docente ha detto «la firma dalle 13 in poi»: prima delle 13:00 (Roma)
    nessun promemoria della firma, salvo che sia lui a chiederne. BLOCCO."""
    adesso = adesso or datetime.datetime.now(TZ_ROMA)
    if adesso.hour >= 13 or re.search(r"firm", richiesta_docente or "", re.I):
        return None
    t = senza_citazioni(senza_codice_in_linea(senza_riquadri(testo)))
    m = RE_RICORDA_FIRMA.search(t) or re.search(r"^\W*FIRMA\s*:", t, re.M)
    if not m:
        return None
    return ("Promemoria della firma prima delle 13:00 (R5.1, errore #470): il docente ha detto «la firma dalle 13 in poi» "
            "(10/12/2026). Togli la firma dal messaggio; si ricorda solo da 13:00, entro le 14:05.")


def _documenti_turno(ev):
    return [(i, e) for i, e in enumerate(ev) if e[0] == "tool" and e[1] == "SendUserFile" and documenti_del_comando(e[2])]


def controlli_con_trascrizione(testo, data):
    """Controlli che guardano l'ultimo turno: [(tipo, messaggio)].
    #373 (R4, BLOCCO): con più file nel turno, ognuno ha prima una frase che dice a che serve.
    #143 (avviso): al massimo 2 aiutanti accesi insieme (più di 2 strumenti Agent nel turno).
    #165 (avviso): i dati che il docente deve scrivere vanno in caselle (foglio Google), non in un PDF."""
    out = []
    eventi, _chiave = eventi_ultimo_turno(data.get("transcript_path") or "")
    ev = _allinea_finale(eventi, testo)
    docs = _documenti_turno(ev)
    if len(docs) >= 2:
        senza = []
        for i, e in docs:
            prima = ev[i - 1] if i > 0 else None
            if prima is None or prima[0] != "text":
                continue  # lo segnala già la cornice blu (R-A)
            frase = " ".join(r for r in _righe(prima[1]) if not re.search(r"🟦|📄", r))
            parole = re.findall(r"\w+", frase)
            if len(parole) < 3 or re.fullmatch(r"\W*(?:ecco(?:li|lo|la)?)\W*", frase.strip(), re.I):
                senza.append(os.path.basename(documenti_del_comando(e[2])[0]))
        if senza:
            out.append(("blocco", "Più file senza dire a che serve ognuno (R4, errore #373): %s. Prima di ogni file scrivi una frase "
                        "che dice a che serve (per esempio «A serve per l'ora 1»), perché il docente li apre uno per uno e deve "
                        "capire quale è quale." % ", ".join(senza[:5])))
    n_agenti = sum(1 for e in ev if e[0] == "tool" and e[1] in ("Agent", "Task"))
    if n_agenti > 2:
        out.append(("avviso", "Avviso (non blocca, errore #143): in questo turno hai avviato %d aiutanti (Agent): al massimo 2 accesi "
                    "insieme; il resto in coda." % n_agenti))
    docente = testo_ultimo_docente(data.get("transcript_path") or "")
    if re.search(r"\b(?:griglia|da\s+compilare|compilare)\b", docente, re.I) \
            and any(f.lower().endswith(".pdf") for _i, e in docs for f in file_del_comando(e[2])) \
            and not re.search(r"\bpdf\b", docente, re.I):
        out.append(("avviso", "Avviso (non blocca, errore #165): un dato che il docente deve scrivere (griglia, voti da compilare) "
                    "va in caselle di un foglio Google, non in un PDF: dai il link del foglio con l'account PIAMARTA."))
    return out


def controlli_rimessi(testo, data):
    """([motivi che bloccano], [avvisi]) di tutti i controlli rimessi il 23/11/2026."""
    blocchi, avvisi = [], []
    t = senza_citazioni(senza_codice_in_linea(senza_riquadri(testo)))
    docente = ""
    try:
        docente = testo_ultimo_docente(data.get("transcript_path") or "")
    except Exception:
        docente = ""
    lib = _ripristinati()
    if lib is not None:
        try:
            for tipo, msg in lib.esegui(t, testo, docente):
                (blocchi if tipo == "blocco" else avvisi).append(msg)
        except Exception:
            pass
    try:
        m = controllo_firma_ricordata(testo)
        if m:
            blocchi.append(m)
    except Exception:
        pass
    try:
        m = controllo_firma_presto(testo, None, ultimo_messaggio_docente(data.get("transcript_path") or ""))
        if m:
            blocchi.append(m)
    except Exception:
        pass
    try:
        for tipo, msg in controlli_con_trascrizione(testo, data):
            (blocchi if tipo == "blocco" else avvisi).append(msg)
    except Exception:
        pass
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import controllo_nomi
        soli = controllo_nomi.avviso_nome_solo(t)
        if soli:
            avvisi.append("Avviso (non blocca, errore #281, R1.4/R7.4): c'è il solo nome di battesimo di %s. In chat gli allievi si "
                          "indicano con COGNOME e nome." % ", ".join(soli[:5]))
    except Exception:
        pass
    return blocchi, avvisi


# ---------------------------------------------------------------- filtro di buon senso (23/11/2026, errore #390)
# Libreria filtro_buon_senso.py: domande ovvie, modalità assenza (config/modalita-assenza.json), messaggi lunghi, più domande,
# ripetizioni, conteggi senza fonte. BLOCCA (il messaggio va riscritto). Memoria dell'ultimo messaggio consegnato in un file
# temporaneo (CORSO_STATO_BUON_SENSO; "" = nessuna memoria).
STATO_BUON_SENSO = os.environ.get("CORSO_STATO_BUON_SENSO",
                                  os.path.join(tempfile.gettempdir(), "corso-filtro-buon-senso-stato.json"))


def _filtro_lib():
    try:
        spec = importlib.util.spec_from_file_location(
            "filtro_buon_senso", os.path.join(os.path.dirname(os.path.abspath(__file__)), "filtro_buon_senso.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m
    except Exception:
        return None


def _stato_buon_senso(sessione):
    if not STATO_BUON_SENSO:
        return None
    try:
        with open(STATO_BUON_SENSO, encoding="utf-8") as f:
            d = json.load(f)
        if d.get("sessione") == sessione and time.time() - d.get("ts", 0) < 6 * 3600:
            return d.get("frasi") or []
    except Exception:
        pass
    return None


def registra_buon_senso(testo, data):
    """Ricorda le frasi dell'ultimo messaggio consegnato (per il controllo 5: ripetizioni)."""
    lib = _filtro_lib()
    if lib is None or not STATO_BUON_SENSO:
        return
    if not (isinstance(data.get("last_assistant_message"), str) and data["last_assistant_message"].strip()):
        return
    try:
        with open(STATO_BUON_SENSO, "w", encoding="utf-8") as f:
            json.dump({"sessione": data.get("session_id"), "ts": time.time(),
                       "frasi": lib.frasi_per_memoria(senza_citazioni(senza_codice_in_linea(senza_riquadri(testo))))},
                      f, ensure_ascii=False)
    except Exception:
        pass


def controllo_buon_senso(testo, data):
    """Filtro di buon senso: lista dei motivi (una riga ciascuno, con il perché e che cosa togliere)."""
    lib = _filtro_lib()
    if lib is None:
        return []
    if not (isinstance(data.get("last_assistant_message"), str) and data["last_assistant_message"].strip()):
        return []   # turno senza testo nuovo (notifica): il testo letto dalla trascrizione è già stato consegnato, non si rifiltra
    t = senza_citazioni(senza_codice_in_linea(senza_riquadri(testo)))
    oggi = datetime.datetime.now(TZ_ROMA).date()
    try:
        docente = testo_ultimo_docente(data.get("transcript_path") or "")
    except Exception:
        docente = None   # trascrizione illeggibile: il controllo 7 non si esegue, gli altri sì
    return lib.esegui(t, testo, oggi=oggi, ris=RIS, precedente=_stato_buon_senso(data.get("session_id")), docente=docente)



def controllo_regole_messaggio(testo, data):
    """30/11/2026 (ordine del docente via «Utilizzo Claude»): 4 regole sui messaggi (lunghezza oltre 5 righe, sigle non spiegate,
    🔴 senza azione, «errore»/«discrepanza» senza file e riga). Libreria regole_messaggio.py; soglie e glossario nel riservato."""
    if not (isinstance(data.get("last_assistant_message"), str) and data["last_assistant_message"].strip()):
        return []   # turno senza testo nuovo: non si rifiltra
    try:
        spec = importlib.util.spec_from_file_location(
            "regole_messaggio", os.path.join(os.path.dirname(os.path.abspath(__file__)), "regole_messaggio.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        try:
            docente = testo_ultimo_docente(data.get("transcript_path") or "")
        except Exception:
            docente = None
        return [motivo for _, motivo in m.valuta(testo, RIS, docente)]
    except Exception:
        return []


def _kit_chiusura_valida(testo, data):
    """True solo se `testo` è la chiusura di un kit Classroom completo (03nonies). Mai eccezioni."""
    try:
        nv = [r for r in testo.splitlines() if r.strip()]
        # chiusura: prima riga 🟦 (chiude il file), poi note senza altro blu/verde, ultima riga 🟥 unica
        if len(nv) < 2 or not _riga_di("🟦", nv[0]) or not _riga_di("🟥", nv[-1]):
            return False
        if sum(1 for r in nv if _riga_di("🟦", r)) != 1 or sum(1 for r in nv if _riga_di("🟥", r)) != 1 \
                or any(_riga_di("🟩", r) for r in nv):
            return False
        tr = data.get("transcript_path")
        if not tr or not os.path.exists(tr):
            return False
        ev, _ = eventi_ultimo_turno(tr)
        ev = _allinea_finale(ev, testo)
        if len(ev) < 3 or ev[-1][0] != "text" or ev[-2][0] != "tool" or ev[-2][1] != "SendUserFile" or ev[-3][0] != "text":
            return False
        ap = [r for r in ev[-3][1].splitlines() if r.strip()]
        if len(ap) < 6 or not _riga_di("🟥", ap[0]) or sum(1 for r in ap if _riga_di("🟥", r)) != 1:
            return False
        if sum(1 for r in ap if _riga_di("🟦", r)) != 1 or not _riga_di("🟦", ap[-2]) \
                or not re.match(r"^[\s*_>#\-]*📄", ap[-1]):
            return False
        corpo = "\n".join(ap[1:-2])
        return "TITOLO" in corpo and "OGGETTO" in corpo and corpo.count("```") >= 4
    except Exception:
        return False


def controllo_regole_py(testo, data):
    """01/12/2026 (ordine del docente): chiama strumenti/controllo_regole.py sul testo dell'ultima risposta, SOLO per i messaggi
    diretti al docente (stessa logica di controllo_regole_messaggio: niente agent_id, che main() già scarta, e un messaggio nuovo
    in last_assistant_message). Ritorna ([motivi che bloccano], [avvisi]).
    BLOCCA solo: (1) «Nome I.» / «iniziale del cognome» usati come codice di accesso o identificativo dell'allievo (R1.4, ordine
    1/12/2026); (2) cornice rossa o verde rotta (cornice blu: solo avviso, perché il testo prima e dopo un SendUserFile ha una sola
    riga blu per messaggio). Tutto il resto (ACRONIMO, LINK, MAX-RIGHE, PROVA, ROSSO, UN-FILE, NOTA-INTERNA, POST-ESISTENTE,
    COGNOME COGNOME-Nome) è un AVVISO, mai un blocco. Le cornici si controllano solo se il messaggio ne ha almeno una (i messaggi
    senza cornice li tratta già R-F). Cognomi veri mascherati dallo strumento. Qualunque errore interno: ([], [])."""
    if not (isinstance(data.get("last_assistant_message"), str) and data["last_assistant_message"].strip()):
        return [], []
    try:
        spec = importlib.util.spec_from_file_location(
            "controllo_regole", os.path.join(PUB, "strumenti", "controllo_regole.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        registro = m.carica_registro()[0]
        viol = m.check_messaggio("messaggio", testo, registro, "messaggio")
    except Exception:
        return [], []
    righe = testo.splitlines()
    ha_cornice = re.search(r"[🟩🟦🟥]{3}", testo) is not None
    blocchi, avvisi = [], []
    # Chiusura di un kit Classroom (GUIDA-MESSAGGI 03nonies, Nicola 1/12 ~11:35): schema intero 🟥 / titolo e oggetto in riquadri /
    # 🟦 / «📄 NOME ⬇️» / FILE / 🟦 / note / 🟥. SendUserFile spezza il messaggio: qui si guarda il messaggio di chiusura E il testo
    # di apertura dello stesso turno (subito prima del file, letto dalla trascrizione). LIMITAZIONE dichiarata: se la trascrizione
    # non si legge o l'apertura non è subito prima del file, l'eccezione NON scatta e il controllo resta rigido (rosso).
    chiusura_kit = _kit_chiusura_valida(testo, data)
    for v in viol:
        if chiusura_kit and v["tipo"] == "CORNICE" and v["regola"] in ("rosso", "blu") and (
                v["estratto"].startswith("cornice rossa non chiusa") or v["estratto"].startswith("riga 🟦 senza la riga")):
            continue
        n = v["riga"] if isinstance(v["riga"], int) else 0
        riga = righe[n - 1] if 0 < n <= len(righe) else ""
        etichetta = "controllo_regole.py [%s] riga %s: %s" % (v["tipo"], v["riga"], v["estratto"])
        if v["tipo"] == "COGNOME" and v["regola"] == "cognome":
            codice = any(rx.search(riga) for rx in m.RX_ID[:3]) or (
                (m.RX_NOME_I.search(riga) or m.RX_ESEMPIO_NI.search(riga))
                and re.search(r"codice|accesso|identific|placeholder|input|scrivi|inserisci|digita|entra", riga, re.I))
            (blocchi if codice else avvisi).append(
                etichetta + " (R1.4: l'identificativo dell'allievo è il COGNOME, mai «Nome I.»)")
        elif v["tipo"] == "CORNICE" and ha_cornice and v["regola"] in ("rosso", "verde"):
            blocchi.append(etichetta + " (cornice rotta: GUIDA-MESSAGGI-AL-DOCENTE.md)")
        else:
            avvisi.append(etichetta)
    return blocchi, avvisi


def _vivo(nome):
    """Battito (24/11/2026, errore #392): una riga in /tmp/corso-hook-vivi.log a ogni partenza del hook (ora, hook, cwd,
    CLAUDE_PROJECT_DIR). Serve a PROVARE che i controlli girano davvero in questa chat. Mai un errore."""
    try:
        import datetime as _d
        p = "/tmp/corso-hook-vivi.log"
        if os.path.exists(p) and os.path.getsize(p) > 200000:
            os.remove(p)
        with open(p, "a", encoding="utf-8") as f:
            f.write("%s %s cwd=%s CPD=%s\n" % (_d.datetime.now().strftime("%d/%m %H:%M:%S"), nome, os.getcwd(),
                                               os.environ.get("CLAUDE_PROJECT_DIR", "")))
    except Exception:
        pass

def main():
    raw = sys.stdin.read()
    _vivo('Stop:controllo-messaggio')
    data = json.loads(raw)
    if data.get("agent_id"):
        return
    testo = data.get("last_assistant_message")
    if not isinstance(testo, str) or not testo.strip():
        testo = ultimo_testo_assistente(data.get("transcript_path") or "")
    if data.get("stop_hook_active"):
        if testo.strip():
            registra_buon_senso(testo, data)   # il messaggio riscritto è quello che il docente legge
        return
    if not testo.strip():
        return
    motivi = []
    for controllo in (controllo_bloccanti, controllo_copia_incolla, controllo_pronto_senza_verifica,
                      controllo_link, controllo_dato_vecchio, lambda t: controllo_ora_ordinale(t, data),
                      lambda t: controllo_formato(t, data),
                      lambda t: controllo_pacchetto_pubb(t, data), lambda t: controllo_file_predefinito(t, data),
                      controllo_cruscotto_oggi, controllo_valori_in_un_riquadro):
        try:
            m = controllo(testo)
        except Exception:
            m = None
        if m:
            motivi.append(m)
    try:
        motivi.extend(controllo_buon_senso(testo, data))
    except Exception:
        pass
    try:
        motivi.extend(controllo_regole_messaggio(testo, data))
    except Exception:
        pass
    avviso = None
    try:
        blocchi_r, avvisi_r = controlli_rimessi(testo, data)
        motivi.extend(blocchi_r)
        if avvisi_r:
            avviso = "\n".join(avvisi_r)
    except Exception:
        pass
    try:
        bl_c, av_c = controllo_regole_py(testo, data)
        motivi.extend(bl_c)
        if av_c:
            ac = "Avviso (non blocca, controllo_regole.py): " + " | ".join(av_c[:6])
            avviso = (avviso + "\n" + ac) if avviso else ac
    except Exception:
        pass
    # 09/12/2026 (v2.14): il nome accanto al cognome non si avvisa più
    try:
        lungo = avviso_lunghezza(testo)
        if lungo:
            avviso = (avviso + "\n" + lungo) if avviso else lungo
    except Exception:
        pass
    try:
        npm = avviso_non_posso_moduli(testo)
        if npm:
            avviso = (avviso + "\n" + npm) if avviso else npm
    except Exception:
        pass
    try:
        ndv = avviso_didaweb_f12(testo)
        if ndv:
            avviso = (avviso + "\n" + ndv) if avviso else ndv
    except Exception:
        pass
    try:
        nf = avviso_codice_non_in_fondo(testo)
        if nf:
            avviso = (avviso + "\n" + nf) if avviso else nf
    except Exception:
        pass
    if not motivi:
        registra_buon_senso(testo, data)
    if avviso and not motivi:
        sys.stdout.write(json.dumps({"systemMessage": avviso}, ensure_ascii=False))
        return
    if motivi:
        reason = ("CONTROLLO AUTOMATICO DEL MESSAGGIO (hook controllo-messaggio.py): "
                  "riscrivi la risposta al docente correggendo questi punti.\n"
                  + "\n".join("%d. %s" % (i + 1, m) for i, m in enumerate(motivi))
                  + (("\nAvvisi (non bloccano, ma vanno sistemati nella stessa riscrittura): " + avviso.replace("\n", " | ")) if avviso else ""))
        sys.stdout.write(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
