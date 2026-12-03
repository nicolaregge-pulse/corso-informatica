#!/usr/bin/env python3
"""Cifra la bacheca del docente: legge il SORGENTE in chiaro dal repository RISERVATO
(bacheca/bacheca-sorgente.json) e scrive docs/bacheca/bacheca.enc.json (pubblico, solo blob cifrato).
AES-GCM, chiave da PBKDF2-SHA256 con 600000 iterazioni, sale e IV casuali.
La password si legge SOLO dalla variabile d'ambiente BACHECA_PWD (non è scritta in nessun file).
Uso:  BACHECA_PWD=... python3 strumenti/bacheca_cifra.py [sorgente.json [uscita.json]]
Questo script non contiene dati né password.
"""
import base64, json, os, sys
from datetime import datetime
from zoneinfo import ZoneInfo
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

SORG = "/home/user/corso-informatica-riservato/bacheca/bacheca-sorgente.json"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "bacheca", "bacheca.enc.json")
ITER = 600000


def cifra_dati(dati, pw):
    """Restituisce il blob {cifrato, salt, iter, iv, ct} (usato anche da bacheca_cruscotto_feed.py)."""
    salt, iv = os.urandom(16), os.urandom(12)
    k = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode("utf-8"))
    ct = AESGCM(k).encrypt(iv, json.dumps(dati, ensure_ascii=False).encode("utf-8"), None)
    b = lambda x: base64.b64encode(x).decode()
    return {"cifrato": 1, "salt": b(salt), "iter": ITER, "iv": b(iv), "ct": b(ct)}


def main():
    pw = os.environ.get("BACHECA_PWD", "")
    if len(pw) < 8:
        print("Manca BACHECA_PWD (almeno 8 caratteri)."); return 2
    dati = json.load(open(sys.argv[1] if len(sys.argv) > 1 else SORG, encoding="utf-8"))
    # v1.1 (03/12/2026): «aggiornato» = ora vera della cifratura (Europe/Rome), non l'ora scritta a mano nel sorgente.
    dati["aggiornato"] = datetime.now(ZoneInfo("Europe/Rome")).replace(microsecond=0).isoformat()
    # Il sorgente intero viene cifrato: le chiavi nuove (importanza, indice, copia, scadenza...) passano da sole.
    out = sys.argv[2] if len(sys.argv) > 2 else OUT  # secondo argomento facoltativo: file di prova fuori da docs/
    json.dump(cifra_dati(dati, pw), open(out, "w"))
    print("OK scritto", os.path.normpath(out), os.path.getsize(out), "byte"); return 0


if __name__ == "__main__":
    sys.exit(main())
