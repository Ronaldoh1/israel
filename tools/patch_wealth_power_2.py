#!/usr/bin/env python3
"""Wealth and power, second pass (3 Dec 2026): the wealthy-donors test on the Road to 1948 map.

Applies the same rule as patch_wealth_power.py to m_wealthy: the donors are removed whole, their money with the ties
that came with it, and the money-only figure is shown beside it. Run after patch_wealth_power.py. Idempotent."""
import os, sys, re
ROOT = os.path.join(os.path.dirname(__file__), '..')
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'road-network.html')
s = open(P, encoding='utf-8').read()
if 'wealth_power_dec3b' in s:
    print('second pass already in'); sys.exit(0)
assert 'wealth_power_dec3' in s, 'run patch_wealth_power.py first'
i = s.find("{id:'m_wealthy',"); j = s.find("{id:'", i + 5); k = s.rfind('}', i, j) + 1
assert i > 0
new = r"""{id:'m_wealthy', wp:true, standing:true, /* wealth_power_dec3b */ q:'What if the wealthy donors had not given their wealth: the Rothschilds, Schiff, Warburg, Sieff, Marks, Mond and the rest, their money and their connections?',
  ids:()=>VM_WEALTH.filter(x=>N.get(x)),
  moneyOnly:()=>vMoneyDrop(e=>VM_WEALTH.includes(e[0])),
  what:'Every individual donor of wealth on the map removed whole, with the ties their fortunes gave them: Edmond and James de Rothschild, Jacob Schiff, Felix Warburg, Israel Sieff, Simon Marks, Alfred Mond, Nathan Straus, Kalonymus Wissotzky, Abraham Feinberg, Ed Kaufmann and Ben Hecht. Their money was about 11% of the money on the map.',
  read:'About 52% on time and 58% ever, with about 23 years of the movement\'s work lost: possible, with great difficulty. Their money alone, with every tie left in place, gives about 78% (shown below), and almost all of that is the Rothschild money. Removed whole the other donors count for more than their money did: without the two Rothschilds the rest still lower the chance to about 78%, almost all of it through Kalonymus Wissotzky, the Moscow tea merchant who helped lead the Lovers of Zion in the 1880s, through whom the map ties the early settlement work to the movement (a reported tie, so read it with care); each of the later donors removed alone moves the figure by less than a point.'}"""
s = s[:i] + new + s[k:]

def replace_obj(tid, body):
    global s
    i = s.find("{id:'%s'," % tid); j = s.find("{id:'", i + 5); k = s.rfind('}', i, j) + 1
    assert i > 0, tid
    s = s[:i] + body + s[k:]

replace_obj('m_roth', r"""{id:'m_roth', wp:true, standing:true, q:'What if Edmond de Rothschild\'s wealth had never come: his money and his son\'s, and the dealings that came with them?',
  ids:()=>VM_ROTH.filter(x=>N.get(x)),
  moneyOnly:()=>vMoneyDrop(e=>VM_ROTH.includes(e[0])),
  what:'Edmond de Rothschild and his son James Armand removed whole: the colonies from 1882, the land company PICA, "over sixty million dollars" by 1934 at 1913 prices, about $2 billion in today\'s dollars and about 11% of the money on the map, and with the money the dealings it gave them, with the Ottoman authorities, in the Jewish Agency and, for James, in Parliament and beside Weizmann in 1917. The rest of the family stays.',
  read:'About 68% on time and 69% ever, with about 14 years of work lost: possible, with great difficulty. Their money alone, with every tie left in place, gives about 79% (shown below). Edmond\'s money came first: from 1882, when almost no one else was paying, it bought the land and built the colonies. Later money, private and immigrant capital from 1919 and the fund drives, was larger, but it could not give back the decades before it came. With the whole family removed, the chance falls further, to about 28% under the standing reading (the Tests panel).'}""")

replace_obj('m_us', r"""{id:'m_us', wp:true, standing:true, q:'What if no American wealth had come: the donors and appeals, their money and their connections?',
  ids:()=>['ajrc','americans_haganah','apc','feinberg','hadassah','hecht','jdc','kaufmann_e','mickey_cohen','schiff','siegel','sonneborn_inst','straus_n','uja','upa','warburg_f','zoa'].filter(x=>N.get(x)),
  drop:()=>[...(VB.drop['Without the United States']||[])],
  moneyOnly:()=>vMoneyDrop(e=>VM_US.includes(e[0])),
  what:'The American fund drives (the United Palestine Appeal, the United Jewish Appeal, the Joint Distribution Committee), Hadassah, the Zionist Organization of America, the American donors and the arms buyers removed whole, with their ties, and the 1948 tour\'s money for Czech arms. About 12% of the money on the map, about as much as the Rothschilds\'. The American government stays.',
  read:'About 87%: almost no change. The money alone gives about 91% (shown below). American wealth was about as large as Edmond\'s, but most of it came late, in the 1940s, after the ground was built, and its connections came late with it. Meyerson\'s $50 million in 1948 was raised for arms when the state was months away.'}""")

def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]; s = s.replace(a, b)
rep("vMoneyCache=VMONEY.map(t=>vRunScenario(t,()=>({t, rd:vRead(vScore(removed))}))); return vMoneyCache; }",
    "vMoneyCache=VMONEY.map(t=>vRunScenario(t,()=>{ const o={t, rd:vRead(vScore(removed))}; if(t.moneyOnly) o.mo=vRunScenario({drop:t.moneyOnly}, ()=>vRead(vScore(removed))); return o; })); return vMoneyCache; }")
_i = s.index('function vMoneyList'); _j = s.index('\n', _i); _seg = s[_i:_j]
_a = "${Math.round(x.rd.ever)}% ever</small>"
assert _seg.count(_a) == 1
s = s[:_i] + _seg.replace(_a, "${Math.round(x.rd.ever)}% ever${x.mo?' · money alone: '+Math.round(x.mo.on)+'% on time':''}</small>") + s[_j:]
rep("These tests take money out by its source, or keep only one source, while the people and their other ties stay; what the money itself built goes with it.",
    "These tests take money out by its source, or keep only one source; what the money itself built goes with it. Money does not move alone, so where the source is a person or family of wealth (the Rothschilds, the wealthy donors, the American donors and appeals), the test removes them whole, their money with the ties it gave them, and shows the money-alone figure beside it. Where the source is a stream rather than a fortune (the movement\\'s own funds, private and immigrant capital, the Haavara transfer), the money is taken out by itself and the people stay.")
open(P, 'w', encoding='utf-8').write(s)
print('m_wealthy updated in', P)
