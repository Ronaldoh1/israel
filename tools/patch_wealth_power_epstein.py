#!/usr/bin/env python3
"""Wealth and power on the Epstein map (3 Dec 2026): money does not move alone.

The 1948 map now removes a person of wealth and power whole: the money together with the companies, foundations and
ties the fortune gave them. The Epstein map already did this for Epstein himself (his trusts, companies, houses and
aircraft fall with him). This applies the same rule to everyone else on the map whose record shows a vehicle they owned
or controlled: remove the person and the vehicle goes too, and with it, under the standing reading, the people who
dealt with Epstein through it. Each test and profile shows what removing the person alone, with the vehicles left
standing, would give, for comparison.

Only vehicles the record says the person owned, founded and ran, or controlled are listed (the edge label on the map);
co-founders of firms with other owners (Thiel at Valar, Black at Apollo) are left out.

Run after patch_standing_reading_epstein.py. Writes the page. Idempotent.
Usage: python3 tools/patch_wealth_power_epstein.py [epstein-network.html]"""
import os, sys, json
ROOT = os.path.join(os.path.dirname(__file__), '..')
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'epstein-network.html')
s = open(P, encoding='utf-8').read()
if 'wealth_power_dec3' in s:
    print('wealth and power already in'); sys.exit(0)
assert 'standing_reading_dec3' in s, 'run patch_standing_reading_epstein.py first'

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)

VEHICLES = {
 'wexner': ['new_albany_co', 'wexner_foundation'],
 'black': ['bv70'],
 'edr_owner': ['rothschild_group'],
 'barak': ['ergo_ltd'],
 'kushner': ['observer'],
 'brunel': ['mc2'],
 'brockman': ['edge'],
}

rep("function vStandingRem(rem){",
    "/* wealth_power_dec3: a person of wealth is removed with the vehicles the record says they owned or controlled */\n"
    "VB.vehicles = (()=>{ const ids=new Set((DATA.nodes||[]).map(n=>n.id)), V=" + json.dumps(VEHICLES) + ", out={};\n"
    "  for(const [p,vs] of Object.entries(V)){ if(!ids.has(p)) continue; const v=vs.filter(i=>ids.has(i)); if(!v.length) continue;\n"
    "    const why=(DATA.edges||[]).filter(e=>((e.f===p&&v.includes(e.t))||(e.t===p&&v.includes(e.f)))&&e.label).map(e=>e.label);\n"
    "    out[p]={v, why}; } return out; })();\n"
    "let vWealth = true;\n"
    "function vWealthRem(rem){ if(!vWealth) return rem; const r=new Set(rem); for(const [p,W] of Object.entries(VB.vehicles)) if(r.has(p)) W.v.forEach(x=>r.add(x)); return r; }\n"
    "function vStandingRem(rem){")

rep("function vScore(rem0){ const rem=vStandingRem(new Set(rem0));",
    "function vScore(rem0){ const rem=vStandingRem(vWealthRem(new Set(rem0)));")

# tests: the person-alone figure beside each test whose removal takes vehicles with it
rep("    if(!s0&&o.rs===undefined) o.rs=null; return o; })); return vTestCache; }",
    "    if(!s0&&o.rs===undefined) o.rs=null;\n"
    "    if(vWealthRem(removed).size!==removed.size){ vWealth=false; const R3=vScore(removed); vWealth=true; if(Math.abs(R3.P-R.P)>=0.5) o.alone=R3; }\n"
    "    return o; })); return vTestCache; }")
rep("${x.rs?` · standing reading ${Math.round(x.rs.P)}% runs`:''}</small>",
    "${x.rs?` · standing reading ${Math.round(x.rs.P)}% runs`:''}${x.alone?` · the person alone, companies left standing: ${Math.round(x.alone.P)}%`:''}</small>")

# profiles: what the person owned, and the comparison
rep("function vStandingLines(id){ let h=''; const S=VB.standing[id];",
    "let vAloneCache={};\n"
    "function vAloneLine(id){ const W=VB.vehicles[id]; if(!W) return '';\n"
    "  if(!vAloneCache[id]){ const a=vRunScenario({ids:()=>[id]}, ()=>vScore(removed).P), b=vRunScenario({ids:()=>[id]}, ()=>{ vWealth=false; const x=vScore(removed).P; vWealth=true; return x; }); vAloneCache[id]={a,b}; }\n"
    "  const c=vAloneCache[id];\n"
    "  return `<dt>What goes with this person</dt><dd>${W.v.map(i=>esc((N.get(i)||{}).name||i)).join(' and ')}${W.why.length?' ('+W.why.map(esc).join('; ')+')':''}. Money does not move alone, so removing this person removes what they owned or controlled. Removed whole: ${Math.round(c.a)}% runs${Math.round(c.b)!==Math.round(c.a)?`; the person alone, with these left standing, ${Math.round(c.b)}%`:'; the same as the person alone'}.</dd>`; }\n"
    "function vStandingLines(id){ let h=vAloneLine(id); const S=VB.standing[id];")

# explainer
rep("  <h4>The standing reading</h4>",
    "  <h4>Money does not move alone</h4>\n"
    "  <p class=\"vtxt\">A fortune is held in companies, foundations and partnerships, and it opens doors through them. So when the model removes a person of wealth, it removes what the record says they owned or controlled with them, as it has always done for Epstein's own trusts and companies: the Wexner Foundation and the New Albany Company with Les Wexner, BV70 with Leon Black, the Edmond de Rothschild group with its owner Benjamin de Rothschild, Ergo Ltd. with Ehud Barak, the New York Observer with Jared Kushner, MC2 with Jean-Luc Brunel and the Edge Foundation with John Brockman. Firms with other owners (Apollo, Valar Ventures) stay. Each test and profile also shows what removing the person alone would give, with those left standing, for comparison.</p>\n"
    "  <h4>The standing reading</h4>")

open(P, 'w', encoding='utf-8').write(s)
print('wealth and power added to', P)
