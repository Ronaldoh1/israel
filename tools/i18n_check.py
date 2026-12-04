#!/usr/bin/env python3
"""Check a translated section against its English source: same tag sequence, same [cite:] markers,
same [scene:id] targets, same SVG placeholders, and the target language present (ar: Arabic script; es: Spanish function words).
Usage: python3 tools/i18n_check.py ar file.html [file2.html ...]   (Volume I: files under book/i18n/<lang>/ch01)
       python3 tools/i18n_check.py ar rd1/rd1_x.html ...           (Volume II: book/i18n/<lang>/<stage>/, source in src_road/)"""
import sys,re,os
lang=sys.argv[1]; bad=0
def SRC(sub): # the English sources (SVGs replaced by placeholders) are shared by every language and live under ar/
    p=f'book/i18n/{lang}/{sub}'; return open(p if os.path.exists(p) else f'book/i18n/ar/{sub}').read()
for f in sys.argv[2:]:
    f=f.split(f'book/i18n/{lang}/')[-1]
    if '/' in f and not f.startswith('ch01/'):
        src=SRC(f'src_road/{f}'); p=f'book/i18n/{lang}/{f}'
    else:
        f=os.path.basename(f); src=SRC(f'src/{f}'); p=f'book/i18n/{lang}/ch01/{f}'
    if not os.path.exists(p): print('MISSING',f); bad+=1; continue
    out=open(p).read()
    tags=lambda s:[re.sub(r'\s+(alt|title|aria-label)="[^"]*"','',t) for t in re.findall(r'<[^>]+>',s)]
    errs=[]
    if tags(src)!=tags(out): errs.append('tag sequence differs')
    if re.findall(r'\[cite:[a-z_0-9]+\]',src)!=re.findall(r'\[cite:[a-z_0-9]+\]',out): errs.append('cite markers differ')
    if re.findall(r'\[scene:([^\]|]+)',src)!=re.findall(r'\[scene:([^\]|]+)',out): errs.append('scene targets differ')
    if lang=='ar':
        t=re.sub(r'<[^>]+>|\[[^\]]*\]','',out); ar=len(re.findall(r'[؀-ۿ]',t)); lat=len(re.findall(r'[A-Za-z]',t))
        if ar < 3*lat: errs.append(f'too little Arabic (ar {ar}, latin {lat})')
    if lang=='es':
        t=re.sub(r'<pre.*?</pre>|<code.*?</code>','',out,flags=re.S); t=re.sub(r'<[^>]+>|\[[^\]]*\]','',t).lower()
        w=re.findall(r"[a-záéíóúñü]+",t); es=sum(x in ('de','la','que','el','en','los','del','las','por','una','para','con','se','su','al','fue','como','más') for x in w)
        en=sum(x in ('the','of','and','to','that','is','was','were','with','for','which','this','from','by','it') for x in w)
        if es < 4*en: errs.append(f'too little Spanish (es {es}, en {en})')
    if errs: bad+=1; print('FAIL',f,'; '.join(errs))
    else: print('ok',f)
sys.exit(1 if bad else 0)
