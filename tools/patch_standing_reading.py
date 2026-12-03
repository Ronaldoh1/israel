#!/usr/bin/env python3
"""The standing reading (3 Dec 2026). A letter goes to someone for a reason: his office, his family's standing, or the body he
spoke for. The map now records that reason for every addressed document, and offers a reading built on it, applied the same
way to every node:
  - office:  the letter went to the holder of an office; remove the man and it goes to his successor; it falls only if the
             office itself (the government) is removed.
  - family:  the letter went to a man for his family's standing; it falls when no member of that family is left.
  - body:    the letter went to a man as the voice of a body; it falls when that body and its people are gone.
Under the standing reading, removing Walter Rothschild alone leaves the Declaration standing (another Rothschild could be
addressed), while removing the Rothschild family takes it, and the Mandate that wrote it into its text, with it. The reading is
an assumption, not a finding, and is labelled as such; the default (record) reading is unchanged. Every test now shows its
standing-reading figure where it differs, and every node's profile shows the result of removing the circle it belongs to,
under both readings.

Writes the page (data and code). Idempotent.
Usage: python3 tools/patch_standing_reading.py [road-network.html]"""
import os, sys, json
ROOT = os.path.join(os.path.dirname(__file__), '..')
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'road-network.html')
s = open(P, encoding='utf-8').read()
if 'standing_reading_dec3' in s:
    print('standing reading already in'); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)

def js(t): return t.replace('\\', '\\\\').replace("'", "\\'")

ROTH = 'Rothschild family and houses'
ZM = 'The Zionist movement (organizations and leaders)'
AZ = 'American Zionist organizations'
STANDING = {
 # who could have received it: members of the family alive on 2 Nov 1917, adult, in an Allied country, and not on record
 # against the policy (Lionel Nathan founded the anti-Zionist League of British Jews that month; Leopold died in May 1917)
 'balfour_decl': {'basis': 'family', 'ids': ['walter_r', 'charles_r', 'james_armand', 'dorothy', 'rozsika_r', 'alfred_r', 'anthony_g',
   'edmond_r', 'edouard_r', 'maurice_r', 'robert_r'], 'circle': 'the Rothschild family',
   'why': 'Addressed to Walter Rothschild as head of the family in Britain, not for any office he held. Sokolow explained that the Zionists "had no address" while Walter had a very fine one; after the letter Weizmann wrote that "the name of the greatest House in Jewry was associated" with it; Bauer and Fox read the address as British officials’ view of the Rothschilds as the head of a Jewish financial power.',
   'cite': ['wb_jc_rothschild2017', 'f_jc_roth', 'wb_jc_bauer_fox']},
 'lansing_letter': {'basis': 'office', 'ids': ['us_gov'], 'circle': 'the US presidency',
   'why': 'Written by the Secretary of State to Wilson as President.'},
 'blackstone_1891': {'basis': 'office', 'ids': ['us_gov'], 'circle': 'the US presidency',
   'why': 'Presented to Benjamin Harrison as President.'},
 'fdr_letter45': {'basis': 'office', 'ids': ['saudi'], 'circle': 'the Saudi crown',
   'why': 'Written to Ibn Saud as King of Saudi Arabia.'},
 'faisal_frankfurter': {'basis': 'body', 'groups': [ZM, AZ], 'circle': 'the Zionist Organisation',
   'why': 'Written to Felix Frankfurter, who replied on behalf of the Zionist Organisation.'},
 'cambon_letter': {'basis': 'body', 'groups': [ZM], 'circle': 'the Zionist Organisation',
   'why': 'Written to Nahum Sokolow as the Zionist Organisation’s envoy.'},
 'khalidi_letter_1899': {'basis': 'body', 'groups': [ZM], 'extra': ['zadok_kahn'], 'circle': 'Herzl’s movement',
   'why': 'Written to the Chief Rabbi of France to be passed on to Herzl.'},
}
data_js = json.dumps(STANDING, ensure_ascii=False)

# 1. data and switch, built from the map's own groups
rep("let vStrict = !!vLS('road_strict_v1');",
    "let vStrict = !!vLS('road_strict_v1');\n"
    "/* standing_reading_dec3: why each letter went to its addressee (office, family or body), and the reading built on it */\n"
    "VB.standing = (()=>{ const K=new Map((DATA.nodes||[]).map(n=>[n.id,n.kind])); const S=" + data_js + ";\n"
    "  for(const k in S){ const x=S[k]; let by=x.ids?x.ids.slice():[]; (x.groups||[]).forEach(g=>(VB.groups[g]||[]).forEach(i=>{ if(!x.persons||K.get(i)==='person') by.push(i); })); (x.extra||[]).forEach(i=>by.push(i)); x.by=[...new Set(by)].filter(i=>K.has(i)); if(!K.has(k)) delete S[k]; }\n"
    "  return S; })();\n"
    "let vStanding = !!vLS('road_standing_v1');")

