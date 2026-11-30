#!/usr/bin/env python3
"""Sblocca un'ora per volta nelle pagine di lezione (ore_sbloccate in config.json).
Uso:  python3 strumenti/sblocca_ora.py 3inf 2      (3inf, 2inf, 3inf-client o 2inf-dhcp o 2inf-sicurezza o 1inf-sicurezza-04-11; ora 1, 2 o 3; le pagine recupero-2.html e recupero-3.html della 1INF si aprono con 1inf-lazarus-04-11 ora 2 e 3; per 3inf-client, 2inf-dhcp e 2inf-sicurezza basta 1 = pagina aperta, 0 = chiusa)
Cambia SOLO il numero, fa commit + pull --rebase + push (mai force). Poi: bash strumenti/aspetta_pubblicazione.sh
Le pagine aperte dei ragazzi si accorgono dello sblocco da sole entro ~45 secondi (dopo la pubblicazione del sito)."""
import json, subprocess, sys, pathlib
CART = {'3inf': 'docs/anteprima/3inf-mastermind-02-11', '2inf': 'docs/anteprima/2inf-reti-02-11',
        '3inf-client': 'docs/anteprima/3inf-client-lazarus-02-11',
        '2inf-dhcp': 'docs/anteprima/2inf-dhcp-dns-02-11',
        '2inf-sicurezza': 'docs/anteprima/2inf-sicurezza-02-11',
        '2inf-oggi': 'docs/anteprima/2inf-03-11',
        '2inf-phishing': 'docs/anteprima/2inf-phishing-v2',
        '4ti': 'docs/anteprima/4ti-ipv4-03-11',
        '1inf-deepfake': 'docs/anteprima/1inf-deepfake-03-11',
        '1inf-lab-04-11': 'docs/anteprima/1inf-lab-04-11',
        '2inf-sicurezza-04-11': 'docs/anteprima/2inf-sicurezza-04-11',
        '3inf-mastermind-04-11': 'docs/anteprima/3inf-mastermind-04-11',
        '1inf-lazarus-04-11': 'docs/anteprima/1inf-lazarus-04-11',
        '3inf-protocollo-04-11': 'docs/anteprima/3inf-protocollo-04-11',
        '1inf-sicurezza-04-11': 'docs/anteprima/1inf-sicurezza-04-11',
        '1inf-sicurezza-recupero-04-11': 'docs/anteprima/1inf-sicurezza-recupero-04-11',
        '2inf-pc-05-11': 'docs/anteprima/2inf-pc-05-11',
        '3inf-pc-05-11': 'docs/anteprima/3inf-pc-05-11',
        '1inf-tipi-05-11': 'docs/anteprima/1inf-tipi-05-11',
        '4ti-packet-tracer-01-12': 'docs/anteprima/4ti-packet-tracer-01-12'}
# 05/11/2026: «guasti» / «guasti-chiudi» aprono e chiudono la pagina guasti.html (chiave guasti_aperta, letta da flag.js)
if len(sys.argv) != 3 or sys.argv[1] not in CART or sys.argv[2] not in ('0', '1', '2', '3', 'guasti', 'guasti-chiudi'):
    sys.exit(__doc__ + '\nPagina «Caccia al guasto»: python3 strumenti/sblocca_ora.py 2inf-pc-05-11 guasti   (chiude: guasti-chiudi)')
radice = pathlib.Path(__file__).resolve().parent.parent
f = radice / CART[sys.argv[1]] / 'config.json'
c = json.loads(f.read_text())
if sys.argv[2].startswith('guasti'):
    if not (f.parent / 'guasti.html').exists():
        sys.exit('In %s non c\'è guasti.html' % CART[sys.argv[1]])
    c['guasti_aperta'] = sys.argv[2] == 'guasti'
else:
    c['ore_sbloccate'] = int(sys.argv[2])
f.write_text(json.dumps(c, ensure_ascii=False, indent=1))
def g(*a): subprocess.run(['git', '-C', str(radice), *a], check=True)
g('add', str(f)); g('commit', '-m', ('Pagina guasti %s (%s)' % ('aperta' if c.get('guasti_aperta') else 'chiusa', sys.argv[1]))
                    if sys.argv[2].startswith('guasti') else 'Sblocca ora %s (%s)' % (sys.argv[2], sys.argv[1]))
g('pull', '--rebase'); g('push')
print('FATTO: %s %s. Ora: bash strumenti/aspetta_pubblicazione.sh' % (sys.argv[1], sys.argv[2] if sys.argv[2].startswith('guasti') else 'ora %s sbloccata' % sys.argv[2]))
