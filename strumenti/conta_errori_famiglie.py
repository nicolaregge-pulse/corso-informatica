#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conta_errori_famiglie.py v0.1 (02/12/2026) - conta le voci di REGISTRO-ERRORI-CLAUDE.md per famiglia.

Metodo: una voce = un titolo con il numero #N (formato «## #N (...)», «## data - titolo (#N)» oppure «1. **#N ...**»).
Ogni voce sta in UNA sola famiglia: quella che la elenca per prima nell'ordine di FAM (raggruppamento fatto a mano
leggendo i titoli; gli elenchi dei numeri sono qui sotto, quindi il conteggio si rifa uguale).
Non legge nomi di allievi. Uso: python3 strumenti/conta_errori_famiglie.py [registro.md] [--json]
"""
import json, os, re, sys

FAM = [
 ('X', 'Nomi di allievi dove non devono stare (pubblico, chat, pagine)', [40,69,85,209,281,307,319,325,329,337,344,433]),
 ('W', 'Dire «non posso» o chiedere invece di cercare nei file già dati', [154,223,224,339,340,367,369,370,372,375,380,381,390,391,424,425,383]),
 ('P', 'Presumere o interpretare invece di chiedere (R7.6)', [54,74,106,167,189,211,212,220,232,259,261,269,271,276,300,301,320,322,326,334,338,350,353,356,357,358,363,366,371,379,430,440,441]),
 ('S', 'Dire «fatto/pubblicato/a posto» senza prova o senza provare (R7)', [63,75,83,88,90,91,104,105,109,115,120,127,128,130,134,135,139,140,144,151,152,153,155,175,191,197,200,218,228,257,275,277,314,333,354,393]),
 ('L', 'Link e account mancanti, sbagliati o dati troppo presto (R4 3quater)', [48,79,84,217,243,249,252,254,256,264,267,268,360]),
 ('A', 'Formato dei messaggi: cornici, riquadri, ordine, lunghezza, sigle (R4)', [46,47,50,51,53,55,56,57,101,132,137,138,205,215,221,242,248,250,251,253,265,266,280,282,285,286,287,288,289,291,293,309,311,318,336,342,349,352,361,368,373,386,388,392,420,422,423,432]),
 ('K', 'Pubblicare: doppioni, ore insieme, PUBB e «via» non rispettati (R2, R3)', [89,93,97,107,121,122,129,150,159,168,172,174,176,177,178,179,190,201,204,208,210,225,235,270,335,387]),
 ('R', 'Materiale consegnato in ritardo o a lezione avviata (R10.5)', [376,438,382]),
 ('D', 'Cruscotto e bacheca con dati vecchi o non coerenti (R8)', [70,71,73,80,108,133,142,145,147,148,149,156,169,181,182,183,184,185,186,199,202,203,216,229,233,240,244,246,279,296,298,299,302,303,305,323,327,332,341,345,389,444]),
 ('Q', 'Report orari e controlli di fine giornata mancanti o ciechi', [206,207,222,234,245,283,284,324,346,355,374,437,443]),
 ('Z', 'Quiz sbagliati (domande, punteggio, formato)', [41,61,95,102,116,160,173,187,230,238,241,260,278,292,297,315,316]),
 ('M', 'Pagine e dispense per i ragazzi poco chiare, lunghe o nella lingua sbagliata (R6, R9)', [43,44,45,49,62,65,66,76,78,81,103,110,119,123,126,136,146,162,163,164,170,171,198,227,262,263,274,312,328,331,347,384,385,426,427,428]),
 ('V', 'Registro, firma, voti e titoli per DIDAweb (R5)', [52,87,92,96,98,117,214,226,317,343,378,429,431,434,439,442]),
 ('T', 'Strumenti e infrastruttura (script, ponte, hook, commit)', [58,82,86,112,114,118,125,131,143,158,247,255,308,310,313,321,377,418,419]),
]

def leggi(percorso):
    righe = open(percorso, encoding='utf-8').read().split('\n')
    ent = {}
    cur = None
    for n, l in enumerate(righe, 1):
        m = re.match(r'^#{2,4} (.*)', l)
        if m:
            t = m.group(1)
            ids = [int(x) for x in re.findall(r'#(\d+)', t)]
            mm = re.match(r'^#(\d+)', t) or re.search(r'\(#(\d+)[,)\s]', t)
            if mm:
                ids = [int(mm.group(1))] + [x for x in ids if x != int(mm.group(1))]
            if ids and not re.search(r'#\d+-#\d+', t):
                d = re.search(r'(\d\d/\d\d/2026)', t)
                cur = ids[0]
                ent.setdefault(cur, dict(riga=n, titolo=t, data=d.group(1) if d else None, testo=''))
            else:
                cur = None
            continue
        m = re.match(r'^\s*(?:\d+\.|-)?\s*\*\*#(\d+)\b(.*)', l)
        if m:
            cur = int(m.group(1))
            ent.setdefault(cur, dict(riga=n, titolo=m.group(1) + m.group(2)[:150], data=None, testo=''))
        if cur is not None:
            ent[cur]['testo'] += l + '\n'
    return ent

def conta(percorso):
    ent = leggi(percorso)
    ids = sorted(ent)
    fam = {}
    for k, nome, elenco in FAM:
        for i in elenco:
            if i in ent and i not in fam:
                fam[i] = k
    rest = [i for i in ids if i not in fam]
    righe = []
    for k, nome, elenco in FAM:
        m = [i for i in ids if fam.get(i) == k]
        if not m:
            continue
        ult = m[-1]
        righe.append(dict(k=k, nome=nome, n=len(m), ids=m, ultimo=ult, data=ent[ult]['data'], riga=ent[ult]['riga'],
                          dal_18_11=len([i for i in m if i >= 356])))
    righe.sort(key=lambda r: -r['n'])
    return ent, righe, rest

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    p = next((a for a in sys.argv[1:] if not a.startswith('--')), os.path.join(here, '..', 'REGISTRO-ERRORI-CLAUDE.md'))
    ent, righe, rest = conta(p)
    if '--json' in sys.argv:
        print(json.dumps(dict(voci=len(ent), famiglie=righe, altre=rest), ensure_ascii=False))
    else:
        print('voci con numero #:', len(ent), '(da #%d a #%d)' % (min(ent), max(ent)))
        for r in righe:
            print('%s %3d  ultimo #%d (%s, riga %d)  dal 18/11: %d  %s' % (r['k'], r['n'], r['ultimo'], r['data'], r['riga'], r['dal_18_11'], r['nome']))
        print('non assegnate:', len(rest))
        print('numeri mancanti tra #38 e #%d:' % max(ent), [i for i in range(38, max(ent) + 1) if i not in ent])
