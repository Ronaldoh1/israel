#!/usr/bin/env python3
"""The standing reading on the Epstein map (3 Dec 2026), the same principle as the 1948 map's.

On the 1948 map a letter went to Walter Rothschild for his family's standing, so under the standing reading it falls when the
family is gone, not when one member is. Here the same principle runs the other way round, for people who dealt with Epstein
for an institution: a banker on his account, a chief executive whose firm signed with him, a lab director whose lab took his
money, a lawyer at the firm that represented him. Remove the person alone and the institution's own tie stays (another banker
handles the account; this was already the model's default). Remove the institution and, under the standing reading, the ties
its people had with him in that capacity go with it, because they had them only through it.

Only people whose capacity is stated in the record (the edge label on the map) are listed; contested capacities are left out
(Ruemmler at Latham, which says Epstein was never its client; Karp at Paul Weiss, which says it was adverse to him). Default
off, labelled as an assumption. Every test shows its standing-reading figure where it differs; each listed person's profile
says in what capacity they dealt with him, and each institution's profile shows its removal under both readings.

Writes the page. Idempotent.  Usage: python3 tools/patch_standing_reading_epstein.py [epstein-network.html]"""
import os, sys, json
ROOT = os.path.join(os.path.dirname(__file__), '..')
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'epstein-network.html')
s = open(P, encoding='utf-8').read()
if 'standing_reading_dec3' in s:
    print('standing reading already in'); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)

# person -> institutions through which the record says they dealt with him
STANDING = {
 'staley': ['jpm'], 'erdoes': ['jpm'], 'cutler': ['jpm'], 'pmorris': ['jpm', 'deutsche'], 'packard': ['deutsche'],
 'collardi': ['julius_baer'], 'ariane': ['rothschild_group'], 'colom': ['rothschild_group'],
 'ito': ['mit'], 'lloyd': ['mit'], 'mit_vps': ['mit'], 'nowak': ['harvard'], 'church': ['harvard'],
 'starr': ['kirkland'], 'lefkowitz': ['kirkland'], 'weingarten': ['steptoe'],
 'cdejongh': ['financial_trust'], 'alessi': ['palm_beach'], 'rodriguez': ['palm_beach'], 'siad': ['mc2'],
 'routch': ['cbp'], 'heil': ['cbp'], 'gmartinez': ['cbp'], 'churkin': ['russia'], 'mbs': ['saudi'],
}

rep("VB = DATA.viab;",
    "VB = DATA.viab;\n"
    "/* standing_reading_dec3: people who dealt with him for an institution; under the standing reading their ties go with it */\n"
    "VB.standing = (()=>{ const ids=new Set((DATA.nodes||[]).map(n=>n.id)), S=" + json.dumps(STANDING) + ", out={};\n"
    "  for(const [p,via] of Object.entries(S)){ if(!ids.has(p)) continue; const v=via.filter(i=>ids.has(i)); if(!v.length) continue;\n"
    "    const why=(DATA.edges||[]).filter(e=>((e.f===p&&v.includes(e.t))||(e.t===p&&v.includes(e.f)))&&e.label).map(e=>e.label);\n"
    "    out[p]={via:v, why}; } return out; })();\n"
    "let vStanding = false; try{ vStanding = localStorage.getItem('ep_standing_v1')==='1'; }catch(e){}\n"
    "function vStandingRem(rem){ if(!vStanding) return rem; const r=new Set(rem); for(const [p,S] of Object.entries(VB.standing)) if(!r.has(p)&&S.via.every(i=>r.has(i))) r.add(p); return r; }")

# the rule: applied once, at the top of the score
rep("function vScore(rem0){ const rem=new Set(rem0);", "function vScore(rem0){ const rem=vStandingRem(new Set(rem0));")

# tests: figure under the standing reading where it differs
rep("vTestCache=VTESTS.map(t=>vRunScenario(t,()=>{ const R=vScore(removed); return {t, R, v:vVerdict(R.P)}; })); return vTestCache; }",
    "vTestCache=VTESTS.map(t=>vRunScenario(t,()=>{ const R=vScore(removed), o={t, R, v:vVerdict(R.P)};\n"
    "    const s0=vStanding; vStanding=true; if(vStandingRem(removed).size!==removed.size){ const R2=vScore(removed); if(Math.abs(R2.P-R.P)>=0.5) o.rs=R2; } vStanding=s0;\n"
    "    if(!s0&&o.rs===undefined) o.rs=null; return o; })); return vTestCache; }")
