"""The Israel Architecture library: book mode for the Israel simulation.
Each simulation chapter is a volume. Volumes with written text live in book/part1/<chapter>/*.html;
every other chapter appears on the shelf as "in preparation" and opens in the simulation.
Injects tools/book_block.html into index.html (idempotent).
Usage: python3 tools/embed_book.py [index.html]"""
import json, os, re, sys
IDX = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(IDX, encoding='utf-8').read()
CH = json.loads(re.search(r'window\.CHAPTERS = (\[.*?\]);\n', s, re.S).group(1))
SC = {x['id']: x for x in json.loads(re.search(r'<script id="scenedata" type="application/json">(.*?)</script>', s, re.S).group(1))}

def read(p):
    return open(p, encoding='utf-8').read().strip() if os.path.exists(p) else ''

def section(cid, sid):
    t = read(os.path.join(ROOT, 'book', 'part1', cid, sid + '.html'))
    if not t: return None
    m = re.match(r'\s*<h2>(.*?)</h2>\s*', t, re.S)
    return {'s': sid, 'h': re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else sid, 'html': t[m.end():] if m else t}

def sections_for(cid, order):
    """A chapter's sections. If book/part1/<cid>/_manifest.json exists (the deep rebuild), it sets the order,
    each section's main scene and the other scenes it draws on; otherwise one section per scene in simulation order."""
    mp = os.path.join(ROOT, 'book', 'part1', cid, '_manifest.json')
    if not os.path.exists(mp):
        return [x for x in (section(cid, sid) for sid in order) if x]
    out = []
    for m in json.load(open(mp, encoding='utf-8'))['sections']:
        x = section(cid, m['s'])
        if not x: continue
        if m.get('scene') and m['scene'] != m['s']: x['scene'] = m['scene']
        if m.get('draws'): x['draws'] = [d for d in m['draws'] if d in SC]
        out.append(x)
    return out

# sources found by the library's own research: book/research/*.json -> {key: [url, label]}
CITES = {}
for fn in sorted(os.listdir(os.path.join(ROOT, 'book', 'research'))) if os.path.isdir(os.path.join(ROOT, 'book', 'research')) else []:
    if fn.endswith('.json'):
        for e in json.load(open(os.path.join(ROOT, 'book', 'research', fn), encoding='utf-8')).get('entries', []):
            for c in e.get('sources', []):
                CITES[c['key']] = [c['url'], c['label']]

def span(ids):
    lo = hi = None; bce = None
    for sid in ids:
        y = str(SC.get(sid, {}).get('yr', ''))
        b = re.search(r'(\d+)\s*BCE', y, re.I)
        if b: bce = b.group(1)
        for v in re.findall(r'\b(1[0-9]\d\d|20\d\d)\b', y):
            v = int(v); lo = v if lo is None or v < lo else lo; hi = v if hi is None or v > hi else hi
    a = (bce + ' BCE') if bce else lo
    if a is None: return ''
    return '%s–%s' % (a, hi) if hi and str(hi) != str(a) else str(a)

def split_name(n):
    i = n.find(' — ')
    return (n[:i], n[i + 3:]) if i > 0 else (n, '')

