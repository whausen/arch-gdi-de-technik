#!/usr/bin/env python3
"""Generate GitHub Pages HTML from the one Markdown source. --standalone embeds all assets."""
from pathlib import Path
import argparse, base64, json, hashlib, mimetypes, os
from check_release import report
p=argparse.ArgumentParser();p.add_argument('--standalone',action='store_true');p.add_argument('--omit-audio',action='store_true');p.add_argument('--published-pdfs',action='store_true');p.add_argument('--embed-pdfs',action='store_true');p.add_argument('--output',default='index.html');args=p.parse_args()
root=Path(__file__).resolve().parent
md=(root/'index.md').read_text();ref=json.loads((root/'reference.json').read_text());assets={}
for f in sorted([*(root/'assets/images').glob('*'),*(root/'assets/pages').glob('*'),*(root/'original').glob('*.pdf'),*(root/'generated').glob('*.mp3')]):
    if args.omit_audio and f.suffix=='.mp3': continue
    rel=f.relative_to(root).as_posix()
    assets[rel]='data:'+str(mimetypes.guess_type(f.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(f.read_bytes()).decode() if args.standalone else rel
payload={'versions':json.loads((root/'versions.json').read_text()),'edition':os.getenv('GDI_EDITION','preview'),'sourceCommit':os.getenv('GDI_SOURCE_COMMIT',''),'figureTranslations':json.loads((root/'figure-translations.json').read_text()),'figureOverrides':json.loads((root/'figure-overrides.json').read_text()) if (root/'figure-overrides.json').exists() else {},'figureLayout':json.loads((root/'figure-layout.json').read_text()),'release':report(root),'ai':json.loads((root/'generated/results.json').read_text()),'glossary':json.loads((root/'glossary.json').read_text()),'source':md,'reference':ref['markdown'],'pages':ref['pages'],'assets':assets,'revision':hashlib.sha256(md.encode()).hexdigest()[:12],'publishedPdfs':args.published_pdfs}
# Do not expose stale audio in the browser, including changed dynamic TOC headings.
for missing in payload['release']['missing']:
    parts=missing.split(':')
    if len(parts)==3 and parts[2]=='translation':
        entry=payload['ai'].get(parts[0],{}).get(parts[1],{})
        entry.pop('markdown',None)
    if len(parts)==3 and parts[2]=='audio':
        entry=payload['ai'].get(parts[0],{}).get(parts[1],{})
        entry.pop('audio',None);entry.pop('audio_hash',None)
if args.embed_pdfs:
    payload['pdfDownloads']={f.name:'data:application/pdf;base64,'+base64.b64encode(f.read_bytes()).decode() if args.standalone else 'pdf/'+f.name for f in (root/'pdf').glob('Entwurf*.pdf')}
html=(root/'template.html').read_text();mapping={'/*APP_CSS*/':root/'app.css','/*MARKED_JS*/':root/'assets/vendor/marked.js','/*DIFF_JS*/':root/'assets/vendor/diff.js','/*APP_JS*/':root/'app.js'}
for token,f in mapping.items(): html=html.replace(token,f.read_text().replace('</script','<\\/script') if f.suffix=='.js' else f.read_text())
html=html.replace('/*APP_DATA*/',json.dumps(payload,ensure_ascii=False).replace('<','\\u003c'))
Path(args.output).write_text(html,encoding='utf-8');print(f'Generated {args.output} ({len(html):,} characters)')
