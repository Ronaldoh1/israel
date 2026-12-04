#!/usr/bin/env python3
"""Wealth and power (3 Dec 2026): money does not move alone.

Ron's principle: removing a person or family of wealth and power removes their money together with the connections,
diplomacy, institutional ties and standing that came with it. So every money test on the Road to 1948 map now removes
the actors whole (their money and their ties, under the standing reading where a letter went to them for their
standing), and shows the old money-only figure beside it, labelled "money alone", for comparison.

Tests changed: rothmoney (the Rothschilds), edmond (Edmond de Rothschild), usmoney (American private wealth),
roth_barons (the two barons). roth_conn's reading is rewritten. A short explainer section is added.

Writes the page. Idempotent.  Usage: python3 tools/patch_wealth_power.py [road-network.html]"""
import os, sys, re
ROOT = os.path.join(os.path.dirname(__file__), '..')
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'road-network.html')
s = open(P, encoding='utf-8').read()
if 'wealth_power_dec3' in s:
    print('wealth and power already in'); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100]); s = s.replace(a, b)

def test_block(tid):
    i = s.find("{id:'%s'," % tid); j = s.find("{id:'", i + 5)
    assert i > 0 and j > i, tid
    k = s.rfind('}', i, j)  # end of this test object
    return i, k + 1

def replace_test(tid, body):
    global s
    i, k = test_block(tid)
    s = s[:i] + body + s[k:]

US_PRIVATE = ['ajrc','americans_haganah','apc','feinberg','hadassah','hecht','jdc','kaufmann_e','mickey_cohen',
              'schiff','siegel','sonneborn_inst','straus_n','uja','upa','warburg_f','zoa']

replace_test('rothmoney', r"""{id:'rothmoney', wp:true, standing:true, q:'What if the Rothschilds had not provided their wealth: the money, and the connections and standing that came with it?',
  ids:()=>VB.groups['Rothschild family and houses'],
  moneyOnly:()=>vMoneyDrop(e=>ROTH().has(e[0])||ROTH().has(e[1])),
  what:'The Rothschild family and houses, every branch, removed whole. With the money (Edmond de Rothschild\'s investment, over $60 million in Palestine, reported in 1934 (≈ $1.5 billion today), and the colonies and companies he funded) go the ties the wealth gave the family: its letters and meetings, its seats in Parliament, its banks, its dealings with governments, and, under the standing reading, the Balfour Declaration, which went to Walter Rothschild for his family\'s standing. Money does not move alone: removing a family of wealth and power removes what the wealth bought, the doors it opened and the standing it gave.',
  read:'About 28% on time and 43% ever: unlikely, the same result as the featured test. Taking out the money ties alone, with every letter and meeting left in place, gives about 79% (shown below as money alone), but that treats the family\'s connections as if they would have existed without its fortune, which the record does not support. The standing reading is an assumption, stated as one: on the record reading, with the Declaration able to go to someone else, the family removed whole gives about 63% on time. Either way the money came first, from 1882, when Edmond carried the colonies and no one else documented could; later money (Keren Hayesod from 1921, the American appeals, the 1948 tour) still reaches the movement, but it cannot give back the years before it existed.'}""")

replace_test('edmond', r"""{id:'edmond', wp:true, standing:true, q:'What if Edmond de Rothschild had not put his wealth into Palestine: his money and land, and the dealings that came with them?',
  ids:()=>['edmond_r'],
  moneyOnly:()=>VB.edges.filter(e=>(e[0]==='edmond_r'||e[1]==='edmond_r')&&(e[2]===0||e[2]===1)).map(e=>e[0]+'>'+e[1]),
  what:'Edmond de Rothschild removed whole: the colonies he funded from 1882 (Rishon LeZion, Zikhron Ya\'akov, Rosh Pinna, Metulla and others), his transfer to the Jewish Colonization Association, PICA, the Carmel wine company, and the dealings his wealth gave him, with the Ottoman authorities and in the Jewish Agency. His son James and the rest of the family stay.',
  read:'About 69% on time, with about 13 years of the movement\'s work lost: possible, with great difficulty, the same result as the test of Edmond never being in the picture. His money and land alone, with his dealings left in place, give about 76% (shown below as money alone). Edmond carried the first colonies from 1882, when they were failing, and for two decades his money was almost the only money in the record: the Zionist Organization\'s funds were small, the Keren Hayesod began only in 1921, and the large American appeals came in 1946-48. What he built stayed built, so the shortfall keeps counting until later money outgrows it. Later land buyers (the Jewish National Fund, Hankin, the Palestine Land Development Company) still bought land, which limits the loss on land.'}""")