# 2. the rule, beside the stricter one
rep("  if(vStrict) for(const [doc,who] of Object.entries(VB.addressee)) if(!out.has(doc)&&who.length&&who.every(x=>out.has(x))){ out.add(doc); ch=true; } } return out; }",
    "  if(vStrict) for(const [doc,who] of Object.entries(VB.addressee)) if(!out.has(doc)&&who.length&&who.every(x=>out.has(x))){ out.add(doc); ch=true; }\n"
    "  if(vStanding) for(const [doc,S] of Object.entries(VB.standing)) if(!out.has(doc)&&S.by.length&&S.by.every(x=>out.has(x))){ out.add(doc); ch=true; } } return out; }")

# 3. scenarios carry the reading
rep("const s0=vStrict; vStrict=!!t.strict; const dc0", "const s0=vStrict; vStrict=!!t.strict; const sd0=vStanding; vStanding=!!t.standing; const dc0")
rep("vMode=m0; vStrict=s0; for(const k in vDecider)", "vMode=m0; vStrict=s0; vStanding=sd0; for(const k in vDecider)")
rep("vStrict=!!x.t.strict; vLS('road_strict_v1', vStrict?1:null);",
    "vStrict=!!x.t.strict; vLS('road_strict_v1', vStrict?1:null); vStanding=!!x.t.standing; vLS('road_standing_v1', vStanding?1:null);")

# 4. every test: its figure under the standing reading, where it differs
rep("vTestCache=VTESTS.map(t=>vRunScenario(t,()=>{ const R=vScore(removed); return {t, R, rd:vRead(R), vote:vVote(vLost(removed)), n:removed.size, col:vCollapsed().length}; })); return vTestCache; }",
    "vTestCache=VTESTS.map(t=>vRunScenario(t,()=>{ const R=vScore(removed); const o={t, R, rd:vRead(R), vote:vVote(vLost(removed)), n:removed.size, col:vCollapsed().length};\n"
    "    if(!t.standing&&!t.strict){ const a=vLost(removed).size; vStanding=true; if(vLost(removed).size!==a){ const rs=vRead(vScore(removed)); if(Math.abs(rs.on-o.rd.on)>=0.5) o.rs=rs; } vStanding=false; }\n"
    "    return o; })); return vTestCache; }")
rep("${x.t.strict?' · stricter reading':''} · ${Math.round(x.rd.on)}% on time · ${Math.round(x.rd.ever)}% ever${x.vote.passes?'':' · UN vote fails'}</small>",
    "${x.t.strict?' · stricter reading':''}${x.t.standing?' · standing reading':''} · ${Math.round(x.rd.on)}% on time · ${Math.round(x.rd.ever)}% ever${x.vote.passes?'':' · UN vote fails'}${x.rs?' · standing reading: '+Math.round(x.rs.on)+'% on time':''}</small>")

# 5. every node: why it was addressed, and the circle it belongs to under both readings
rep("function profile(n){",
    "const vCircleCache={};\n"
    "function vCircle(g){ if(vCircleCache[g]) return vCircleCache[g]; const ids=VB.groups[g]||[];\n"
    "  const a=vRunScenario({ids:()=>ids}, ()=>vRead(vScore(removed))), b=vRunScenario({ids:()=>ids, standing:true}, ()=>vRead(vScore(removed)));\n"
    "  return vCircleCache[g]={a,b}; }\n"
    "function vStandingLines(id){ let h='';\n"
    "  for(const [doc,S] of Object.entries(VB.standing||{})) if((VB.addressee[doc]||[]).includes(id)) h+=`<dt>Why the letter went to them</dt><dd>${esc((N.get(doc)||{}).name||doc)}: ${esc(S.why)} Basis: ${S.basis==='office'?'office (the letter passes to a successor)':S.basis==='family'?'family standing (under the standing reading it needs '+esc(S.circle)+', not this one person)':'the body they spoke for (under the standing reading it needs '+esc(S.circle)+')'}.</dd>`;\n"
    "  const gs=Object.entries(VB.groups).filter(([g,v])=>v.includes(id)&&v.length>1&&v.length<100).map(x=>x[0]).slice(0,2);\n"
    "  if(gs.length) h+=`<dt>If its circle were removed</dt><dd>${gs.map(g=>{ const c=vCircle(g); return `${esc(g)}: ${Math.round(c.a.on)}% on time${Math.round(c.b.on)!==Math.round(c.a.on)?`; ${Math.round(c.b.on)}% under the standing reading`:''}`; }).join('<br>')}</dd>`;\n"
    "  return h; }\n"
    "function profile(n){")
rep("  if(q.viability) h+=`<dt>If removed</dt>", "  h+=vStandingLines(n.id);\n  if(q.viability) h+=`<dt>If removed</dt>")

