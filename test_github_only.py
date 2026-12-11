"""Browser test: static editor, local persistence, read-only branch check and handoff.
No external requests or GitHub writes. Requires Playwright + Chromium.
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent
BASE='a'*40
with tempfile.TemporaryDirectory() as tmp:
    build=Path(tmp)/'index.html'
    subprocess.run([sys.executable,str(ROOT/'build.py'),'--output',str(build)],env={**os.environ,'GDI_EDITION':'draft','GDI_SOURCE_COMMIT':BASE},check=True)
    html=build.read_bytes()
    with sync_playwright() as pw:
        opts={'headless':True,'args':['--no-sandbox','--disable-dev-shm-usage']}
        if os.getenv('CHROMIUM_PATH'):opts['executable_path']=os.environ['CHROMIUM_PATH']
        browser=pw.chromium.launch(**opts)
        context=browser.new_context(accept_downloads=True)
        errors=[]
        page=context.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
        page.route('**/*',lambda r:r.abort())
        # Use a simulated browser store and API because this test also runs in offline sandboxes.
        def load(storage=None):
            mock="<script>window.__store="+json.dumps(storage or {})+";window.__head="+json.dumps(BASE)+";window.__requests=[];Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>window.__store[k]??null,setItem:(k,v)=>window.__store[k]=String(v)}});window.fetch=async (u,o={})=>{window.__requests.push([String(u),o.method||'GET']);if(String(u).includes('api.github.com/repos/whausen/arch-gdi-de-technik/commits/'))return {ok:true,json:async()=>({sha:window.__head})};throw Error('Unexpected request '+u)};</script>"
            page.set_content(html.decode().replace('<head>','<head>'+mock,1),wait_until='domcontentloaded',timeout=90000)
            page.wait_for_function('window.GDI !== undefined')
        load()
        assert page.evaluate('GDI.getState().mode')=='draft'
        assert page.locator('[data-mode="editor"]').is_hidden()
        page.locator('#testMode').click();page.evaluate('GDI.go(12)')
        old=page.locator('#markdown').input_value();page.locator('#markdown').fill(old+'\n\nTEST_GITHUB_ONLY\n');page.locator('#save').click()
        assert 'TEST_GITHUB_ONLY' in page.evaluate('GDI.getMarkdown()')
        stored=page.evaluate('window.__store');assert stored;load(stored);page.locator('#testMode').click()
        assert 'TEST_GITHUB_ONLY' in page.evaluate('GDI.getMarkdown()')
        page.locator('#githubTransfer').click();dialog=page.locator('dialog[open]')
        dialog.get_by_text('Basis stimmt zum Prüfzeitpunkt',exact=False).wait_for()
        assert dialog.get_by_role('link',name='Dateien auf GitHub hochladen').is_visible()
        assert '/upload/entwurf/4.2.0' in dialog.get_by_role('link',name='Dateien auf GitHub hochladen').get_attribute('href')
        with page.expect_download() as dl:dialog.get_by_role('button',name='Markdown herunterladen').click()
        assert dl.value.suggested_filename=='index.md'
        assert 'TEST_GITHUB_ONLY' in Path(dl.value.path()).read_text()
        page.evaluate("window.__head='"+'b'*40+"'");dialog.get_by_role('button',name='Ausgangsstand prüfen').click();dialog.get_by_text('Der Entwurfsbranch wurde inzwischen geändert.',exact=False).wait_for()
        assert dialog.get_by_role('link',name='Dateien auf GitHub hochladen').is_hidden()
        dialog.get_by_role('button',name='Schließen').click();page.locator('#endTest').click()
        assert 'TEST_GITHUB_ONLY' not in page.evaluate('GDI.getMarkdown()')
        assert not errors,errors
        requests=page.evaluate('window.__requests');assert all(m=='GET' for u,m in requests),requests
        assert not any('/api/session' in u or '/auth/' in u or '/api/draft' in u for u,m in requests)
        browser.close()
print('PASS: read-only initial draft, local editing and simulated persisted store, markdown export, current/stale HEAD check, no write or auth requests, clean exit.')
