#!/usr/bin/env python3
"""Cifra un file (es. PDF) per la bacheca: AES-GCM, chiave PBKDF2-SHA256 600000 iter, come bacheca_cifra.py.
Formato .enc: b'BF1' + sale(16) + iv(12) + testo cifrato. Password SOLO da BACHECA_PWD (mai stampata).
Uso: BACHECA_PWD=... python3 strumenti/bacheca_file_cifra.py ingresso.pdf docs/bacheca/files/nome.enc
Senza dati ne password dentro."""
import os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
ITER = 600000
def main():
    pw = os.environ.get("BACHECA_PWD", "")
    if len(pw) < 8 or len(sys.argv) != 3:
        print("Uso: BACHECA_PWD=... bacheca_file_cifra.py IN OUT (password almeno 8 caratteri)"); return 2
    dati = open(sys.argv[1], "rb").read()
    salt, iv = os.urandom(16), os.urandom(12)
    k = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode("utf-8"))
    os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True)
    open(sys.argv[2], "wb").write(b"BF1" + salt + iv + AESGCM(k).encrypt(iv, dati, None))
    print("OK", sys.argv[2], len(dati), "->", os.path.getsize(sys.argv[2]), "byte"); return 0
if __name__ == "__main__":
    sys.exit(main())
