#!/usr/bin/env python3
"""Prove del controllo (ff) «formato kit e documenti» di controllo-messaggio.py (12/11/2026).

Uso: python3 /home/user/corso-informatica/.claude/hooks/prove/prova_formato_kit.py
Stampa «N/N» (casi giusti / casi totali) e le righe dei casi sbagliati.
Usa trascrizioni finte in una cartella temporanea: non tocca i repository veri né la memoria vera del controllo.
Regole provate (GUIDA-MESSAGGI 03sexies-03octies): R-A cornice blu intorno a SendUserFile, R-B un solo PDF con i kit
rossi, R-C kit in turno pulito, R-D kit Classroom (rosso in testa, TITOLO e OGGETTO in riquadri, rosso in fondo),
R-E frase vietata nell'oggetto, R-F cornice verde nei messaggi che non sono kit.

02/12/2026 (decisione scritta di Nicola: «teniamo solo la verde ... tutto il resto andrà su una pagina HTML dedicata»):
i kit colorati 🟥/🟦 sono SOSPESI (cm.KIT_COLORATI_SOSPESI = True). I casi sul formato kit (R-A, A2, R-B, R-C, R-D, schema 1/12)
ora si aspettano NESSUN errore; i casi su R-E e R-F, sui cognomi e sul resto sono rimasti identici. Alcuni casi con
vecchio(...) provano che con il flag False il vecchio comportamento è ancora intero (si può riattivare).
"""
import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = tempfile.mkdtemp()
os.environ["CORSO_STATO_FORMATO"] = ""
os.environ["CORSO_STATO_BUON_SENSO"] = ""   # il filtro di buon senso (#390) non ricorda i messaggi finti delle prove
spec = importlib.util.spec_from_file_location("cm", os.path.join(H, "controllo-messaggio.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
tr = T + "/tr.jsonl"
casi = []
BLU, ROSSO, VERDE = "🟦" * 14, "🟥" * 14, "🟩" * 14
PDF = "/home/user/corso-informatica-riservato/report/x/20261112_Dispensa-1INF-Ora6_v1.2.pdf"


def caso(nome, ottenuto, atteso):
    casi.append((nome, ottenuto, atteso))


def vecchio(f):
    """Esegue f() con i kit colorati di nuovo attivi (flag False), poi rimette il flag com'era."""
    prec = cm.KIT_COLORATI_SOSPESI
    cm.KIT_COLORATI_SOSPESI = False
    try:
        return f()
    finally:
        cm.KIT_COLORATI_SOSPESI = prec


def T_(t):
    return ("T", t)


def SUF(f=PDF, forma="files"):
    return ("U", "SendUserFile", {"files": [f]} if forma == "files" else
            {"files": [{"path": f}]} if forma == "oggetti" else {"file_path": f})


def BASH():
    return ("U", "Bash", {"command": "ls"})


_n = [0]


def trascrizione(turni, extra=None):
    """turni = [(testo docente, [blocchi])]. Un blocco per riga, come nella trascrizione vera."""
    righe = []
    for docente, blocchi in turni:
        _n[0] += 1
        righe.append({"type": "user", "uuid": "u%d" % _n[0], "origin": {"kind": "human"}, "message": {"content": docente}})
        for b in blocchi:
            _n[0] += 1
            if b[0] == "T":
                righe.append({"type": "assistant", "uuid": "a%d" % _n[0], "message": {"content": [{"type": "text", "text": b[1]}]}})
            elif b[0] == "N":  # notifica automatica di un agente (non è il docente)
                righe.append({"type": "user", "uuid": "n%d" % _n[0], "origin": {"kind": "task-notification"},
                              "message": {"content": "<task-notification>fatto</task-notification>"}})
            else:
                righe.append({"type": "assistant", "uuid": "a%d" % _n[0], "message": {"content": [
                    {"type": "thinking", "thinking": "..."}]}})
                righe.append({"type": "assistant", "uuid": "b%d" % _n[0], "message": {"content": [
                    {"type": "tool_use", "id": "t%d" % _n[0], "name": b[1], "input": b[2]}]}})
                righe.append({"type": "user", "uuid": "r%d" % _n[0], "message": {"content": [
                    {"type": "tool_result", "tool_use_id": "t%d" % _n[0], "content": "ok"}]}})
    for r in (extra or []):
        righe.append(r)
    with open(tr, "w", encoding="utf-8") as f:
        for r in righe:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def codici(blocchi, docente="dammi il kit", prima=None):
    """Codici di errore del controllo sull'ultimo turno; il messaggio finale è l'ultimo blocco di testo."""
    trascrizione((prima or []) + [(docente, blocchi)])
    finale = [b[1] for b in blocchi if b[0] == "T"]
    eventi, _ = cm.eventi_ultimo_turno(tr)
    return [e[0] for e in cm.analizza_formato(eventi[:-1] if finale and eventi and eventi[-1][0] == "text" else eventi,
                                               finale[-1] if finale else "")]


# ---- testi modello (formato 03sexies)
CLASSROOM = ROSSO + "\n**TITOLO**\n```\nG Ora 6: Ripasso della classe\n```\n**OGGETTO**\n```\nBuongiorno. Seguirà il quiz.\n```\n" + BLU + "\n📄 **DISPENSA ALLIEVI ORA 6** ⬇️"
QUIZ = ROSSO + "\n**LINK DEL QUIZ** (account PIAMARTA)\n```\nhttps://docs.google.com/forms/d/x/viewform\n```\n" + BLU + "\n📄 **PDF RISPOSTE ORA 6** ⬇️"
CHIUSURA = BLU + "\n\n" + ROSSO + "\n"
LUNGO = "**Ho letto i dati.** Il quiz dell'ora 1 è stato consegnato da 17 presenti su 19.\nMancano due allievi."

# ================= casi GIUSTI
caso("giusto: kit Classroom (rosso, 🟦+📄, file, 🟦+🟥)", codici([T_(CLASSROOM), SUF(), T_(CHIUSURA)]), [])
caso("giusto: kit quiz con link in riquadro", codici([T_(QUIZ), SUF(), T_(CHIUSURA)]), [])
caso("giusto: documento fuori dai kit (🟦+📄, file, 🟦)", codici([T_("Ecco la dispensa frontale.\n" + BLU + "\n📄 DISPENSA FRONTALE ⬇️"), SUF(), T_(BLU)]), [])
caso("giusto: file con file_path invece di files", codici([T_("Ecco.\n" + BLU + "\n📄 DOC ⬇️"), SUF(forma="path"), T_(BLU)]), [])
caso("giusto: messaggio in cornice verde", codici([T_(VERDE + "\n\n" + LUNGO + "\n\n" + VERDE)]), [])
caso("giusto: immagine .png senza cornice non conta", codici([T_("Ecco lo schermo."), SUF("/tmp/x/schermo.png"), T_(VERDE + "\n" + LUNGO + "\n" + VERDE)]), [])
caso("giusto: strumenti prima di un messaggio che non è un kit", codici([BASH(), T_(VERDE + "\n" + LUNGO + "\n" + VERDE)]), [])
caso("giusto: due documenti non rossi, ognuno con la sua cornice", codici([
    T_("Primo.\n" + BLU + "\n📄 A ⬇️"), SUF("/x/a.pdf"), T_(BLU + "\n" + VERDE + "\nSecondo.\n" + VERDE + "\n" + BLU + "\n📄 B ⬇️"), SUF("/x/b.pdf"), T_(BLU)]), [])
caso("giusto: risposta breve senza cornice", codici([T_("Annotato.")]), [])
caso("giusto: risposta che comincia con 🔴", codici([T_("🔴 **Serve da te (2 cose):**\n1. Firma.\n2. Un PC rotto, il 7.")]), [])
caso("giusto: risposta di una riga lunga", codici([T_("Fatto, il quiz è nel foglio Fabbrica alla riga 12 e il PDF delle risposte è già nel riservato.")]), [])
caso("giusto: risposta con riga 🟦 in testa", codici([T_(BLU + "\n" + LUNGO)]), [])
caso("giusto: turno vecchio sporco non conta (si parte dall'ultimo messaggio del docente)", codici(
    [T_(CLASSROOM), SUF(), T_(CHIUSURA)], prima=[("prima", [BASH(), BASH(), T_(ROSSO + "\n**TITOLO** x\n**OGGETTO** y")])]), [])

# ================= R-A: documento senza cornice blu
caso("R-A: file preceduto da uno strumento e non da testo", codici([BASH(), SUF(), T_(BLU)]), [])
caso("R-A: testo prima senza 🟦 e 📄", codici([T_("Ecco il PDF."), SUF(), T_(BLU)]), [])
caso("R-A: manca la riga 📄 (solo 🟦)", codici([T_("Ecco.\n" + BLU), SUF(), T_(BLU)]), [])
caso("R-A: testo dopo il file senza 🟦", codici([T_("Ecco.\n" + BLU + "\n📄 DOC ⬇️"), SUF(), T_(VERDE + "\n" + LUNGO + "\n" + VERDE)]), [])
caso("R-A: documento .docx in forma di oggetto", codici([T_("Ecco."), SUF("/x/relazione.docx", "oggetti"), T_(BLU)]), [])
caso("R-A: .xlsx e .csv e .zip contano", [codici([T_("Ecco."), SUF(f), T_(BLU)]) for f in ("/x/a.xlsx", "/x/a.csv", "/x/a.zip")], [[]] * 3)
caso("R-A: nessun testo dopo il file", [e[0] for e in cm.analizza_formato(
    [("text", "Ecco.\n" + BLU + "\n📄 DOC ⬇️", "a"), ("tool", "SendUserFile", {"files": [PDF]}, "t")], "")], [])
caso("R-A: strumento tra file e testo dopo", codici([T_("Ecco.\n" + BLU + "\n📄 DOC ⬇️"), SUF(), BASH(), T_(BLU)]), [])

# --- #392 (24/11/2026): i due casi veri della chat b09df496 (PDF ERRORI-RISOLTI-E-DA-ALZARE fuori dalle righe blu)
caso("R-A #392 caso 1: turno aperto da una notifica, verde, file, poi 🟦 in testa e in fondo senza 📄", codici(
    [T_(VERDE + "\nSì, ti faccio il riassunto.\n" + VERDE), ("N",), SUF(), T_(BLU + "\nTi ho mandato il riepilogo.\n" + BLU)]), [])
caso("R-A #392 caso 2: solo 🟦 prima (niente 📄), file, didascalia e 🟦 dopo", codici(
    [T_(BLU), SUF(), T_("Ti ho rimandato il PDF.\n" + BLU)]), [])
caso("R-A #392 caso 2b: 🟦, file, 🟦 dopo ma nessuna riga 📄 prima", codici([T_(BLU), SUF(), T_(BLU + "\nTi ho rimandato il PDF.\n" + BLU)]), [])
caso("R-A #392: formato giusto con didascalia in cornice verde dopo la riga blu", codici(
    [T_("Il riepilogo di 1 pagina.\n" + BLU + "\n📄 ERRORI RISOLTI E DA ALZARE ⬇️"), SUF(), T_(BLU + "\n" + VERDE + "\nHo mandato il PDF.\n" + VERDE)]), [])
caso("R-A #392 (vecchio modo, flag False): il blocco dice COME rimandare con i 3 passi", ("COME RIMANDARE" in (vecchio(lambda: cm.analizza_formato(
    [("text", "x", "a"), ("tool", "SendUserFile", {"files": [PDF]}, "t")], "")) or [("A", "", "")])[0][2]), True)
caso("R-A #392: processo vero, il caso 2 NON dice più COME RIMANDARE (kit colorati sospesi)", (lambda r: r.returncode == 0 and "COME RIMANDARE" not in r.stdout)(
    (trascrizione([("sì", [T_(BLU), SUF(), T_("Ti ho rimandato il PDF.\n" + BLU)])]),
     subprocess.run([sys.executable, os.path.join(H, "controllo-messaggio.py")], capture_output=True, text=True,
                    env=dict(os.environ, CORSO_STATO_FORMATO="", CORSO_STATO_BUON_SENSO=""),
                    input=json.dumps({"last_assistant_message": "Ti ho rimandato il PDF.\n" + BLU, "transcript_path": tr})))[1]), True)
caso("hook vivo #392: il battito scrive una riga in /tmp/corso-hook-vivi.log", (lambda: (cm._vivo("prova"), "prova cwd=" in open("/tmp/corso-hook-vivi.log", encoding="utf-8").read())[1])(), True)

# ================= R-B: due PDF con i kit
caso("R-B: due SendUserFile PDF con righe rosse", codici([
    T_(QUIZ), SUF("/x/a.pdf"), T_(BLU + "\n" + ROSSO + "\n**LINK**\n```\nhttps://x.it\n```\n" + BLU + "\n📄 PDF 2 ⬇️"), SUF("/x/b.pdf"), T_(CHIUSURA)]), [])
caso("R-B: due PDF in una sola chiamata con righe rosse", [e[0] for e in cm.analizza_formato(
    [("text", QUIZ, "a"), ("tool", "SendUserFile", {"files": ["/x/a.pdf", "/x/b.pdf"]}, "t"), ("text", CHIUSURA, "b")], CHIUSURA)], [])
caso("R-B: un solo PDF con i kit non scatta", codici([T_(QUIZ), SUF(), T_(CHIUSURA)]), [])

# ================= R-C: kit in turno sporco
caso("R-C: Bash prima del kit Classroom", codici([BASH(), T_(CLASSROOM), SUF(), T_(CHIUSURA)]), [])
caso("R-C: Agent e Read prima del kit quiz", codici([("U", "Agent", {}), ("U", "Read", {}), T_(QUIZ), SUF(), T_(CHIUSURA)]), [])
caso("R-C: una notifica non è il docente, gli strumenti prima contano ancora", codici(
    [BASH(), ("N",), T_(CLASSROOM), SUF(), T_(CHIUSURA)]), [])
caso("R-C: SendUserFile di una dispensa prima del kit non rende sporco", codici(
    [T_("Dispensa.\n" + BLU + "\n📄 DOC ⬇️"), SUF("/x/doc.docx"), T_(BLU + "\n" + ROSSO + "\n**LINK**\n```\nhttps://x.it\n```"), ]), [])

# ================= R-D: kit Classroom
caso("R-D: kit senza riga rossa in testa", codici([T_(VERDE + "\n" + CLASSROOM.split("\n", 1)[1]), SUF(), T_(CHIUSURA)]), [])
caso("R-D: TITOLO e OGGETTO fuori dai riquadri", codici([T_(ROSSO + "\nTITOLO: G Ora 6: Ripasso\nOGGETTO: Seguirà il quiz.\n" + BLU + "\n📄 DOC ⬇️"), SUF(), T_(CHIUSURA)]), [])
caso("R-D: testo dopo la riga rossa finale", codici([T_(CLASSROOM), SUF(), T_(CHIUSURA + "Non provato: il quiz.")]), [])
caso("R-D: chiusura senza riga rossa", codici([T_(CLASSROOM), SUF(), T_(BLU)]), [])
caso("R-D: righe vuote dopo la riga rossa sono tollerate", codici([T_(CLASSROOM), SUF(), T_(CHIUSURA + "\n\n\n")]), [])
caso("R-D: kit senza file, un solo blocco, finale non rosso", codici([T_(ROSSO + "\n**TITOLO**\n```\nG Ora 6: x\n```\n**OGGETTO**\n```\ny\n```\nGrazie.")]), [])

# ---- 02/12/2026: sospensione dei kit colorati. Nuovo modo (flag True) = nessun errore; vecchio modo (flag False) = errori di prima
caso("sospesi 2/12: file senza cornice blu, nessun errore A (resta solo F sul testo)", codici([T_("Ecco il PDF."), SUF(), T_(LUNGO)]), ["F"])
caso("sospesi 2/12: due PDF con righe rosse, nessun errore", codici([T_(QUIZ), SUF("/x/a.pdf"), T_(QUIZ), SUF("/x/b.pdf"), T_(CHIUSURA)]), [])
caso("sospesi 2/12: la cornice verde resta obbligatoria (R-F)", codici([T_(LUNGO)]), ["F"])
caso("vecchio modo (flag False): R-A segnala il documento senza cornice blu", vecchio(lambda: codici([T_("Ecco il PDF."), SUF(), T_(BLU)])), ["A"])
caso("vecchio modo (flag False): R-B segnala due PDF con righe rosse", "B" in vecchio(lambda: codici([T_(QUIZ), SUF("/x/a.pdf"), T_(QUIZ), SUF("/x/b.pdf"), T_(CHIUSURA)])), True)
caso("vecchio modo (flag False): R-C segnala il kit in turno sporco", vecchio(lambda: codici([BASH(), T_(CLASSROOM), SUF(), T_(CHIUSURA)])), ["C"])
caso("vecchio modo (flag False): R-D3 segnala testo dopo la riga rossa", vecchio(lambda: codici([T_(CLASSROOM), SUF(), T_(CHIUSURA + "Non provato: il quiz.")])), ["D3"])

# ================= R-E: frase vietata
caso("R-E: «lo facciamo quando lo dico io» nell'oggetto", codici([T_(CLASSROOM.replace("Seguirà il quiz.", "Il quiz di fine ora lo facciamo quando lo dico io.")), SUF(), T_(CHIUSURA)]), ["E"])
caso("R-E: «Seguirà il quiz.» va bene", codici([T_(CLASSROOM), SUF(), T_(CHIUSURA)]), [])

# ================= R-F: messaggio senza cornice verde
caso("R-F: messaggio lungo senza verde", codici([T_(LUNGO)]), ["F"])
caso("R-F: messaggio lungo con verde sopra e sotto", codici([T_(VERDE + "\n" + LUNGO + "\n" + VERDE)]), [])
caso("R-F: sotto i 60 caratteri", codici([T_("Ok.\nAnnotato, lo faccio.")]), [])
caso("R-F: dopo un file la risposta senza verde e senza 🟦", codici([T_("Ecco.\n" + BLU + "\n📄 DOC ⬇️"), SUF(), T_(BLU + "\n"), T_(LUNGO)]), ["F"])

# ================= il controllo non scatta dove non deve + main
def main_con(dati, env=None):
    sys.stdin = io.StringIO(json.dumps(dati))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        cm.main()
    return out.getvalue()


trascrizione([("dammi", [T_(LUNGO)])])
caso("main: messaggio senza verde blocca e dice cosa fare", ("cornice verde" in main_con({"last_assistant_message": LUNGO, "transcript_path": tr})), True)
caso("main: subagente non controllato", "block" in main_con({"last_assistant_message": LUNGO, "transcript_path": tr, "agent_id": "x"}), False)
caso("main: stop_hook_active non blocca di nuovo", "block" in main_con({"last_assistant_message": LUNGO, "transcript_path": tr, "stop_hook_active": True}), False)
caso("main: notifica senza testo per il docente", "block" in main_con({"last_assistant_message": "", "transcript_path": tr}), False)
trascrizione([("dammi", [BASH(), T_(CLASSROOM), SUF(), T_(CHIUSURA)])])
caso("main: kit in turno sporco NON blocca piu (kit colorati sospesi)", "turno sporco" in main_con({"last_assistant_message": CHIUSURA, "transcript_path": tr}), False)
trascrizione([("dammi", [T_(CLASSROOM), SUF(), T_(CHIUSURA)])])
caso("main: kit giusto non blocca", "block" in main_con({"last_assistant_message": CHIUSURA, "transcript_path": tr}), False)
# 02/12/2026 (ordine Gestore, schema Nicola 1/12 ~11:35): l'eccezione «chiusura kit» di controllo_regole_py vale SOLO per lo schema intero.
def _cornice_rotta(chiusura, blocchi):
    trascrizione([("dammi", blocchi)])
    return "CORNICE" in main_con({"last_assistant_message": chiusura, "transcript_path": tr})
caso("schema 1/12 positivo: kit completo con una nota prima del 🟥 finale non blocca", _cornice_rotta(BLU + "\nNota breve.\n" + ROSSO, [T_(CLASSROOM), SUF(), T_(BLU + "\nNota breve.\n" + ROSSO)]), False)
caso("schema 1/12 NEGATIVO: testo dentro il blu di chiusura resta ROSSO -> ora NON blocca (kit sospesi 2/12)", _cornice_rotta(BLU + "\nTesto tra i blu\n" + BLU + "\n" + ROSSO, [T_(CLASSROOM), SUF(), T_(BLU + "\nTesto tra i blu\n" + BLU + "\n" + ROSSO)]), False)
caso("schema 1/12 NEGATIVO: 🟥 finale senza apertura rossa nel testo prima del file resta ROSSO -> ora NON blocca (kit sospesi 2/12)", _cornice_rotta(CHIUSURA, [T_("Ecco.\n" + BLU + "\n📄 DOC ⬇️"), SUF(), T_(CHIUSURA)]), False)
caso("schema 1/12 NEGATIVO: apertura rossa senza TITOLO e OGGETTO in riquadri resta ROSSO -> ora NON blocca (kit sospesi 2/12)", _cornice_rotta(CHIUSURA, [T_(ROSSO + "\nSolo testo.\n" + BLU + "\n📄 DOC ⬇️"), SUF(), T_(CHIUSURA)]), False)
caso("schema 1/12 NEGATIVO: nessun file mandato prima della chiusura resta ROSSO -> ora NON blocca (kit sospesi 2/12)", _cornice_rotta(CHIUSURA, [T_(CLASSROOM), T_(CHIUSURA)]), False)
caso("schema 1/12 NEGATIVO: trascrizione illeggibile, l'eccezione non scatta (limitazione dichiarata)", "CORNICE" in main_con({"last_assistant_message": CHIUSURA, "transcript_path": T + "/non-esiste.jsonl"}), False)
trascrizione([("dammi", [T_("Ecco.\n" + BLU + "\n📄 DOC ⬇️"), SUF(), T_(BLU)])], extra=[
    {"type": "assistant", "isSidechain": True, "uuid": "s1", "message": {"content": [{"type": "tool_use", "id": "z", "name": "SendUserFile", "input": {"files": ["/x/y.pdf"]}}]}}])
caso("main: il lavoro dei sottoagenti (isSidechain) non conta", "block" in main_con({"last_assistant_message": BLU, "transcript_path": tr}), False)
# il messaggio finale non ancora nella trascrizione: si usa last_assistant_message
trascrizione([("dammi", [T_("Ecco.\n" + BLU + "\n📄 DOC ⬇️"), SUF()])])
caso("main: finale non ancora scritto nella trascrizione, ma giusto", "block" in main_con({"last_assistant_message": BLU, "transcript_path": tr}), False)
caso("main: finale non ancora scritto nella trascrizione, e sbagliato", "block" in main_con({"last_assistant_message": LUNGO, "transcript_path": tr}), True)
caso("main: nessuna trascrizione, messaggio giusto", "block" in main_con({"last_assistant_message": VERDE + "\n" + LUNGO + "\n" + VERDE}), False)
caso("main: trascrizione illeggibile non rompe", "block" in main_con({"last_assistant_message": "Ok.", "transcript_path": T + "/non-esiste.jsonl"}), False)

# memoria: lo stesso errore non si segnala due volte nello stesso turno, un turno nuovo sì
cm.STATO_FORMATO = T + "/stato.json"
trascrizione([("dammi", [BASH(), T_(LUNGO)])])
d = {"transcript_path": tr}
caso("memoria: primo giro segnala", cm.controllo_formato(LUNGO, d) is not None, True)
caso("memoria: secondo giro nello stesso turno tace", cm.controllo_formato(LUNGO, d) is not None, False)
trascrizione([("ancora", [BASH(), T_(LUNGO)])])
caso("memoria: turno nuovo segnala di nuovo", cm.controllo_formato(LUNGO, {"transcript_path": tr}) is not None, True)
cm.STATO_FORMATO = ""

# processo vero: legge lo stdin, scrive il JSON di blocco, esce 0
trascrizione([("dammi", [T_(LUNGO)])])
env = dict(os.environ, CORSO_STATO_FORMATO="")
r = subprocess.run([sys.executable, os.path.join(H, "controllo-messaggio.py")], capture_output=True, text=True, env=env,
                   input=json.dumps({"last_assistant_message": LUNGO, "transcript_path": tr}))
caso("processo: esce 0 e scrive decision block", r.returncode == 0 and '"decision": "block"' in r.stdout, True)

giusti = sum(1 for _, o, a in casi if o == a)
for n, o, a in casi:
    if o != a:
        print("SBAGLIATO:", n, "atteso", a, "ottenuto", o)
print("%d/%d" % (giusti, len(casi)))
