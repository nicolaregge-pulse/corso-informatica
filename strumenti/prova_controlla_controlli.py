#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prove del controllo «lavoro del giorno» e della notte di oggi in controlla_controlli.py (29/10/2026, REGISTRO-ERRORI #139).
Uso: python3 strumenti/prova_controlla_controlli.py   (ultima riga «N/N»)"""
import datetime, importlib.util, json, os, sys, tempfile

QUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cc", os.path.join(QUI, "controlla_controlli.py"))
cc = importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
ok = tot = 0


def prova(nome, cond):
    global ok, tot
    tot += 1; ok += bool(cond)
    print(("OK   " if cond else "NO   ") + nome)


def pub_finto(orario, piani, proposte_oggi):
    d = tempfile.mkdtemp()
    os.makedirs(d + "/docs/avanzamento"); os.makedirs(d + "/docs/cruscotto/piano")
    json.dump({"lezioni": orario}, open(d + "/docs/avanzamento/orario-lezioni.json", "w"))
    for nome, n in piani.items():
        json.dump({"proposte": [{"n": i + 1} for i in range(n)]}, open(d + "/docs/cruscotto/piano/" + nome, "w"))
    if proposte_oggi is not None:
        open(d + "/PROPOSTE-OGGI.md", "w").write(proposte_oggi)
    return d


def esegui(giorno, pub):
    cc.righe.clear()
    frase = cc.controlla_lavoro_del_giorno(giorno, pub)
    return frase, list(cc.righe)


G = "2026-10-29"
ORARIO = {G: [{"classe": "2INF", "disciplina": "Laboratorio professionale"},
              {"classe": "3INF", "disciplina": "Laboratorio professionale"},
              {"classe": "1INF", "disciplina": "Sicurezza professionale"}]}

# 1. piano presente
pub = pub_finto(ORARIO, {"2inf-%s.json" % G: 3, "3inf-%s.json" % G: 4, "1inf-%s.json" % G: 1}, "# Proposte di oggi, 29/10/2026\n")
frase, r = esegui(G, pub)
prova("piano presente: VERDE", r and r[-1][0] == "VERDE" and frase == "")

# 2. piano mancante
pub = pub_finto(ORARIO, {"1inf-%s.json" % G: 1}, None)
frase, r = esegui(G, pub)
prova("piano mancante: ROSSO", r and r[-1][0] == "ROSSO")
prova("piano mancante: nomina 2INF e 3INF", "Mancano le proposte di oggi per 2INF, 3INF" in frase)
prova("piano mancante: PROPOSTE-OGGI.md segnalato", "PROPOSTE-OGGI.md" in frase)

# 3. poche proposte e PROPOSTE-OGGI.md di ieri
pub = pub_finto(ORARIO, {"2inf-%s.json" % G: 1, "3inf-%s.json" % G: 3, "1inf-%s.json" % G: 1}, "# Proposte del 28/10/2026\n")
frase, r = esegui(G, pub)
prova("una proposta per un laboratorio: ROSSO", r[-1][0] == "ROSSO" and "2INF (1 su 3)" in frase)
prova("PROPOSTE-OGGI.md con la data vecchia: segnalato", "non ha la data di oggi" in frase)

# 4. giorno senza lezioni (sabato, e un feriale coperto dall'orario senza ore)
pub = pub_finto(ORARIO, {}, None)
frase, r = esegui("2026-10-31", pub)
prova("sabato: VERDE oggi niente lezioni", r[-1][0] == "VERDE" and "niente lezioni" in r[-1][1] and frase == "")
pub = pub_finto(dict(ORARIO, **{"2026-11-03": []}), {}, None)
frase, r = esegui("2026-11-02", pub)
prova("feriale senza ore nell'orario: VERDE", r[-1][0] == "VERDE")

# 5. notte di oggi in ora di Roma: alle 6:20 del 29 si controlla il 29, non il 28
adesso = datetime.datetime(2026, 10, 29, 6, 20, tzinfo=cc.ROMA)
prova("notte attesa alle 6:20 del 29/10 = 2026-10-29", cc.notte_attesa(adesso) == G)
utc = datetime.datetime(2026, 10, 28, 23, 30, tzinfo=datetime.timezone.utc)   # 0:30 a Roma
prova("23:30 UTC del 28 = notte del 29 a Roma", cc.notte_attesa(utc) == G)

# 6. notte mancante = frase per il docente; prima riga dell'esito con DA SAPERE SUBITO
ris = tempfile.mkdtemp()
cc.righe.clear()
f = cc.controlla_notte(G, ris)
prova("notte mancante: ROSSO e frase", cc.righe[-1][0] == "ROSSO" and "non risulta finita" in f)
import io, contextlib
out = io.StringIO()
with contextlib.redirect_stdout(out):
    cc.stampa([f, "Mancano le proposte di oggi per 2INF"])
prima = out.getvalue().splitlines()[0]
prova("prima riga: ESITO con DA SAPERE SUBITO", prima.startswith("ESITO: ROSSO") and "DA SAPERE SUBITO" in prima and "2INF" in prima)

# 7. controlli del 29/10/2026 pomeriggio (#147-#150, #152)
import subprocess


def git_repo():
    d = tempfile.mkdtemp()
    subprocess.run(["git", "init", "-q", d], check=True)
    return d


def commit(d, msg, quando=None):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
    if quando:
        env["GIT_COMMITTER_DATE"] = env["GIT_AUTHOR_DATE"] = quando
    subprocess.run(["git", "-C", d, "add", "-A"], check=True, env=env)
    subprocess.run(["git", "-C", d, "commit", "-q", "--allow-empty", "-m", msg], check=True, env=env)


# 7.1 #147 formato: un campo tolto è ROSSO, con l'alias no
pubf = git_repo(); os.makedirs(pubf + "/docs/avanzamento")
fq = pubf + "/docs/avanzamento/x-quiz.json"
json.dump({"righe": [{"nome": "a", "o1": 1}]}, open(fq, "w")); commit(pubf, "v1")
json.dump({"righe": [{"nome": "a", "q": [1]}]}, open(fq, "w")); commit(pubf, "v2")
cc.righe.clear()
prova("#147: campo o1 tolto = problema", any("o1" in p for p in cc.controlla_formato_json(pubf, file_=[fq])))
json.dump({"righe": [{"nome": "a", "q": [1], "o1": 1}]}, open(fq, "w")); commit(pubf, "v3")
prova("#147: con l'alias o1 nessun problema", cc.controlla_formato_json(pubf, file_=[fq]) == [])

# 7.2 #148 docente e ragazzi con lo stesso «generato»
pubc, risc = tempfile.mkdtemp(), tempfile.mkdtemp()
os.makedirs(pubc + "/docs/avanzamento"); os.makedirs(pubc + "/docs/x-rag"); os.makedirs(risc + "/config/situazione-quiz")
cfg = risc + "/config/situazione-quiz/x.json"
json.dump({"pubblico": "x-quiz.json", "ragazzi": "x-rag"}, open(cfg, "w"))
json.dump({"generato": "2026-10-29T13:50"}, open(pubc + "/docs/avanzamento/x-quiz.json", "w"))
json.dump({"generato": "2026-10-29T13:55"}, open(pubc + "/docs/x-rag/dati.json", "w"))
prova("#148: docente 13:50, ragazzi 13:55 = problema", len(cc.controlla_coppie_docente_ragazzi(pubc, risc, [cfg])) == 1)
json.dump({"generato": "2026-10-29T13:55"}, open(pubc + "/docs/avanzamento/x-quiz.json", "w"))
prova("#148: stesso generato = nessun problema", cc.controlla_coppie_docente_ragazzi(pubc, risc, [cfg]) == [])

# 7.3 #149 ponte: colonna del giorno senza comando; quiz letti a turno
risp = git_repo(); os.makedirs(risp + "/config/situazione-quiz"); os.makedirs(risp + "/comandi")
cfgp = risp + "/config/situazione-quiz/y.json"
col = {"tipo": "moduli", "corta": "5ª", "dir": "dati/verifiche/q5-20261030"}
json.dump({"colonne": [col], "ponte": []}, open(cfgp, "w"))
prova("#149: quiz del 30/10 senza comando di lettura = problema", len(cc.controlla_ponte_quiz(risp, [cfgp], "2026-10-30")) == 1)
po = [{"comando": "comandi/a.json", "salva_in": "dati/verifiche/q5-20261030"}, {"comando": "comandi/b.json", "salva_in": "dati/verifiche/q4"}]
json.dump({"colonne": [col], "ponte": po}, open(cfgp, "w"))
for nome, quando in (("a", "2026-10-30T13:30:00+01:00"), ("b", "2026-10-30T13:45:00+01:00")):
    json.dump({"stato": "eseguito"}, open(risp + "/comandi/%s.json" % nome, "w")); commit(risp, "Ponte Google: %s.json (eseguito)" % nome, quando)
prova("#149: quiz letti a 15 minuti di distanza = problema", any("a turno" in p for p in cc.controlla_ponte_quiz(risp, [cfgp], "2026-10-30")))
json.dump({"stato": "eseguito", "n": 2}, open(risp + "/comandi/a.json", "w")); commit(risp, "Ponte Google: a.json (eseguito)", "2026-10-30T13:44:00+01:00")
prova("#149: quiz letti insieme = nessun problema", cc.controlla_ponte_quiz(risp, [cfgp], "2026-10-30") == [])

# 7.4 #150 Sicurezza: compito con quiz in coda e ora dopo pronta
G2 = "2026-10-30"
pubs = pub_finto({G2: [{"classe": "2INF", "disciplina": "Sicurezza"}, {"classe": "2INF", "disciplina": "Sicurezza"}]}, {}, None)
riss = tempfile.mkdtemp(); os.makedirs(riss + "/coda"); os.makedirs(pubs + "/docs/verifica/banche")
prova("#150: niente compito in coda = problema", len(cc.controlla_sicurezza_pronta(G2, pubs, riss)) == 1)
json.dump({"quiz": {"domande": []}}, open(riss + "/coda/%s_2INF_sicurezza-5ora.json" % G2, "w"))
prova("#150: 2 ore e la 7ª non pronta = problema", any("7ª" in p for p in cc.controlla_sicurezza_pronta(G2, pubs, riss)))
open(pubs + "/docs/verifica/banche/2inf-sicurezza-7ora.js", "w").write("x")
prova("#150: ora dopo pronta = nessun problema", cc.controlla_sicurezza_pronta(G2, pubs, riss) == [])

# 7.5 #152 la notte finita alle 6:50 non ha girato da sola
risn = tempfile.mkdtemp(); os.makedirs(risn + "/stato")
base_n = {"regole_rilette": [], "classi_preparate": [], "problemi": []}
json.dump(dict(base_n, ora="06:50", controlla_controlli=["non eseguito"]), open(risn + "/stato/notte-%s.json" % G, "w"))
cc.righe.clear()
prova("#152: notte delle 6:50 = frase per il docente", "non ha girato da sola" in cc.controlla_notte(G, risn))
json.dump(dict(base_n, ora="00:40", controlla_controlli=["ESITO: VERDE"]), open(risn + "/stato/notte-%s.json" % G, "w"))
prova("#152: notte delle 0:40 con il controllore = a posto", cc.controlla_notte(G, risn) == "")

# 8. #283 (12/11/2026): l'orario del giorno si legge anche da FIRME-REGISTRO e PROSSIME-LEZIONI quando il json non lo copre
dfin = tempfile.mkdtemp(); os.makedirs(dfin + "/docs/avanzamento")
json.dump({"lezioni": {"2026-11-06": []}}, open(dfin + "/docs/avanzamento/orario-lezioni.json", "w"))
open(dfin + "/FIRME-REGISTRO-2026-27.md", "w").write("## Giovedì 12/11/2026\n\n1. Ore 8-9, 9-10 e 10-11, 2INF, Laboratorio professionale: FIRMATE.\n2. Ora 13-14, 1INF, Tecnologia professionale: NON firmata.\n\n## Changelog\n")
v = cc._lezioni_da_testi("2026-11-12", dfin)
prova("#283: dal registro firmato 4 ore (3 della 2INF, 1 della 1INF)", len(v) == 4 and {x["classe"] for x in v} == {"2INF", "1INF"})
prova("#283: lezioni_di non dice piu' «nessuna lezione»", cc.lezioni_di("2026-11-12", dfin)[0] != [])
open(dfin + "/PROSSIME-LEZIONI.md", "w").write("## Venerdì 13 novembre\n\nSeconda informatica, dalle 8 alle 9, Sicurezza professionale. Prima informatica, dalle 11 alle 12 e dalle 12 alle 14, Laboratorio.\n")
w = cc._lezioni_da_testi("2026-11-13", dfin)
prova("#283: dalle frasi di PROSSIME-LEZIONI 4 ore (1 della 2INF, 3 della 1INF)", len(w) == 4)
cc.righe.clear()
cc.controlla_fine_giornata("2026-11-12", dfin, tempfile.mkdtemp())
prova("#283: fine giornata con lezioni non e' VERDE «nessuna lezione»", not any("nessuna lezione" in r[1] for r in cc.righe))
cc.righe.clear()
cc.controlla_fine_giornata("2026-11-14", dfin, tempfile.mkdtemp())
prova("#283: sabato senza ore resta VERDE", cc.righe and cc.righe[-1][0] == "VERDE")

# 9. 13/11/2026: per ogni lezione del giorno una riga in ARGOMENTI-SVOLTI-2026-27.md (R5.3, Allegato A allineato)
arg = tempfile.mkdtemp()
open(arg + "/ARGOMENTI-SVOLTI-2026-27.md", "w").write(
    "## 2. Classe 1 — a.s. 2026/2027\n| Data | A | B | C |\n|---|---|---|---|\n| 01/10/2026 | Bit e byte | x | y |\n\n"
    "## 3. Classe 2 — a.s. 2026/2027\n| Data | A | B | C |\n|---|---|---|---|\n| 01/10/2026 | Lazarus | x | y |\n\n"
    "## 4. Classe 3 — a.s. 2026/2027\n| Data | A | B | C |\n|---|---|---|---|\n"
    "| 12/11/2026 | 2INF 8-9, Laboratorio. Win10 | x | y |\n"
    "| 12/11/2026 | 1INF 13-14, Tecnologia professionale (previsto, da aggiornare a fine giornata) | x | y |\n"
    "| 13/11/2026 | 3INF 11-12, Laboratorio | x | y |\n\n"
    "### 4b.2 Classe 1 (1INF)\n| Data | A | B | C |\n|---|---|---|---|\n| 13/11/2026 | Sicurezza senza la classe nella riga | x | y |\n")
v = cc._righe_argomenti_svolti(arg)
prova("R5.3: la classe viene dalla riga («2INF 8-9») o dal capitolo (Classe 1 = 1INF, 4b.2 = 1INF)",
      ("2026-10-01", "1INF") in [(g, c) for g, c, t in v] and ("2026-10-01", "2INF") in [(g, c) for g, c, t in v]
      and ("2026-11-12", "2INF") in [(g, c) for g, c, t in v] and ("2026-11-13", "1INF") in [(g, c) for g, c, t in v])
prova("R5.3: classe senza nessuna riga del giorno = problema", any("3INF" in x and "nessuna riga" in x for x in cc.controlla_argomenti_svolti("2026-11-12", ["2INF", "3INF"], arg)))
prova("R5.3: riga ancora «previsto, da aggiornare» = problema", any("1INF" in x and "previsto" in x for x in cc.controlla_argomenti_svolti("2026-11-12", ["1INF"], arg)))
prova("R5.3: riga scritta = nessun problema", cc.controlla_argomenti_svolti("2026-11-12", ["2INF"], arg) == [])
prova("R5.3: file ARGOMENTI-SVOLTI mancante = problema", len(cc.controlla_argomenti_svolti("2026-11-12", ["2INF"], tempfile.mkdtemp())) == 1)
cc.righe.clear()
dfin2 = tempfile.mkdtemp(); os.makedirs(dfin2 + "/docs/avanzamento")
json.dump({"lezioni": {"2026-11-12": [{"classe": "2INF", "da": "08:00", "a": "09:00", "disciplina": "Laboratorio"}, {"classe": "3INF", "da": "09:00", "a": "10:00", "disciplina": "Laboratorio"}]}}, open(dfin2 + "/docs/avanzamento/orario-lezioni.json", "w"))
open(dfin2 + "/ARGOMENTI-SVOLTI-2026-27.md", "w").write(open(arg + "/ARGOMENTI-SVOLTI-2026-27.md").read())
pr = cc.controlla_fine_giornata("2026-11-12", dfin2, tempfile.mkdtemp())
prova("R5.3: il controllo di fine giornata lo include (3INF senza riga)", any("3INF: nessuna riga del 12/11" in x for x in pr))
# su dati reali del repository: le giornate dal 05/11 al 13/11 con lezione hanno la loro riga
reali = {g: cc.controlla_argomenti_svolti(g, c) for g, c in {"2026-11-12": ["1INF", "2INF"], "2026-11-13": ["1INF", "2INF"], "2026-11-11": ["1INF", "3INF"]}.items()}
prova("R5.3 dati reali: 11, 12 e 13 novembre hanno le righe", all(x == [] for x in reali.values()))

# 10. 13/11/2026: #150 adeguato alla Fabbrica (quiz di Sicurezza in fabbrica/indice.json, id con il giorno GGMM)
fb = tempfile.mkdtemp(); os.makedirs(fb + "/fabbrica")
json.dump({"sicurezza": [{"attivo": True, "classe": "2INF", "ore": [{"ora": "6A", "ids": ["quiz-2inf-sic6-mecc-1311"]}]}]}, open(fb + "/fabbrica/indice.json", "w"))
prova("#150 Fabbrica: quiz con id del giorno (1311) = presente", cc.quiz_sicurezza_in_fabbrica("2INF", "2026-11-13", fb))
prova("#150 Fabbrica: altro giorno o altra classe = assente", not cc.quiz_sicurezza_in_fabbrica("2INF", "2026-11-12", fb) and not cc.quiz_sicurezza_in_fabbrica("1INF", "2026-11-13", fb))

# 11. 16/11/2026 (#343): orario di firma letto male dallo screenshot
fi = tempfile.mkdtemp()
open(fi + "/FIRME-REGISTRO-2026-27.md", "w").write("3. Ora 10-11, 3INF, Lab: FIRMATA il 16/11/2026 alle 08:15:00, argomento x.\n1. Ora 8-9, 3INF: FIRMATA il 16/11/2026 alle 09:16:00.\n4. Ora 10-11, 3INF: FIRMATA il 16/11/2026 alle 09:41:00.\n")
fs = cc.firme_sospette("2026-11-16", fi)
prova("#343: firma alle 08:15 per l'ora 10-11 = sospetta", len(fs) == 1 and "10-11" in fs[0] and "08:15" in fs[0])
prova("#343: firma poco prima dell'ora (09:41 per le 10-11) o dopo = non sospetta", not any("09:41" in x or "09:16" in x for x in fs))
prova("#343: altro giorno non conta", cc.firme_sospette("2026-11-17", fi) == [])


# 12. 18/11/2026 (#357): budget 1INF uguali ovunque (config/budget-1inf-1811.json)
pb, rb = tempfile.mkdtemp(), tempfile.mkdtemp()
os.makedirs(pb + "/config"); os.makedirs(pb + "/strumenti"); os.makedirs(rb + "/report/2026-11-18")
json.dump({"budget": {"ufficio": 450, "studio": 600, "gaming": 900}}, open(pb + "/config/budget-1inf-1811.json", "w"))
open(pb + "/strumenti/controlla_budget_1inf.py", "w").write(open(os.path.join(QUI, "controlla_budget_1inf.py")).read())
open(rb + "/report/2026-11-18/PACCHETTO-X-v1.3.md", "w").write("Il cliente ufficio ha 450 euro. Gaming: 900 euro.")
open(pb + "/PROSSIME-LEZIONI.md", "w").write("un gaming da 900 euro")
cc.righe.clear(); pr = cc.controlla_budget_1inf(pb, rb)
prova("#357: budget 450/600/900 = VERDE", pr == [] and cc.righe[-1][0] == "VERDE")
open(rb + "/report/2026-11-18/PACCHETTO-X-v1.4.md", "w").write("Il cliente ufficio ha 500 euro.")
cc.righe.clear(); pr = cc.controlla_budget_1inf(pb, rb)
prova("#357: 500 euro nella versione corrente = ROSSO", len(pr) == 1 and cc.righe[-1][0] == "ROSSO")
os.remove(rb + "/report/2026-11-18/PACCHETTO-X-v1.4.md")
open(rb + "/report/2026-11-18/PACCHETTO-X-v1.0.md", "w").write("Il cliente ufficio ha 500 euro.")
cc.righe.clear(); pr = cc.controlla_budget_1inf(pb, rb)
prova("#357: 500 euro in una versione superata (v1.0 contro v1.3) = non conta", pr == [])

# 13. 23/11/2026 (#389): cruscotto con i dati di oggi
def pub_cruscotto(dato_iso, lezione=True):
    d = tempfile.mkdtemp()
    os.makedirs(d + "/docs/1inf"); os.makedirs(d + "/docs/avanzamento")
    json.dump({"v": 1, "letto_il": None}, open(d + "/docs/1inf/live.json", "w"))
    json.dump({"dato": {"iso": dato_iso}}, open(d + "/docs/1inf/dati-cruscotto.json", "w"))
    json.dump({"lezioni": {"2026-11-23": [{"classe": "1INF", "disciplina": "Lab"}] if lezione else []}},
              open(d + "/docs/avanzamento/orario-lezioni.json", "w"))
    return d


def alle(hhmm):
    return datetime.datetime.fromisoformat("2026-11-23T%s:00" % hhmm).replace(tzinfo=cc.ROMA)


cc.righe.clear(); fr = cc.controlla_cruscotto_oggi(alle("11:30"), pub_cruscotto("2026-11-05T13:26:15+01:00"))
prova("#389: lezione iniziata e dato del 05/11 = ROSSO e frase per il docente", cc.righe[-1][0] == "ROSSO" and "05/11" in fr)
cc.righe.clear(); fr = cc.controlla_cruscotto_oggi(alle("11:30"), pub_cruscotto("2026-11-23T11:20:00+01:00"))
prova("#389: dato di oggi = VERDE", cc.righe[-1][0] == "VERDE" and fr == "")
cc.righe.clear(); fr = cc.controlla_cruscotto_oggi(alle("07:00"), pub_cruscotto("2026-11-05T13:26:15+01:00"))
prova("#389: prima dell'inizio della lezione = VERDE", cc.righe[-1][0] == "VERDE" and fr == "")
cc.righe.clear(); fr = cc.controlla_cruscotto_oggi(alle("11:30"), pub_cruscotto("2026-11-05T13:26:15+01:00", lezione=False))
prova("#389: oggi senza lezione = VERDE", cc.righe[-1][0] == "VERDE" and fr == "")

# 14. 30/11/2026 (#421): annualita' dei file PFP in nuovi-*/ (nome 2025-2026 e annualita' precedenti sono normali)
import shutil
pn = tempfile.mkdtemp()
os.makedirs(pn + "/strumenti"); os.makedirs(pn + "/programmi-ufficiali/2026-27/nuovi-x")
shutil.copy(os.path.join(QUI, "annualita_pfp.py"), pn + "/strumenti/annualita_pfp.py")
cc.righe.clear(); cc.controlla_annualita_nuovi(pn)
prova("#421: senza cartelle nuovi-* o senza docx non scrive niente", cc.righe == [])
import docx as _dx
def _pfp(path, righe):
    d = _dx.Document(); t = d.add_table(rows=len(righe) + 1, cols=5)
    for j, h in enumerate(["Annualit\u00e0", "A.F.", "I.D.Corso", "I.D. Sezione", "n. int."]): t.rows[0].cells[j].text = h
    for i, r in enumerate(righe):
        for j, v in enumerate(r): t.rows[i + 1].cells[j].text = v
    d.save(path)
_pfp(pn + "/programmi-ufficiali/2026-27/nuovi-x/a_2025-2026.docx", [["I", "2025-2026", "55328", "145031", "1"], ["II", "2026-2027", "55328", "190566", "2"], ["III", "2027-2028", "", "", ""]])
cc.righe.clear(); cc.controlla_annualita_nuovi(pn)
prova("#421: file «2025-2026» con riga II 2026-2027 = VERDE e dice che il 2026-27 e' la II", cc.righe[-1][0] == "VERDE" and "annualit\u00e0 II" in cc.righe[-1][1])
_pfp(pn + "/programmi-ufficiali/2026-27/nuovi-x/a_2025-2026.docx", [["IV", "2025-2026", "55415", "142714", "4"]])
cc.righe.clear(); cc.controlla_annualita_nuovi(pn)
prova("#421: file senza riga 2026-27 = GIALLO (fatto), mai «file vecchio»", cc.righe[-1][0] == "GIALLO" and "vecchio" not in cc.righe[-1][1] and "normale" not in cc.righe[-1][1].replace("non \u00e8 un errore", ""))

# 30/11/2026: protocollo fisso a 6 punti in testa a promemoria-errori.md
RIGA = open(os.path.join(os.path.dirname(QUI), ".claude", "promemoria-errori.md"), encoding="utf-8").read().splitlines()[0]
def promemoria_finto(testo):
    d = tempfile.mkdtemp(); os.makedirs(d + "/.claude")
    open(d + "/.claude/promemoria-errori.md", "w", encoding="utf-8").write(testo)
    cc.righe.clear(); cc.controlla_protocollo_promemoria(d)
    return cc.righe[-1]
prova("protocollo: il promemoria vero ha la riga a 6 punti = VERDE", (cc.righe.clear(), cc.controlla_protocollo_promemoria(), cc.righe[-1][0] == "VERDE")[2])
prova("protocollo: riga completa in testa = VERDE", promemoria_finto(RIGA + "\naltro\n")[0] == "VERDE")
prova("protocollo: promemoria senza la riga = ROSSO", promemoria_finto("Il docente perde il 50%\naltro\n")[0] == "ROSSO")
prova("protocollo: riga senza il punto 6 = ROSSO e dice quale", (lambda r: r[0] == "ROSSO" and "6" in r[1])(promemoria_finto(RIGA.split("6)")[0] + "\n")))
prova("protocollo: riga in fondo (non in testa) = ROSSO", promemoria_finto("a\nb\nc\nd\n" + RIGA)[0] == "ROSSO")
prova("protocollo: file assente = ROSSO", (cc.righe.clear(), cc.controlla_protocollo_promemoria("/non-esiste"), cc.righe[-1][0] == "ROSSO")[2])

print("%d/%d" % (ok, tot))
sys.exit(0 if ok == tot else 1)
