#!/usr/bin/env python3
"""Adds the Rothschild money ties found in the 30 Nov 2026 thesis pass to the Road to 1948 map (display ties only).
Their sums are small or unreported, so they sit inside Edmond's lifetime total or below the model's resolution;
the model (viab) is not changed. Sources: book/research/thesis_audit.json. Idempotent.

Usage: python3 tools/patch_roth_money_ties.py [road-network.html]"""
import json, sys
P = sys.argv[1] if len(sys.argv) > 1 else 'road-network.html'
NEW = [
 ('pica', 'hebrew_univ', 'funding', 'verified', 'th_ec_pica', 'PICA, led by James de Rothschild, gave financial support to the Hebrew University (Encyclopaedia Judaica).'),
 ('pica', 'technion', 'funding', 'verified', 'th_ec_pica', 'PICA gave financial support to the Technion in Haifa (Encyclopaedia Judaica).'),
 ('edmond_r', 'wzo', 'funding', 'verified', 'th_jta_school1927', 'Nov 1927: Edmond gave £8,000 to the Hebrew school system of Palestine after the Zionist Congress cut its education budget, on condition that religious instruction have a prominent place (JTA; the headline says £18,000).'),
 ('james_armand', 'pica', 'leadership', 'verified', 'th_jta_pica1938', 'Sep 1938: PICA under James began founding new colonies (Maayan, near Zikhron Ya\'akov, settled by German Maccabi Hatzair youth) and strengthening its more than 20 settlements; no sum reported.'),
]
SRC = {('robert_r', 'relief_1929'): 'th_jta_relief1929', ('edouard_r', 'relief_1929'): 'th_jta_relief1929',
       ('edmond_r', 'jewish_agency'): 'th_jta_agency1931', ('louis_vr', 'keren_hayesod'): 'th_jta_vienna1926; th_jta_louis1926'}
s = open(P, encoding='utf-8').read()
k = s.find('const DATA = ') + len('const DATA = ')
B, end = json.JSONDecoder().raw_decode(s, k)
ids = {n['id'] for n in B['nodes']}
have = {(e['f'], e['t'], e['type']) for e in B['edges']}
added = 0
for f, t, ty, st, src, lab in NEW:
    assert f in ids and t in ids, (f, t)
    if (f, t, ty) in have: continue
    B['edges'].append({'f': f, 't': t, 'label': lab, 'type': ty, 'status': st, 'src': src, 'n': 1, 'sec': 'rd7_thesis'}); added += 1
fixed = 0
for e in B['edges']:
    v = SRC.get((e['f'], e['t']))
    if v and e['type'] == 'funding' and not e.get('src'):
        e['src'] = v; fixed += 1
s = s[:k] + json.dumps(B, ensure_ascii=False) + s[end:]
open(P, 'w', encoding='utf-8').write(s)
print('added', added, 'ties; sourced', fixed)
