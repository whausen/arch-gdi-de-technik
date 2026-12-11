#!/usr/bin/env python3
"""Validate the editorial source, optionally apply the existing editor's numbering."""
import argparse, collections, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from check_release import pages, report
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent

def validate(md, allow_new=False):
    ids=re.findall(r'<a id="([^"\s]+)"',md)
    dup=[k for k,v in collections.Counter(ids).items() if v>1]
    missing=set(re.findall(r'\]\(#([^\s)]+) "gdi-xref(?:-page)?"\)',md))-set(ids)
    errors=[]
    if dup: errors.append('Doppelte Anker: '+', '.join(dup))
    if missing: errors.append('Fehlende Verweisanker: '+', '.join(sorted(missing)))
    depth=0
    for token in re.findall(r'<!-- gdi-box-(start|end)\b',md):
        depth+=1 if token=='start' else -1
        if depth<0: errors.append('Kastenende ohne Anfang');break
    if depth: errors.append('Kastenmarker nicht ausgeglichen')
    if not allow_new and re.search(r'^(?:#{2,5}\s+NEU\s|\*?(?:Abbildung|Tabelle) NEU:)',md,re.M): errors.append('Neue Gliederung noch nicht nummeriert: --renumber ausführen')
    if errors: raise ValueError('\n'.join(errors))

def main():
    p=argparse.ArgumentParser();p.add_argument('--renumber',action='store_true'); a=p.parse_args()
    pages(ROOT); src=ROOT/'index.md'; md=src.read_text();validate(md,a.renumber)
    with tempfile.TemporaryDirectory() as tmp:
        html=Path(tmp)/'editor.html'
        subprocess.run([sys.executable,str(ROOT/'build.py'),'--output',str(html)],check=True)
        with sync_playwright() as pw:
            opts={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage']}
            if os.getenv('CHROMIUM_PATH'):opts['executable_path']=os.environ['CHROMIUM_PATH']
            browser=pw.chromium.launch(**opts); page=browser.new_page(); errors=[]
            page.on('pageerror',lambda e: errors.append(str(e)))
            page.set_content(html.read_text(),wait_until='domcontentloaded',timeout=120000)
            page.wait_for_function('window.GDI !== undefined',timeout=30000)
            if a.renumber:
                if not page.evaluate('GDI.renumberDocument()'): raise RuntimeError('Nummerierung fehlgeschlagen')
                md=page.evaluate('GDI.getMarkdown()');validate(md)
            r=page.evaluate('GDI.xrefReport()');browser.close()
            if errors:raise RuntimeError(errors)
            if r['missing']:raise ValueError('Nicht auflösbare Verweise: '+json.dumps(r['missing'],ensure_ascii=False))
    if a.renumber: src.write_text(md);pages(ROOT)
    print(f"Struktur OK: {len(r['refs'])} Verweise, {len(r['targets'])} Ziele")
    print(json.dumps(report(ROOT)['coverage'],ensure_ascii=False));print('Fehlende Sprach-/Audiodaten:',len(report(ROOT)['missing']))
if __name__=='__main__':main()
