# -*- coding: utf-8 -*-
"""Scrive UN messaggio cifrato sulla Bacheca Claude (docs/bacheca-claude/messaggi.json).
Il messaggio si cifra con la CHIAVE PUBBLICA di Nicola (non segreta, copiata dalla pagina): solo lui lo apre con la sua frase.
Formato (come legge la pagina): voce {id, ora, iv, k, ct}; k = AES-256 cifrata con RSA-OAEP SHA-256; ct = AES-GCM del JSON del messaggio.
Uso: python3 strumenti/bacheca_claude_scrivi.py CHIAVE_PUBBLICA.json MESSAGGIO.json
  MESSAGGIO.json: {"id":"...","titolo":"...","blocco":"serve|consegnato|incorso|nonandato","riga":"...","riquadri":[{"etichetta":"...","testo":"..."}],"link":[{"account":"PIAMARTA","etichetta":"...","url":"https://..."}],"hash":"..."}
Stesso id = vince l'ultimo. Niente password e niente cognomi di allievi nel messaggio (R1)."""
import base64, datetime, json, os, sys
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def b64u(s):
    s += "=" * (-len(s) % 4)
    return int.from_bytes(base64.urlsafe_b64decode(s), "big")

def cifra(pub_jwk, msg):
    chiave = rsa.RSAPublicNumbers(b64u(pub_jwk["e"]), b64u(pub_jwk["n"])).public_key()
    ak, iv = AESGCM.generate_key(256), os.urandom(12)
    ct = AESGCM(ak).encrypt(iv, json.dumps(msg, ensure_ascii=False).encode("utf-8"), None)
    k = chiave.encrypt(ak, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    e = lambda b: base64.b64encode(b).decode()
    return {"id": msg["id"], "ora": msg["ora"], "iv": e(iv), "k": e(k), "ct": e(ct)}

if __name__ == "__main__":
    pub = json.load(open(sys.argv[1], encoding="utf-8"))
    msg = json.load(open(sys.argv[2], encoding="utf-8"))
    msg.setdefault("ora", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "bacheca-claude", "messaggi.json")
    L = json.load(open(dest, encoding="utf-8"))
    L.append(cifra(pub, msg))
    json.dump(L, open(dest, "w", encoding="utf-8"), ensure_ascii=False)
    print("OK messaggio", msg["id"], "scritto, voci totali:", len(L))