# ---- Volume I: The Baseline (every scene before the Road to 1948), grouped into chapters ----
BASE = [
  ('Getting Your Bearings', "Before the history, the ground rules: how this book weighs evidence, where the places in the story are, who the Palestinians are in law today, and what the most argued-over words actually mean.", ['sk_s00', 'pr_s01', 'pr_s02', 'pr_s03']),
  ('The Land Before the State', "Three thousand years in brief, the Ottoman province that was named, counted and governed, and two peoples whose histories in this land are both real.", ['ah_s01', 's00h', 's00i']),
  ('Words and Names', "Where “Semitic” and “antisemitism” came from, how a word can be used to stop a question, and what the names and symbols at the center of this story actually say.", ['s00b', 's00b0', 's00b1', 's00f', 's00g', 's00d']),
  ('Peoples and Traditions', "The Jewish lineages, the difference between a religion and a political movement, the long record of dissent from within, the Christian argument over one verse, and centuries of coexistence.", ['s00b2', 's00c', 's00b3', 'gx_s05', 's00e']),
  ('Two Displacements', "Two great movements of people in the middle of the twentieth century, and why they were not one even exchange.", ['s00e2', 's00e3']),
  ('How the Story Is Told', "Who shapes what most people learn about this history: classrooms, coordinated campaigns, platform rules, and the historians themselves.", ['s00a', 's00a3', 's00a2', 'hd_s01']),
]
ch01 = next(c for c in CH if c['id'] == 'ch01')['scenes']
grouped = [x for g in BASE for x in g[2]]
missing = [x for x in ch01 if x not in grouped]
assert not missing, 'Baseline scenes not placed in a chapter: %s' % missing
base_chapters = []
_bm = os.path.join(ROOT, 'book', 'part1', 'ch01', '_manifest.json')
_bman = json.load(open(_bm, encoding='utf-8')) if os.path.exists(_bm) else None
DEEP_BASE = bool(_bman and 'chapters' in _bman and any(os.path.exists(os.path.join(ROOT, 'book', 'part1', 'ch01', x['s'] + '.html')) and x['s'].startswith('ch01_') for c in _bman['chapters'] for x in c['sections']))
if DEEP_BASE:  # the deep rebuild: chapters, order and drawn scenes come from the manifest
    for i, bc in enumerate(_bman['chapters']):
        secs = []
        for m in bc['sections']:
            x = section('ch01', m['s'])
            if not x: continue
            if m.get('scene') and m['scene'] != m['s']: x['scene'] = m['scene']
            if m.get('draws'): x['draws'] = [d for d in m['draws'] if d in SC]
            secs.append(x)
        intro = read(os.path.join(ROOT, 'book', 'part1', 'ch01', '_intro_%s.html' % bc['id'])) or '<p>' + bc.get('intro', '') + '</p>'
        base_chapters.append({'id': bc['id'], 'label': 'Chapter %d' % (i + 1), 'title': bc['title'], 'span': '', 'intro': intro, 'outro': '', 'sections': secs})
for i, (title, intro, ids) in enumerate([] if DEEP_BASE else BASE):
    secs = [x for x in (section('ch01', sid) for sid in ids) if x]
    base_chapters.append({'id': 'base%d' % (i + 1), 'label': 'Chapter %d' % (i + 1), 'title': title, 'span': '', 'intro': '<p>' + intro + '</p>', 'outro': '', 'sections': secs})