replace_test('usmoney', r"""{id:'usmoney', wp:true, standing:true, q:'What if American private wealth had not reached the movement: the donors and appeals, their money and their connections?',
  ids:()=>""" + repr(US_PRIVATE).replace('"', "'") + r""".filter(x=>N.get(x)),
  drop:()=>[...(VB.drop['Without the United States']||[])],
  moneyOnly:()=>[...vMoneyDrop(e=>USSET().has(e[0])||USSET().has(e[1])), ...(VB.drop['Without the United States']||[])],
  what:'The American donors, appeals and funds removed whole, with their money and their ties: the Joint Distribution Committee, the United Jewish Appeal and United Palestine Appeal, Hadassah, the Zionist Organization of America, the American Palestine Committee, the American Jewish Relief Committee, Nathan Straus, Jacob Schiff, Felix Warburg, the Sonneborn Institute, the fundraisers and buyers for arms (Americans for Haganah, Abraham Feinberg, Ed Kaufmann, Ben Hecht, Mickey Cohen, Bugsy Siegel), and the 1948 tour\'s money for Czech arms. The American government, Truman and the votes stay.',
  read:'About 87% on time: happens on time, in 1948. The American money alone, with every tie kept, gives about 91% (shown below). The comparison is the point: American private wealth, money and connections together, mattered far less to the founding than the Rothschilds\' did (about 28% under the standing reading, 63% on the record reading), because most of it came late, after 1945, when the movement already had its land, its institutions and its letter. The American government\'s money came only after the state existed, from 1949.'}""")

replace_test('roth_barons', r"""{id:'roth_barons', wp:true, q:'What if neither of the two philanthropic barons had funded settlement?', ids:()=>['edmond_r','hirsch'].filter(x=>N.get(x)),
  moneyOnly:()=>VB.edges.filter(e=>['edmond_r','hirsch'].some(b=>e[0]===b||e[1]===b)&&(e[2]===0||e[2]===1)).map(e=>e[0]+'>'+e[1]),
  what:'Baron Edmond de Rothschild, who funded the colonies in Palestine from 1882, and Baron Maurice de Hirsch, whose Jewish Colonization Association (1891) funded colonies in Argentina and later took over Edmond\'s colonies, each removed whole, their money with their dealings.',
  read:'Hirsch adds little on top of Edmond, because his money went mostly to Argentina; the loss is Edmond\'s. That is the point of the test: of the two great Jewish philanthropists of the 1880s and 1890s, only one put his fortune into Palestine.'}""")

# roth_conn: the reading
i, k = test_block('roth_conn')
blk = s[i:k]
blk2 = re.sub(r"read:'Connections matter far less than money on this record\..*?'\}$",
  r"read:'About 86% on time. This test separates what cannot really be separated: it keeps the money and takes away the doors the money opened. The family\\'s connections came from its wealth, so the fair test of the Rothschild role is the family removed whole, its money and connections together (about 28% under the standing reading, 63% on the record reading). Taken on their own terms the connections are the smaller part on this map, because Weizmann had other routes to the British government (C. P. Scott, Herbert Samuel, Lloyd George) and the Declaration had other advocates; what the map cannot measure is whether those routes would have opened as wide without the family\\'s money behind the cause.'}", blk, flags=re.S)
assert blk2 != blk, 'roth_conn read not replaced'
s = s[:i] + blk2 + s[k:]

# results: the money-alone figure beside each wealth-and-power test
rep("    if(!t.standing&&!t.strict){ const a=vLost(removed).size;",
    "    /* wealth_power_dec3 */ if(t.moneyOnly){ o.mo=vRunScenario({drop:t.moneyOnly}, ()=>vRead(vScore(removed))); }\n"
    "    if(!t.standing&&!t.strict){ const a=vLost(removed).size;")
rep("${x.rs?' · standing reading: '+Math.round(x.rs.on)+'% on time':''}</small>",
    "${x.rs?' · standing reading: '+Math.round(x.rs.on)+'% on time':''}${x.mo?' · money alone: '+Math.round(x.mo.on)+'% on time':''}</small>")
rep("  <h3 class=\"vsec\">What was taken out</h3><p class=\"vtxt\">${esc(x.t.what)}</p>",
    "  <h3 class=\"vsec\">What was taken out</h3><p class=\"vtxt\">${esc(x.t.what)}</p>${x.t.moneyOnly?(()=>{ const m=x.mo||vRunScenario({drop:x.t.moneyOnly}, ()=>vRead(vScore(removed))); return `<p class=\"vtxt\"><b>Money alone, for comparison:</b> taking out only the money ties, with every connection left in place, gives ${Math.round(m.on)}% on time and ${Math.round(m.ever)}% ever (${esc(m.verdict)}). Money does not move alone, so the figure above, with the wealth removed whole, is the one this map reads.</p>`; })():''}")

# explainer
rep("  <h4>3. Connections count</h4>",
    "  <h4>Money does not move alone</h4>\n"
    "  <p class=\"vtxt\">A fortune brings more than money. It opens doors to governments and banks, buys seats on boards, and gives its holder the standing to be written to and listened to. So when a test removes a person or family of wealth and power, it removes them whole, their money and the ties that came with it, and, under the standing reading, the letters addressed to them for that standing. Each such test also shows what taking out the money alone would give, with every connection left in place, for comparison; that figure assumes the connections would have existed without the fortune, which the record does not show.</p>\n"
    "  <h4>3. Connections count</h4>")

open(P, 'w', encoding='utf-8').write(s)
print('wealth and power added to', P)