rep("${x.R.account!=null&&x.R.account<0.995?` · brought to account ${vPct(x.R.account)}`:''}</small></span><span class=\"vtgo\" aria-hidden=\"true\">›</span></button>`).join('');\n  vOpen(`<div class=\"kind\">Tests</div><h3 id=\"vmH\">What would have happened if…</h3>",
    "${x.R.account!=null&&x.R.account<0.995?` · brought to account ${vPct(x.R.account)}`:''}${x.rs?` · standing reading ${Math.round(x.rs.P)}% runs`:''}</small></span><span class=\"vtgo\" aria-hidden=\"true\">›</span></button>`).join('');\n  vOpen(`<div class=\"kind\">Tests</div><h3 id=\"vmH\">What would have happened if…</h3>\n  <label class=\"vtxt\" style=\"display:flex;gap:8px;align-items:flex-start\"><input type=\"checkbox\" id=\"vstanding\"${vStanding?' checked':''} style=\"margin-top:3px\"><span>Standing reading: people who dealt with him for an institution (a banker on his account, a chief executive whose firm signed with him, a lab director whose lab took his money) lose those ties when the institution is removed, because they had them only through it. An assumption, not a finding; off by default. With it off, a test shows its figure under it where it differs.</span></label>")
rep("vCard.addEventListener('click', e=>{ const sb=e.target.closest('[data-succ]');",
    "vCard.addEventListener('change', e=>{ if(e.target&&e.target.id==='vstanding'){ const before=vScore(removed).P; vStanding=e.target.checked; try{ localStorage.setItem('ep_standing_v1', vStanding?'1':'0'); }catch(_){} vTestCache=null; vInstCache={}; vRefresh(); vTestsTable(); vSignal('Standing reading '+(vStanding?'on':'off'), before); } });\n"
    "vCard.addEventListener('click', e=>{ const sb=e.target.closest('[data-succ]');")

# profiles: capacity, and an institution's removal under both readings
rep("function profile(n){\n  const q=n.qop; if(!q) return '';",
    "let vInstCache={};\n"
    "function vInst(id){ if(vInstCache[id]) return vInstCache[id]; const s0=vStanding;\n"
    "  const a=vRunScenario({ids:()=>[id]}, ()=>{ vStanding=false; return vScore(removed).P; }), b=vRunScenario({ids:()=>[id]}, ()=>{ vStanding=true; return vScore(removed).P; });\n"
    "  vStanding=s0; return vInstCache[id]={a,b}; }\n"
    "function vStandingLines(id){ let h=''; const S=VB.standing[id];\n"
    "  if(S) h+=`<dt>In what capacity</dt><dd>Dealt with him through ${S.via.map(i=>esc((N.get(i)||{}).name||i)).join(' and ')}${S.why.length?': '+S.why.map(esc).join('; '):''}. Under the standing reading these ties go if ${S.via.length>1?'those are':'it is'} removed.</dd>`;\n"
    "  const ppl=Object.entries(VB.standing).filter(([p,x])=>x.via.includes(id)).map(([p])=>p);\n"
    "  if(ppl.length){ const c=vInst(id); h+=`<dt>Its people's ties</dt><dd>${ppl.map(p=>esc((N.get(p)||{}).name||p)).join(', ')} dealt with him through it. Removed: ${Math.round(c.a)}% runs${Math.round(c.b)!==Math.round(c.a)?`; ${Math.round(c.b)}% under the standing reading, with their ties gone too`:'; the same under the standing reading'}.</dd>`; }\n"
    "  return h; }\n"
    "function profile(n){\n  const q=n.qop; if(!q) return '';")
rep("  if(q.whatif) h+=`<dt>If removed</dt>", "  h+=vStandingLines(n.id);\n  if(q.whatif) h+=`<dt>If removed</dt>")

# explainer
rep("  <h4>7. The verdict</h4>",
    "  <h4>The standing reading</h4>\n"
    "  <p class=\"vtxt\">Some people dealt with him for an institution: a banker on his account, a chief executive whose firm signed with him, a lab director whose lab took his money, a lawyer at the firm that represented him. Remove one of them alone and the institution's own tie stays, because another banker or partner would have handled it. The standing reading, a switch in the tests panel, adds the other half: remove the institution and the ties its people had with him in that capacity go too, because they had them only through it. It is the same principle the Road to 1948 map applies to the Balfour Declaration, which went to Walter Rothschild for his family's standing. ${Object.keys(VB.standing).length} people are listed, each only where the record states the capacity; contested ones are left out (Ruemmler at Latham, which says Epstein was never its client; Karp at Paul Weiss, which says it was adverse to him). It is an assumption, labelled as one.</p>\n"
    "  <h4>7. The verdict</h4>")

open(P, 'w', encoding='utf-8').write(s)
print('standing reading added to', P)