# 6. the switch, and the explainer
rep('<label class="vtxt" style="display:flex;gap:8px;align-items:flex-start"><input type="checkbox" id="vstrict"',
    '<label class="vtxt" style="display:flex;gap:8px;align-items:flex-start"><input type="checkbox" id="vstanding"${vStanding?\' checked\':\'\'} style="margin-top:3px"><span>Standing reading: a letter needs the standing its addressee was chosen for. A letter to an office holder passes to his successor; a letter sent for a family\'s standing (the Balfour Declaration, to the Rothschilds) or to the voice of a body falls only when that whole family or body is gone. An assumption, not a finding; off by default.</span></label>\n  <label class="vtxt" style="display:flex;gap:8px;align-items:flex-start"><input type="checkbox" id="vstrict"')
rep("const vs=$('vstrict'); if(vs) vs.onchange=",
    "const vsd=$('vstanding'); if(vsd) vsd.onchange=()=>{ const before=vScore(removed).P; vStanding=vsd.checked; vLS('road_standing_v1', vStanding?1:null); vTestCache=null; vRefresh(); vSignal('Standing reading '+(vStanding?'on':'off'), before); };\n  const vs=$('vstrict'); if(vs) vs.onchange=")
rep("<h4>A stricter reading you can switch on</h4>",
    "<h4>The standing reading: why a letter went to whom</h4>\n"
    "  <p class=\"vtxt\">A letter goes to someone for a reason, and the map records it for every addressed document: an office (Lansing to Wilson as President, Roosevelt to Ibn Saud as King), a family's standing (the Balfour Declaration to Walter Rothschild as head of the family in Britain), or a body (Cambon to Sokolow as the Zionist Organisation's envoy). The standing reading, a switch in the Remove a node panel, builds on that reason. A letter to an office holder passes to his successor. A letter sent for a family's standing, or to the voice of a body, falls when the whole family or body is gone, but not when one member is. So under this reading, removing Walter alone leaves the Declaration standing, because another Rothschild could have received it; removing the Rothschild family takes the Declaration with it, and the Mandate that wrote it into its text. The record shows why each letter went where it did; it does not show that Britain would have withheld the Declaration had there been no Rothschild to address. The reading is therefore an assumption, labelled as one, and each test shows its figure under it where it differs.</p>\n"
    "  <h4>A stricter reading you can switch on</h4>")

# 7. the tests that turn on it
i = s.find("{id:'roth_decl', feat:true, strict:true,"); assert i > 0
rep("{id:'roth_decl', feat:true, strict:true,", "{id:'roth_decl', feat:true, standing:true, featTag:'Featured test · standing reading',")

def set_field(tid, field, text):
    global s
    i = s.find("{id:'%s'," % tid); assert i >= 0, tid
    j = s.find(field + ":'", i); assert j > i, (tid, field)
    k = j + len(field) + 2
    while True:
        if s[k] == '\\': k += 2; continue
        if s[k] == "'": break
        k += 1
    s = s[:j + len(field) + 2] + js(text) + s[k:]

set_field('roth_decl', 'what', 'The Rothschild family and houses, under the standing reading. The Balfour Declaration went to Walter Rothschild for his family’s standing, not for any office he held: Sokolow said the Zionists "had no address," Weizmann wrote that "the name of the greatest House in Jewry was associated" with it, and Bauer and Fox read the address as British officials’ view of the Rothschilds as the head of a Jewish financial power. With the whole family gone, the reading takes the Declaration with it, and the Mandate for Palestine, which wrote it into its text.')
set_field('roth_decl', 'read', 'With the family gone and the Declaration taken with it, the result falls to about a quarter on time. The reason the letter went to a Rothschild is documented; that Britain would have withheld it had there been no Rothschild to address is an assumption, not a finding. Under the record reading alone, removing the family gives about 63%: the Declaration stands, and the loss is mostly Edmond’s money and the years before anyone else could fund the colonies.')
set_field('roth', 'read', 'Under the record reading the Balfour Declaration still stands, because the bodies that issued it (the War Cabinet, Balfour, the British government) remain; it would have needed another addressee. The loss is then mostly Edmond’s money and the years before anyone else could fund the colonies. But the letter went to Walter for the family’s standing, and under the standing reading, with the whole family gone, the Declaration goes too: run "What if the Rothschilds were gone and the Balfour Declaration could not have been issued without them?".')
set_field('walter', 'read', 'This is the strictest reading: the Declaration needed Walter himself. The record documents that it was addressed to him and that he worked on its draft with Weizmann, but he was chosen as head of the family in Britain, not as a person no one could replace. Under the standing reading, removing Walter alone leaves the Declaration standing, because his brother Charles, his cousin James and the rest of the family remain; removing the family takes it. Under the record reading, removing Walter alone changes little, because Weizmann and Sokolow were doing the drafting at the same time.')

open(P, 'w', encoding='utf-8').write(s)
print('standing reading added to', P)
