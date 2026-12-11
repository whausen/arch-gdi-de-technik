#!/usr/bin/env python3
"""Two-pass Chromium export with checked TOC page numbers and PDF destinations."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import pymupdf as fitz
import argparse, os, subprocess, sys, tempfile
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser();parser.add_argument('--out',default='site');parser.add_argument('--markdown',type=Path,help='Optional locally edited/exported index.md');args=parser.parse_args()
out=Path(args.out).resolve();out.mkdir(parents=True,exist_ok=True)
from pdf_export import export_bytes

def export(page,name,changed=False):
    lang=page.locator('#language').input_value()
    (out/name).write_bytes(export_bytes(page,changed,False,lang))
with tempfile.TemporaryDirectory() as tmp:
    html=Path(tmp)/'book.html'
    subprocess.run([sys.executable,str(root/'build.py'),'--standalone','--omit-audio','--output',str(html)],check=True)
    with sync_playwright() as p:
        opts={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage']}
        if os.environ.get('CHROMIUM_PATH'):opts['executable_path']=os.environ['CHROMIUM_PATH']
        browser=p.chromium.launch(**opts)
        page=browser.new_page();errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
        page.set_content(html.read_text(),wait_until='load',timeout=120000)
        page.wait_for_function('window.GDI !== undefined',timeout=30000)
        if args.markdown:page.evaluate('md=>GDI.importMarkdown(md)',args.markdown.read_text())
        for changed,name in [(False,'Entwurf.pdf'),(True,'Entwurf-mit-Aenderungen.pdf')]:
            export(page,name,changed)
        for lang in ['en','fr']:
            if page.evaluate('(l)=>GDI.translationComplete(l)',lang):
                page.evaluate('(l)=>GDI.setLanguage(l)',lang)
                export(page,f'Entwurf-{lang}.pdf')
        browser.close()
        if errors:raise RuntimeError(errors)
print('PDF files generated in',out)