# ---- Baseline, last chapter: The Lines You've Heard (claims checked, with links to where the full record lives) ----
CH_OF = {sid: c['id'] for c in CH for sid in c['scenes']}
def roman(n):
    out = ''
    for v, r in ((50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v: out += r; n -= v
    return out
DRAWN = {}  # scenes from other chapters that a written volume now tells in full
for _cid in ['ch01'] + ['rd%d' % i for i in range(7)]:
    _mp = os.path.join(ROOT, 'book', 'part1', _cid, '_manifest.json')
    if os.path.exists(_mp):
        _mj = json.load(open(_mp, encoding='utf-8'))
        for _m in _mj.get('sections') or [x for c in _mj.get('chapters', []) for x in c['sections']]:
            for _d in _m.get('draws', []): DRAWN.setdefault(_d, _cid)
def volume_label(sid):
    cid = DRAWN.get(sid) if CH_OF.get(sid) not in ('ch01',) and not str(CH_OF.get(sid, '')).startswith('rd') and sid in DRAWN else CH_OF.get(sid)
    if cid == 'ch01': return 'Volume I, The Baseline', True
    if cid and cid.startswith('rd'): return 'Volume II, The Road to 1948', True
    n = 3
    for c in CH:
        if c['id'] in ('ch01',) or c['id'].startswith('rd') or not c['scenes']: continue
        if c['id'] == cid: return 'Volume %s, %s' % (roman(n), split_name(c['name'])[0]), False
        n += 1
    return 'the simulation', False
VCLS = {'False': 'f', 'Misleading': 'm', 'Half true': 'h', 'True, with limits': 't', "Depends on what's said": 'd', 'Unsupported': 'u', 'False, aimed the other way': 'o'}
plan_p = os.path.join(ROOT, 'book', 'lines', 'plan.json')
if os.path.exists(plan_p):
    plan = json.load(open(plan_p, encoding='utf-8'))
    secs = []
    for ti, th in enumerate(plan['themes']):
        h = '<p class="first">' + th.get('intro', '') + '</p>'
        if all(c.get('moved') for c in th['claims']): continue  # theme now told in full in a street chapter
        for c in th['claims']:
            if c.get('moved'): continue
            body = read(os.path.join(ROOT, 'book', 'lines', 'entries', c['id'] + '.html'))
            if not body: continue
            more = []; prep = False
            for sid in c['scenes'][:2]:
                if sid not in SC: continue
                vl, ready = volume_label(sid); prep = prep or not ready
                more.append('[scene:%s|%s: %s]' % (sid, vl, SC[sid]['t'].split(' — ')[0]))
            if prep: more[-1] += ' <span class="ln-prep">(%s in preparation; opens in the simulation for now)</span>' % ('volume' if all(not volume_label(x)[1] for x in c['scenes'][:2] if x in SC) else 'one volume')
            h += ('<div class="bk-line" id="ln-%s"><p class="ln-q">%s</p><span class="ln-v ln-%s">%s</span>%s<p class="ln-more"><span>Read more</span> %s</p></div>'
                  % (c['id'], c['claim'], VCLS.get(c['verdict'], 'd'), c['verdict'], body, ' · '.join(more)))
        secs.append({'s': 'lines_%d' % (ti + 1), 'h': th['title'], 'html': h})
    if secs: base_chapters.append({'id': 'base_lines', 'label': 'Chapter %d' % (len(base_chapters) + 1), 'title': "The Lines You've Heard", 'span': 'A field guide to the claims repeated most online',
        'intro': "<p>You now have the ground under the story. This chapter is a field guide to the lines you will meet in comment sections, posts and arguments. Each one is checked briefly against the record, with a verdict and a pointer to the volume that holds the full account; lines already checked at full length in the street chapters before this one are not repeated here. The same standard applies to every line, including the ones aimed at Jews.</p>",
        'outro': '', 'sections': secs})
base_chapters[-1]['outro'] = read(os.path.join(ROOT, 'book', 'part1', 'ch01', '_outro.html'))
base_chapters[-1]['outroTitle'] = 'What the Baseline establishes'

# ---- Volume II: The Road to 1948, in stages ----
STAGES = [('rd0', 'Prelude', 'The Board Before the Game', '1694–1896'), ('rd1', 'Stage One', 'Conceive', '1896–1917'), ('rd2', 'Stage Two', 'Secure', '1917–1922'),
          ('rd3', 'Stage Three', 'Build', '1922–1936'), ('rd4', 'Stage Four', 'Pivot to America', '1936–1945'), ('rdh', 'Beside Stage Four', 'The Money Myth and the Holocaust', '1914–1945'), ('rd5', 'Stage Five', 'Execute', '1945–1948'),
          ('rd6', 'Stage Six', 'Consolidate and Account', '1948–1950s'), ('rdpv', 'From the Land', 'The Same Road, Seen From the Land', '1882–1949'), ('rda', 'Stage Seven', 'What the Founding Set in Motion', '1949–2026'), ('rdf', 'The Ledger', 'What It Cost, and Who Paid', '1882–2026'), ('rd7', 'Appendix One', 'The Map and the Tests', 'Measuring the record'), ('rd8', 'Appendix Two', 'The Other Homelands', '1891–1948'), ('rdc', 'Appendix Three', 'The Architecture in Code', 'Code and diagrams')]
road = []
for cid, label, title, sp in STAGES:
    order = next((c for c in CH if c['id'] == cid), {'scenes': []})['scenes']
    road.append({'id': cid, 'label': label, 'title': title, 'span': sp, 'intro': read(os.path.join(ROOT, 'book', 'part1', cid, '_intro.html')),
                 'outro': read(os.path.join(ROOT, 'book', 'part1', cid, '_outro.html')), 'outroTitle': {'rd7': 'What the map shows', 'rd8': 'What the other homelands show', 'rdpv': 'What the land saw', 'rda': 'What the founding set in motion', 'rdc': 'What the code shows', 'rdh': 'What the record shows', 'rdf': 'What the ledger shows'}.get(cid) or 'What this stage built',
                 'sections': sections_for(cid, order)})

# ---- Volume III: The Cold War Architecture, in stages (book/plan/volumes.json) ----
VOLS = json.load(open(os.path.join(ROOT, 'book', 'plan', 'volumes.json'), encoding='utf-8'))
cw = VOLS['cold_war']
cold = []
for st in cw['stages']:
    cold.append({'id': st['id'], 'label': st['label'], 'title': st['title'], 'span': st['span'], 'intro': read(os.path.join(ROOT, 'book', 'part1', st['id'], '_intro.html')),
                 'outro': read(os.path.join(ROOT, 'book', 'part1', st['id'], '_outro.html')),
                 'outroTitle': 'What this stage built' if st['id'] != 'cw6' else 'What the Cold War built',
                 'sections': sections_for(st['id'], [])})

# ---- Volume IV: The Divine 3+1, in parts (book/plan/volumes.json); only parts with written sections appear ----
dv = VOLS.get('divine')
divine = []
if dv:
    for st in dv['stages']:
        secs = sections_for(st['id'], [])
        if not secs: continue
        divine.append({'id': st['id'], 'label': st['label'], 'title': st['title'], 'span': st['span'],
                       'intro': read(os.path.join(ROOT, 'book', 'part1', st['id'], '_intro.html')),
                       'outro': read(os.path.join(ROOT, 'book', 'part1', st['id'], '_outro.html')),
                       'outroTitle': 'What this part established', 'sections': secs})

books = [
  {'id': 'baseline', 'vol': 1, 'status': 'ready', 'title': 'The Baseline', 'subtitle': 'The Ground Before the Flag', 'span': 'Antiquity to today', 'eraKey': -3000, 'unit': 'chapters',
   'intro': read(os.path.join(ROOT, 'book', 'part1', 'ch01', '_intro.html')), 'chapters': base_chapters, 'first': ch01[0]},
  {'id': 'road1948', 'vol': 2, 'status': 'ready', 'title': 'The Road to 1948', 'subtitle': 'The Stages That Built a State', 'span': '1694–2026', 'unit': 'stages',
   'intro': read(os.path.join(ROOT, 'book', 'part1', 'rd_intro.html')), 'chapters': road, 'first': 'bc_s01'},
  {'id': 'coldwar', 'vol': 3, 'status': 'ready', 'title': cw['title'], 'subtitle': cw['subtitle'], 'span': '1949–1967', 'unit': 'stages',
   'intro': read(os.path.join(ROOT, 'book', 'part1', 'cw_intro.html')), 'chapters': cold, 'first': cold[0]['sections'][0]['s'] if cold[0]['sections'] else 'cw1'},
]
if divine:
    books.append({'id': 'divine', 'vol': 4, 'status': 'ready', 'title': dv['title'], 'subtitle': dv['subtitle'], 'span': dv['span'], 'unit': 'parts', 'total': dv.get('parts_total'),
                  'intro': read(os.path.join(ROOT, 'book', 'part1', 'dv_intro.html')), 'chapters': divine, 'first': divine[0]['sections'][0]['s']})
# ---- Thematic volumes that take a simulation chapter's place on the shelf (volumes.json: 'slot': '<chapter id>') ----
SLOTTED = {}
ABSORBED = {c for v in VOLS.values() if isinstance(v, dict) for c in v.get('absorbs', [])}   # chapters merged into a written volume leave the shelf
PLANNED = {p['host']: p for p in VOLS.get('_planned', []) if p.get('host')}   # planned (unwritten) volumes that merge several simulation chapters under one title
HOSTLESS = [p for p in VOLS.get('_planned', []) if not p.get('host')]   # planned volumes with no chapter of their own: shown after p['after'], drawing on the scenes listed in p['scenes']
ABSORBED |= {c for p in PLANNED.values() for c in p.get('merge', [])}
SERIES = []   # volumes.json 'series': separate series shelved after The Israel Architecture, numbered by 'book'
AFTER = {}   # volumes.json 'after': '<chapter id>' places a volume right after that chapter (or the volume slotted into it), without replacing anything
for key, v in VOLS.items():
    if not isinstance(v, dict) or not (v.get('slot') or v.get('after')): continue
    parts = []
    for st in v['stages']:
        secs = sections_for(st['id'], [])
        if not secs: continue
        parts.append({'id': st['id'], 'label': st['label'], 'title': st['title'], 'span': st['span'],
                      'intro': read(os.path.join(ROOT, 'book', 'part1', st['id'], '_intro.html')),
                      'outro': read(os.path.join(ROOT, 'book', 'part1', st['id'], '_outro.html')),
                      'outroTitle': 'What this part established', 'sections': secs})
    if parts and v.get('series'):
        SERIES.append({'id': key, 'status': 'ready', 'title': v['title'], 'subtitle': v['subtitle'], 'span': v['span'], 'unit': 'parts', 'total': v.get('parts_total') or len(v['stages']), 'ser': v['series'], 'vol': v['book'],
                       'intro': read(os.path.join(ROOT, 'book', 'part1', v.get('intro', key + '_intro.html'))), 'chapters': parts, 'first': parts[0]['sections'][0]['s']})
    elif parts:
        (AFTER.setdefault(v['after'], []).append if v.get('after') else (lambda x, k=v.get('slot'): SLOTTED.__setitem__(k, x)))({'id': key, 'status': 'ready', 'title': v['title'], 'subtitle': v['subtitle'], 'span': v['span'], 'unit': 'parts', 'total': v.get('parts_total') or len(v['stages']),
                              'intro': read(os.path.join(ROOT, 'book', 'part1', v.get('intro', key + '_intro.html'))), 'chapters': parts, 'first': parts[0]['sections'][0]['s']})
done = {'ch01', 'rd0', 'rd1', 'rd2', 'rd3', 'rd4', 'rd5', 'rd6', 'ch05'}
vol = 5 if divine else 4
for c in CH:
    if c['id'] in done or c['id'] in ABSORBED or not c['scenes']: continue
    if c['id'] in SLOTTED:
        b = dict(SLOTTED[c['id']]); b['vol'] = vol; books.append(b); vol += 1
        for x in AFTER.get(c['id'], []): b = dict(x); b['vol'] = vol; books.append(b); vol += 1
        continue
    t, sub = split_name(c['name'])
    scs = list(c['scenes'])
    pl = PLANNED.get(c['id'])
    if pl:
        t, sub = pl['title'], pl['subtitle']
        for m in pl.get('merge', []):
            mc = next((x for x in CH if x['id'] == m), None)
            if mc: scs += mc['scenes']
    books.append({'id': c['id'], 'vol': vol, 'status': 'preparing', 'title': t, 'subtitle': sub, 'span': span(scs), 'count': len(scs), 'first': c['scenes'][0],
                  'priority': (pl or {}).get('priority'), 'keywords': ' '.join(SC[x]['t'] for x in scs if x in SC)})
    vol += 1
    for x in AFTER.get(c['id'], []): b = dict(x); b['vol'] = vol; books.append(b); vol += 1
    for pl in [h for h in HOSTLESS if h.get('after') == c['id']]:
        scs = [x for x in pl['scenes'] if x in SC]
        books.append({'id': pl['key'], 'vol': vol, 'status': 'preparing', 'title': pl['title'], 'subtitle': pl['subtitle'], 'span': span(scs), 'count': len(scs), 'first': scs[0],
                      'priority': pl.get('priority'), 'keywords': ' '.join(SC[x]['t'] for x in scs)})
        vol += 1

books += sorted(SERIES, key=lambda b: b['vol'])

# ---- Translated editions (book/i18n/<lang>/): hidden from the shelf, opened from the language choice on a volume's downloads ----
def translated(src, lang, cfg):
    """cfg: 'meta' (file), 'myth' (file), 'svgs' (English SVGs file), 'svgmap' (optional file of en->tr strings),
    'sec'(chapter id) -> folder of its sections, 'intro'(chapter id, index) -> path, 'outro'(chapter id, index, last) -> path, 'book_intro' path.
    Paths are relative to book/i18n/<lang>/ and have no .html."""
    D = os.path.join(ROOT, 'book', 'i18n', lang)
    A = os.path.join(ROOT, 'book', 'i18n', 'ar')  # the English sources and SVGs extracted for translation are shared, under ar/
    J = lambda f: json.load(open(os.path.join(D, f) if os.path.exists(os.path.join(D, f)) else os.path.join(A, f), encoding='utf-8')) if f and (os.path.exists(os.path.join(D, f)) or os.path.exists(os.path.join(A, f))) and not (f.startswith(('myth_', 'svg_road_')) and not os.path.exists(os.path.join(D, f))) else {}
    meta, myth, svgs = J(cfg['meta']), J(cfg['myth']), J(cfg['svgs'])
    smap = dict(meta.get('svg', {})); smap.update(J(cfg.get('svgmap')))
    tw = sorted(smap.items(), key=lambda kv: -len(kv[0]))
    def svg(key):
        t = svgs.get(key, '')
        for en, tr in tw:
            e = re.escape(en)
            t = re.sub(r'>(\s*)' + e + r'(\s*)<', lambda m: '>' + m.group(1) + tr + m.group(2) + '<', t)
            t = re.sub(r'((?:aria-label|title)=")' + e + '"', lambda m: m.group(1) + tr + '"', t)
        return t
    ids = {x['s'] for c in src['chapters'] for x in c['sections']}
    pre = lang + '__'
    def fix(h):
        h = re.sub(r'<!--SVG:([A-Za-z0-9_]+)-->', lambda m: svg(m.group(1)), h or '')
        return re.sub(r'\[scene:([^|\]]+)', lambda m: '[scene:' + (pre + m.group(1) if m.group(1) in ids else m.group(1)), h)
    def rd(rel):
        return read(os.path.join(D, rel + '.html')) if rel else ''
    missing = [x['s'] for c in src['chapters'] for x in c['sections'] if not rd(cfg['sec'](c['id']) + '/' + x['s'])]
    if missing:
        print('  %s edition of %s incomplete, %d sections missing (first: %s); not built' % (lang, src['id'], len(missing), missing[0])); return None
    chs = []; MC = meta.get('chapters', {}); n = len(src['chapters'])
    for k, c in enumerate(src['chapters']):
        secs = []
        for x in c['sections']:
            t = rd(cfg['sec'](c['id']) + '/' + x['s']); m = re.match(r'\s*<h2>(.*?)</h2>\s*', t, re.S)
            y = {'s': pre + x['s'], 'scene': x.get('scene') or x['s'], 'h': re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else x['h'], 'html': fix(t[m.end():] if m else t)}
            if x['s'] in myth: y['myth'] = {'tld': myth[x['s']]['tld'], 'rec': fix(myth[x['s']]['rec'])}
            secs.append(y)
        mc = MC.get(c['id'], {}); mc = {'title': mc} if isinstance(mc, str) else mc
        ch = {'id': pre + c['id'], 'label': mc.get('label') or 'الفصل %d' % (k + 1), 'title': mc.get('title', c['title']), 'span': mc.get('span', c.get('span', '')),
              'intro': fix(rd(cfg['intro'](c['id'], k))), 'outro': fix(rd(cfg['outro'](c['id'], k, k == n - 1))), 'sections': secs}
        if ch['outro']: ch['outroTitle'] = mc.get('outroTitle') or (meta['book'].get('outroTitle', '') if k == n - 1 else '')
        chs.append(ch)
    b = dict(src); b.update({'id': src['id'] + '-' + lang, 'lang': lang, 'dir': 'rtl' if lang == 'ar' else 'ltr', 'hidden': True, 'orig': src['id'],
              'title': meta['book']['title'], 'subtitle': meta['book']['subtitle'], 'span': meta['book']['span'],
              'intro': fix(rd(cfg['book_intro'])), 'chapters': chs, 'first': pre + src['chapters'][0]['sections'][0]['s']})
    return b
TRANS = {}
CFG = {('baseline', 'ar'): {'meta': 'meta.json', 'myth': 'myth_ar.json', 'svgs': 'svgs_en.json', 'sec': lambda c: 'ch01',
                            'intro': lambda c, k: 'ch01/_intro_' + c, 'outro': lambda c, k, last: 'ch01/_outro' if last else '', 'book_intro': 'ch01/_intro'},
       ('road1948', 'ar'): {'meta': 'meta_road.json', 'myth': 'myth_road_ar.json', 'svgs': 'svgs_road_en.json', 'svgmap': 'svg_road_ar.json', 'sec': lambda c: c,
                            'intro': lambda c, k: c + '/_intro', 'outro': lambda c, k, last: c + '/_outro', 'book_intro': '_book/rd_intro'},
       ('baseline', 'es'): {'meta': 'meta.json', 'myth': 'myth_es.json', 'svgs': 'svgs_en.json', 'sec': lambda c: 'ch01',
                            'intro': lambda c, k: 'ch01/_intro_' + c, 'outro': lambda c, k, last: 'ch01/_outro' if last else '', 'book_intro': 'ch01/_intro'},
       ('road1948', 'es'): {'meta': 'meta_road.json', 'myth': 'myth_road_es.json', 'svgs': 'svgs_road_en.json', 'svgmap': 'svg_road_es.json', 'sec': lambda c: c,
                            'intro': lambda c, k: c + '/_intro', 'outro': lambda c, k, last: c + '/_outro', 'book_intro': '_book/rd_intro'}}
for b0 in list(books):
    for (bid, lg), cfg in CFG.items():
        if b0['id'] != bid: continue
        tb = translated(b0, lg, cfg)
        if tb: books.append(tb); TRANS.setdefault(bid, []).append(lg); print('  %s edition of %s: %d chapters, %d sections' % (lg, b0['title'], len(tb['chapters']), sum(len(c['sections']) for c in tb['chapters'])))
for b0 in books:
    if TRANS.get(b0['id']): b0['langs'] = TRANS[b0['id']]
import datetime
lib = {'edition': datetime.date.today().strftime('%B %Y'), 'author': 'Ron Hernandez', 'cites': CITES, 'title': 'The Israel Architecture', 'tagline': 'A library of the documented record, in reading order. Every volume ties each claim to its source.',
       'note': 'The documented record, told in order, with every claim tied to its source. Tap a note number to see it, a name in a figure for its detail, or the + button for contents, bookmarks and notes.',
       'books': books}
payload = json.dumps(lib, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
# the same payload, byte for byte, for the future site (export/library.json; '<\\/' is a valid JSON escape)
os.makedirs(os.path.join(ROOT, 'export'), exist_ok=True)
open(os.path.join(ROOT, 'export', 'library.json'), 'w', encoding='utf-8').write(payload)

def inline_asset(name):
    t = open(os.path.join(ROOT, 'tools', name), encoding='utf-8').read().strip()
    assert '</script' not in t.lower() and '</style' not in t.lower(), name + ' must not close its own tag'
    return t
block = open(os.path.join(ROOT, 'tools', 'book_block.html'), encoding='utf-8').read().strip()
for ph, name in (('/*__CHARTS_CSS__*/', 'charts.css'), ('/*__CHARTS_JS__*/', 'charts.js')):
    assert block.count(ph) == 1, 'placeholder %s missing from book_block.html' % ph
    block = block.replace(ph, inline_asset(name))
block = block.replace('__BOOK_JSON__', payload) + '\n'
s = re.sub(r'<!--BOOK-START-->.*?<!--BOOK-END-->\n?', '', s, flags=re.S)
i = s.find('<!--UX-START-->')
if i < 0: i = s.find('<!--ELEVEN-START-->')
if i < 0: i = s.rfind('</body>')
s = s[:i] + block + s[i:]
open(IDX, 'w', encoding='utf-8').write(s)
ready = [b for b in books if b['status'] == 'ready']
print('library embedded: %d volumes (%d ready: %s), %d KB' % (len(books), len(ready), ', '.join('%s %d ch/%d sec' % (b['title'], len(b['chapters']), sum(len(c['sections']) for c in b['chapters'])) for b in ready), len(payload) // 1024))
