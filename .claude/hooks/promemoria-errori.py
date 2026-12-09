#!/usr/bin/env python3
"""Hook UserPromptSubmit: a ogni messaggio del docente aggiunge come contesto
per Claude il promemoria breve .claude/promemoria-errori.md (errori che si
ripetono di più, dal REGISTRO-ERRORI-CLAUDE.md).

Robusto: se qualcosa va storto esce 0 senza output (la sessione non si rompe).
"""
import glob
import json
import os
import re
import sys
import tempfile
from datetime import datetime
from zoneinfo import ZoneInfo

# v1.3 (18/11/2026 sera): al primo messaggio umano del giorno si ordina anche di seguire, PRIMA di rispondere nel merito,
# report/PROCEDURA-MATTINA-<ultima versione>.md del riservato (percorso completo, versione più alta trovata sul disco;
# CORSO_RISERVATO sposta la cartella per le prove). Nessuna scrittura, nessun trigger.
# v1.9 (19/11/2026 sera): punta a INFO-PIU-USATE-v1.8.md (sezione 16, errori #378-#383).
# v1.10 (20/11/2026): punta a INFO-PIU-USATE-v1.10.md (sezione 17, TASK APERTI: si legge ogni mattina dopo le cose da fare).
# v1.16 (20/11/2026): punta a INFO-PIU-USATE-v1.16.md (sezione 19 punti 6-8: PDF predefinito, formato PUBB e kit, testi dei post coerenti; #386-#388).
# v1.15 (20/11/2026): punta a INFO-PIU-USATE-v1.15.md (sezione 19 punto 5: 1INF, PDF ragazzi al massimo 10 pagine, #385).
# v1.14 (20/11/2026): punta a INFO-PIU-USATE-v1.14.md (sezione 19 punto 4: simulare un ragazzo prima di consegnare un esercizio, #384).
# v1.13 (20/11/2026): punta a INFO-PIU-USATE-v1.13.md (sezione 19: PDF per il docente, corpo almeno 11 pt, una immagine per pagina).
# v1.12 (20/11/2026): punta a INFO-PIU-USATE-v1.12.md (sezione 18 aggiornata: niente PARZIALE, voci divise a/b, «segna --parte»).
# v1.11 (20/11/2026): punta a INFO-PIU-USATE-v1.11.md (sezione 18, traccia degli argomenti degli Allegati A: «segna» quando il docente dice di aver fatto un argomento).
# v1.8 (19/11/2026): punta a INFO-PIU-USATE-v1.7.md (sezione 15, il kit comprende anche il PDF lavagna).
# v1.6 (19/11/2026): punta a INFO-PIU-USATE-v1.5.md (sezione 11, ora della nota). v1.7 (19/11/2026): punta a INFO-PIU-USATE-v1.6.md (quiz in autonomia, bobina).
# v1.5 (19/11/2026): punta a INFO-PIU-USATE-v1.4.md (sezione 11, 5 dati per ora).
# v1.4 (19/11/2026): punta a INFO-PIU-USATE-v1.3.md (sezione «Prima di consegnare un kit», errore #376).
# v1.3 (19/11/2026): punta a INFO-PIU-USATE-v1.3.md (voce «Come si crea un quiz», errore #375).
# v1.2 (18/11/2026): il segnale «primo messaggio del giorno» lo consuma solo un messaggio UMANO (non i prompt di
# trigger/routine, es. la notte delle 00:09); i file BOZZA sono esclusi; percorso completo di didaweb-auto.js.
# v1.1 (18/11/2026): aggiunte INFO-PIU-USATE e COSE-DA-FARE del giorno (audit del meccanismo sera/mattino).
# Rilettura del mattino (errore #350, 17/11/2026): al primo messaggio di ogni giornata si chiede di rileggere
# i documenti prima di lavorare. Stato: un file per giorno nella cartella temporanea (CORSO_STATO_RILETTURA="" la spegne).
RILETTURA = (
    "RILETTURA DEL MATTINO (primo messaggio di oggi, %s; regola del docente, errore #350): prima di fare QUALSIASI "
    "cosa rileggi per intero: CLAUDE.md, GUIDA-MESSAGGI-AL-DOCENTE.md, CHECKLIST-LEZIONE.md e la guida dei segnalibri "
    "DIDAweb (docs/docenti/02-didaweb-i-segnalibri-che-scrivono-i-voti.html, con /home/user/corso-informatica-riservato/strumenti/didaweb-auto.js). Le "
    "modalità già decise dal docente (per esempio i voti DIDAweb col segnalibro «Voti DIDAweb AUTO» e il pacchetto; "
    "il codice da copiare in UN riquadro da solo in FONDO, R4 3ter) NON si cambiano: se un metodo esiste già, si usa "
    "quello. PRIMA di dare passi al docente leggi anche /home/user/corso-informatica-riservato/report/INFO-PIU-USATE-v1.16.md "
    "(o l'ultima versione presente in report/) e, se esiste, il file delle cose da fare di oggi: il più recente tra "
    "/home/user/corso-informatica-riservato/report/*/COSE-DA-FARE-<GG-MM di oggi>*.md, ESCLUSI i file con BOZZA nel nome, versione più alta (-vN.N; senza versione = v1.0) o, a parità, la più recente per data (lo scrive la sera prima il "
    "controllore di fine giornata; se manca, dillo nella riga). Poi dici in una riga di averle rilette e quante cose "
    "bloccanti ci sono oggi."
)


