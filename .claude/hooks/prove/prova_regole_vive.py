#!/usr/bin/env python3
"""Prova (09/12/2026): il promemoria iniettato a ogni messaggio contiene TUTTE le regole di CLAUDE.md (capitoli 02 e 02bis),
con la versione giusta, e nessun riassunto a mano vecchio (es. «PUBB n» come regola attiva). Esce 1 se qualcosa manca."""
import json
import os
import re
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
env = dict(os.environ, CLAUDE_PROJECT_DIR=R, CORSO_STATO_RILETTURA="")
out = subprocess.run([sys.executable, os.path.join(R, ".claude", "hooks", "promemoria-errori.py")],
                     input='{"prompt":"prova"}', capture_output=True, text=True, env=env).stdout
testo = json.loads(out)["hookSpecificOutput"]["additionalContext"]
claude = open(os.path.join(R, "CLAUDE.md"), encoding="utf-8").read()
errori = []
ver = re.search(r"\*\*Versione (\d+\.\d+)\*\*", claude).group(1)
if "CLAUDE.md v%s" % ver not in testo:
    errori.append("versione %s non citata" % ver)
for t in re.findall(r"^### (R\d+ .*)$", claude, re.M):
    if t not in testo:
        errori.append("manca il titolo «%s»" % t)
if "## 02bis" not in testo:
    errori.append("manca il capitolo 02bis")
if "LE 11 REGOLE (CLAUDE.md v2.11" in testo:
    errori.append("c'è ancora il riassunto vecchio v2.11")
print("OK: tutte le regole di CLAUDE.md v%s sono nel promemoria" % ver if not errori else "ERRORI: " + "; ".join(errori))
sys.exit(1 if errori else 0)
