#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prove di regole_messaggio.py v1.0 (30/11/2026, ordine del docente via «Utilizzo Claude»): 4 regole sui messaggi al docente.

1. Casi positivi e negativi automatici per ogni regola (lunghezza, sigle, rosso, citazione), soglia e glossario da cartella riservata finta.
2. 14 messaggi VERI di Claude del 30/11/2026 (bobina del riservato, scelti per ora e inizio del testo): 8 devono scattare con le regole
   giuste, 6 no. Se la bobina manca: «non provato».
3. FALSI ALLARMI: nei messaggi del 20/11 e del 30/11 nessun pacchetto con cornice rossa/blu è bloccato per lunghezza; i messaggi brevi
   senza violazioni (controllo manuale dell'elenco nel punto 2) restano a zero blocchi.
4. L'hook intero (controllo-messaggio.py main) con trascrizione finta: blocca un messaggio lungo, lascia passare uno breve.
Uso: python3 -I /home/user/corso-informatica/.claude/hooks/prove/prova_regole_messaggio.py   (ultima riga «N/N»)
"""
import contextlib, importlib.util, io, json, os, re, sys, tempfile

QUI = os.path.dirname(os.path.abspath(__file__))
HOOKS = os.path.dirname(QUI)
RIS = "/home/user/corso-informatica-riservato"


def carica(nome):
    spec = importlib.util.spec_from_file_location("m_" + re.sub(r"\W", "_", nome), os.path.join(HOOKS, nome))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


rm = carica("regole_messaggio.py")
cm = carica("controllo-messaggio.py")
ok = tot = 0


def verifica(nome, cond):
    global ok, tot
    tot += 1; ok += bool(cond)
    if not cond:
        print("FALLITO:", nome)


T = tempfile.mkdtemp()
os.makedirs(T + "/config")
json.dump({"max_righe_testo": 5}, open(T + "/config/soglie-messaggi.json", "w"))
json.dump({"termini": [
    {"nome": "Fabbrica", "regex": "\\bFabbrica\\b", "glossa": "il programma che crea i post"},
    {"nome": "PUBB", "regex": "\\bPUBB\\b", "glossa": "il comando per pubblicare", "ok_se": "PUBB\\s*\\d\\b"},
    {"nome": "cruscotto", "regex": "\\b[Cc]ruscott\\w+", "glossa": "la pagina dello stato"}]}, open(T + "/config/glossario-messaggi.json", "w"))


def regole(testo, docente=None, ris=T):
    return sorted(n for n, _ in rm.valuta(testo, ris, docente))


# ------------------------------------------------------------------ 1 casi automatici
sei = "\n".join("Riga %d del messaggio." % i for i in range(6))
cinque = "\n".join("Riga %d del messaggio." % i for i in range(5))
verifica("lunghezza: 6 righe scatta", regole(sei) == ["lunghezza"])
verifica("lunghezza: 5 righe passa", regole(cinque) == [])
verifica("lunghezza: righe dentro i riquadri non contano", regole(cinque + "\n```\n" + sei + "\n```") == [])
verifica("lunghezza: cornici verdi non contano", regole("🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩\n" + cinque + "\n🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩") == [])
elenco = "\n".join("1INF %d-%d:\n```\nTitolo %d\n```" % (i, i + 1, i) for i in range(8, 14))
verifica("lunghezza: elenco di titoli in caselle (etichette) passa", regole("Ecco i titoli.\n" + elenco) == [])
pacchetto = "🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦\n" + sei + "\n🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦"
verifica("lunghezza: pacchetto con cornice blu escluso", regole(pacchetto) == [])
verifica("lunghezza: pacchetto con cornice rossa escluso", regole(pacchetto.replace("🟦", "🟥")) == [])
T2 = tempfile.mkdtemp(); os.makedirs(T2 + "/config")
json.dump({"max_righe_testo": 8}, open(T2 + "/config/soglie-messaggi.json", "w"))
verifica("soglia modificabile da config (8): 6 righe passa", regole(sei, ris=T2) == [])
verifica("config assente: soglia di default 5", rm.soglia_righe("/non-esiste") == 5 and regole(sei, ris="/non-esiste") == ["lunghezza"])

verifica("sigle: «Fabbrica» senza spiegazione scatta", regole("La Fabbrica ha finito.") == ["sigle"])
verifica("sigle: spiegata tra parentesi passa", regole("La Fabbrica (il programma che crea i post) ha finito.") == [])
verifica("sigle: spiegata con i due punti passa", regole("Fabbrica: il programma che crea i post su Classroom.") == [])
verifica("sigle: spiegata con «cioè» passa", regole("La Fabbrica, cioè il programma che crea i post, ha finito.") == [])
verifica("sigle: parentesi troppo corta non basta", regole("La Fabbrica (post) ha finito.") == ["sigle"])
verifica("sigle: «PUBB 2» (comando con numero) passa", regole("Non pubblico finché non scrivi «PUBB 2» (9-10).") == [])
verifica("sigle: «PUBB» senza numero scatta", regole("Il PUBB non è arrivato.") == ["sigle"])
verifica("sigle: la sigla dentro un riquadro non conta", regole("Copia il titolo.\n```\nFabbrica ora 2\n```") == [])
verifica("sigle: parola appena usata dal docente non va spiegata", regole("Il cruscotto è aggiornato.", docente="Come va il cruscotto?") == [])
verifica("sigle: stessa parola, docente non l'ha usata, scatta", regole("Il cruscotto è aggiornato.", docente="Come va?") == ["sigle"])
verifica("sigle: il blocco dice cosa togliere e un esempio", "TOGLI" in rm.valuta("La Fabbrica ha finito.", T)[0][1] and "il programma che crea i post" in rm.valuta("La Fabbrica ha finito.", T)[0][1])
verifica("sigle: glossario assente = nessun blocco", regole("La Fabbrica ha finito.", ris="/non-esiste") == [])

verifica("rosso: 🔴 senza azione scatta", regole("🔴 Il link non c'è ancora.") == ["rosso"])
verifica("rosso: 🔴 con «Firma» passa", regole("🔴 Firma entro le 14:05 le ore di oggi.") == [])
verifica("rosso: 🔴 con «Oggi firma» passa", regole("🔴 Oggi firma entro le 14:05 per la 2INF.") == [])
verifica("rosso: passo «1. Clicca» passa", regole("🔴 PC rotto.\n1. Clicca il bottone rosso.") == [])
verifica("rosso: «Mandami» dopo il punto passa", regole("🔴 Serve il file. Mandami qui il PDF.") == [])
verifica("rosso: senza 🔴 non si controlla", regole("Il link non c'è ancora.") == [])
verifica("rosso: 🟥 (cornice) non è 🔴", regole("🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥\nIl link non c'è ancora.\n🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥🟥") == [])

verifica("citazione: «errore» senza file scatta", regole("C'è un errore nel quiz.") == ["citazione"])
verifica("citazione: «discrepanza» senza riga scatta", regole("Ho trovato una discrepanza tra i file.") == ["citazione"])
verifica("citazione: «nomefile riga N» passa", regole("Errore in QUIZ-A.md riga 12.") == [])
verifica("citazione: «nomefile.md:N» passa", regole("Discrepanza: scala.md:7 dice 10, il foglio 12.") == [])
verifica("citazione: file senza riga non basta", regole("Errore in QUIZ-A.md.") == ["citazione"])
verifica("citazione: «nessun errore» non scatta", regole("ricontrollato: nessun errore di calcolo.") == [])
verifica("citazione: REGISTRO-ERRORI (nome di file) non scatta", regole("Letto REGISTRO-ERRORI-CLAUDE.md.") == [])
verifica("citazione: «banco errori» non scatta", regole("Il banco errori è verde.", ris="/non-esiste") == [])
verifica("valuta non lancia mai eccezioni (testo vuoto, None)", regole("") == [] and rm.valuta(None, T) == [])

# ------------------------------------------------------------------ 2 messaggi veri del 30/11/2026
def messaggi(giorno):
    p = RIS + "/bobine/corso/%s_bobina_b09df496.md" % giorno
    if not os.path.exists(p):
        return None
    parti = re.split(r"(?m)^\*\*(NICOLA|CLAUDE)\*\* \((\d\d:\d\d)\):\n", open(p, encoding="utf-8").read())
    out, doc = [], ""
    for i in range(1, len(parti) - 2, 3):
        if parti[i] == "NICOLA":
            doc = parti[i + 2]; continue
        righe = [r for r in parti[i + 2].splitlines() if not (r.startswith("[") and r.rstrip().endswith("]"))]
        b = "\n".join(righe).strip()
        if b:
            out.append((parti[i + 1], b, doc))
    return out


def trova(msgs, ora, inizio):
    for h, b, d in msgs:
        if h == ora and re.sub("[🟩🟥🟦]", "", b).strip().startswith(inizio):
            return b, d
    return None, None


m30 = messaggi("2026-11-30")
if m30 is None:
    print("NON PROVATO  messaggi veri del 30/11: bobina assente"); tot += 14
else:
    VERI = [  # (ora, inizio testo, regole attese)
        ("06:42", "🔴 Firma entro le 14:05 per le 5 ore", ["lunghezza"]),
        ("08:22", "Scaletta del ripasso, 1INF", ["lunghezza"]),
        ("08:31", "Titoli 1INF di oggi", ["sigle"]),
        ("08:41", "Hai ragione: la regola «un valore", ["citazione"]),
        ("08:53", "🔴 Il link non c'è ancora", ["rosso", "sigle"]),
        ("09:24", "Ricontrollato: nessun errore di calcolo", ["lunghezza"]),
        ("09:38", "🔴 I 4 file caricati sono", ["lunghezza", "sigle"]),
        ("09:44", "**Il modulo senza lettera è la A.**", ["citazione"]),
        ("00:10", "La preparazione notturna", []),
        ("08:36", "Titoli del registro, tutti in italiano", []),
        ("08:43", "Visto lo screenshot (08:40)", []),
        ("09:17", "🔴 FIRMA entro le 14:05", []),
        ("09:03", "Le tre verifiche hanno la stessa", []),
        ("09:55", "Corretto: BOUZIDA non ha potuto", []),
    ]
    for ora, inizio, attese in VERI:
        b, d = trova(m30, ora, inizio)
        if b is None:
            verifica("messaggio vero %s non trovato" % ora, False); continue
        r = sorted(set(n for n, _ in rm.valuta(b, RIS, d)))
        verifica("messaggio vero %s «%s»: attese %s, ottenute %s" % (ora, inizio[:30], attese, r), r == sorted(attese))

# ------------------------------------------------------------------ 3 falsi allarmi
fb = rm._fb()
for g in ("2026-11-20", "2026-11-30"):
    ms = messaggi(g)
    if ms is None:
        print("NON PROVATO  falsi allarmi %s: bobina assente" % g); tot += 1; continue
    pk = [(h, b, d) for h, b, d in ms if fb.e_pacchetto(b)]
    bloccati = [h for h, b, d in pk if any(n == "lunghezza" for n, _ in rm.valuta(b, RIS, d))]
    verifica("falsi allarmi %s: pacchetti con cornice rossa/blu bloccati per lunghezza: %d su %d" % (g, len(bloccati), len(pk)), pk and not bloccati)
    brevi = [(h, b, d) for h, b, d in ms if len(rm.righe_testo(b)) <= 5 and not fb.e_pacchetto(b) and not re.search(rm.RE_PAROLA, b) and "🔴" not in b
             and not any(re.search(v["regex"], "\n".join(rm._fuori(b))) for v in rm.glossario(RIS))]
    bl = [h for h, b, d in brevi if rm.valuta(b, RIS, d)]
    verifica("falsi allarmi %s: messaggi brevi normali bloccati: %d su %d" % (g, len(bl), len(brevi)), brevi and not bl)

# ------------------------------------------------------------------ 4 l'hook intero
def hook(testo, transcript="/non-esiste.jsonl"):
    sys.stdin = io.StringIO(json.dumps({"last_assistant_message": testo, "session_id": "prova-rm", "stop_hook_active": False,
                                        "transcript_path": transcript}, ensure_ascii=False))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        cm.main()
    sys.stdin = sys.__stdin__
    return out.getvalue()


cm.STATO_BUON_SENSO = T + "/stato.json"
o = hook("🔴 Il link non c'è ancora.\nLa Fabbrica ha finito.\nC'è un errore nel quiz.\n" + sei)
verifica("hook: blocca un messaggio che viola le 4 regole", '"decision": "block"' in o and all(("Regole messaggi (%d" % i) in o for i in (1, 2, 3, 4)))
verifica("hook: ogni motivo dice TOGLI", o.count("TOGLI") >= 4)
o = hook("Annotato: la verifica A è pronta (letto alle 09:10).")
verifica("hook: messaggio breve normale passa", "Regole messaggi" not in o)
print("%d/%d" % (ok, tot))
sys.exit(0 if ok == tot else 1)