RISERVATO = "/home/user/corso-informatica-riservato"

PROCEDURA = (
    " PROCEDURA DEL MATTINO (v1.3): PRIMA di rispondere nel merito esegui, passo per passo (A rilettura, B ultimi 3 giorni, "
    "C orario di oggi, D file PROPOSTE-CLASSROOM, E una sola schermata al docente), la procedura scritta in %s. "
    "Usi solo Read, Grep e Write; non pubblichi nulla (R2) e non sviluppi finché il docente non sceglie."
)
PROCEDURA_MANCA = (
    " PROCEDURA DEL MATTINO: il file report/PROCEDURA-MATTINA-v*.md non si trova in %s/report/: dillo in una riga "
    "e rileggi i documenti come sopra."
)


def ultima_procedura(base=None):
    """Percorso completo dell'ultima versione di report/PROCEDURA-MATTINA-vN.N.md (versione più alta), o None."""
    base = base if base is not None else (os.environ.get("CORSO_RISERVATO") or RISERVATO)
    migliore = None
    for f in glob.glob(os.path.join(base, "report", "PROCEDURA-MATTINA-v*.md")):
        m = re.search(r"-v(\d+)\.(\d+)\.md$", f)
        if m:
            v = (int(m.group(1)), int(m.group(2)))
            if migliore is None or v > migliore[0]:
                migliore = (v, f)
    return migliore[1] if migliore else None


def frase_procedura():
    p = ultima_procedura()
    if p:
        return PROCEDURA % p
    return PROCEDURA_MANCA % (os.environ.get("CORSO_RISERVATO") or RISERVATO)


# Segni dei prompt NON umani (trigger, routine, notifiche, sub-agenti), visti nelle bobine reali del 18/11:
# il trigger arriva come «<task-notification> ... scheduled trigger ... ReadNotifications».
SEGNI_AUTOMATICI = (
    "<task-notification", "queued-remote-notifications", "scheduled trigger", "fired by routine",
    "<wake", "<child-session-event", "<webhook-payload", "<event source=",
)
PREFISSI_AUTOMATICI = (
    "promemoria", "controllo di fine giornata", "preparazione notturna",
)


def messaggio_automatico(prompt):
    """True se il prompt viene da un trigger/routine e non dal docente."""
    if not isinstance(prompt, str):
        return False
    p = prompt.strip().lower()
    if p.startswith(PREFISSI_AUTOMATICI):
        return True
    return any(x in p[:2000] for x in SEGNI_AUTOMATICI)


def prima_volta_oggi():
    stato = os.environ.get("CORSO_STATO_RILETTURA")
    if stato == "":
        return None
    oggi = datetime.now(ZoneInfo("Europe/Rome")).strftime("%Y-%m-%d")
    path = stato or os.path.join(tempfile.gettempdir(), "corso-rilettura-mattino.txt")
    try:
        with open(path, encoding="utf-8") as f:
            if f.read().strip() == oggi:
                return None
    except Exception:
        pass
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(oggi)
    except Exception:
        return None
    return oggi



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

# v1.17 (09/12/2026, errore di causa: il promemoria era un riassunto scritto a mano, fermo a CLAUDE.md v2.11 e con
# R2 «PUBB n» già abolita; la 02bis mancava del tutto). Ora a OGNI messaggio il hook legge CLAUDE.md dal disco e
# iniettare il testo vero dei capitoli 02 e 02bis, con versione e impronta: il riassunto non può più restare indietro.
def regole_vive(base):
    import hashlib
    cand = [os.path.join(base, "CLAUDE.md"),
            os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "CLAUDE.md")]
    for p in cand:
        try:
            t = open(p, encoding="utf-8").read()
        except Exception:
            continue
        m = re.search(r"\*\*Versione (\d+\.\d+)\*\*", t)
        a = t.find("## 02 Le regole")
        b = t.find("## 03 ")
        if a < 0 or b < 0 or b < a:
            continue
        corpo = t[a:b].strip()
        return ("REGOLE LETTE ADESSO DAL DISCO (CLAUDE.md v%s, impronta %s, %d caratteri): sono il testo vero, valgono "
                "loro e non i riassunti; se una tua risposta le contraddice, è sbagliata. Prima di rispondere controlla "
                "le regole che toccano questa risposta.\n\n%s") % (
            m.group(1) if m else "?", hashlib.sha1(t.encode()).hexdigest()[:8], len(corpo), corpo)
    return ("ATTENZIONE: il hook NON ha potuto leggere CLAUDE.md (capitoli 02 e 02bis): rileggilo tu per intero con Read "
            "prima di rispondere e dillo al docente in una riga.")


# v1.18 (09/12/2026, ordine del docente: «guarda le cose che hai sbagliato più volte e parti da quelle»): a ogni messaggio
# il hook calcola dal REGISTRO-ERRORI le famiglie di errori che si ripetono di più e le mette davanti a Claude.
def errori_ricorrenti(base):
    import subprocess
    script = os.path.join(base, "strumenti", "conta_errori_famiglie.py")
    if not os.path.exists(script):
        return ""
    try:
        out = subprocess.run([sys.executable, script], capture_output=True, text=True, timeout=6, cwd=base).stdout
    except Exception:
        return ""
    fam = []
    for r in out.splitlines():
        m = re.match(r"^(\w)\s+(\d+)\s+ultimo #(\d+) \((\d+/\d+/\d+).*?dal 18/11:\s+(\d+)\s+(.*)$", r)
        if m:
            fam.append((int(m.group(5)), int(m.group(2)), m.group(1), m.group(4), m.group(6).strip()))
    if not fam:
        return ""
    rec = sorted(fam, reverse=True)[:5]
    tot = sorted(fam, key=lambda x: -x[1])[:3]
    righe = ["GLI ERRORI CHE RIPETI DI PIÙ (calcolati adesso da REGISTRO-ERRORI-CLAUDE.md; il docente ha ordinato di partire da questi):"]
    righe.append("Più frequenti dal 18/11: " + "; ".join("%s «%s» %d volte" % (f[2], f[4], f[0]) for f in rec))
    righe.append("Più frequenti in tutto: " + "; ".join("%s «%s» %d volte" % (f[2], f[4], f[1]) for f in tot))
    righe.append("Prima di scrivere la risposta chiediti: sto cercando nei file prima di chiedere? sto presumendo qualcosa che il docente non ha detto? "
                 "ho la prova di ogni «fatto»? il formato (cornice, riquadro, 5 righe, sigle spiegate) è giusto? Se manca la prova: scrivi «non provato».")
    return "\n".join(righe)


def main():
    _vivo('UserPromptSubmit:promemoria-errori')
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        data = {}
    base = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ""
    candidati = [
        os.path.join(base, ".claude", "promemoria-errori.md"),
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "promemoria-errori.md"),
    ]
    testo = ""
    for p in candidati:
        try:
            with open(p, encoding="utf-8") as f:
                testo = f.read().strip()
            if testo:
                break
        except Exception:
            continue
    try:
        oggi = None if messaggio_automatico(data.get("prompt")) else prima_volta_oggi()
        if oggi:
            testo = (RILETTURA % oggi) + frase_procedura() + "\n\n" + testo
    except Exception:
        pass
    try:
        testo = regole_vive(base) + "\n\n" + errori_ricorrenti(base) + "\n\n" + testo
    except Exception:
        pass
    if not testo.strip():
        return
    out = {
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": testo,
        }
    }
    sys.stdout.write(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
