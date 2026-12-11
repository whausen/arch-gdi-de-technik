from pathlib import Path
from playwright.sync_api import sync_playwright
import sys, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
root=Path(__file__).resolve().parent
target=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'index.html'
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=str(target.parent)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/{target.name}'
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1500,'height':1000},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_content(target.read_text(),wait_until='load',timeout=90000);page.wait_for_function('window.GDI !== undefined',timeout=30000)
    assert page.evaluate('GDI.referencePages')==83
    assert page.locator('#book .original-sheet img').evaluate('(img)=>img.complete && img.naturalWidth>0')
    page.locator('#next').click();assert page.evaluate('GDI.getState().page')==2
    page.evaluate('GDI.go(12)');page.locator('[data-mode="editor"]').click()
    original=page.locator('#markdown').input_value();assert '1 Einführung' in original
    page.locator('#markdown').fill(original+'\n\n**TESTSATZ** für den aktuellen Entwurf.\n');page.wait_for_timeout(300)
    assert page.locator('#livePreview').get_by_text('TESTSATZ',exact=True).is_visible()
    page.screenshot(path='/mnt/data/editor-screenshot.png',full_page=False)
    page.locator('[data-mode="review"]').click();assert page.locator('#reviews').get_by_text('TESTSATZ',exact=False).count()>0
    page.locator('#reviews button',has_text='Annehmen').first.click();assert page.locator('#reviews').get_by_text('angenommen',exact=False).count()>0
    page.locator('#comment').fill('Testkommentar');page.locator('#addComment').click();assert page.locator('#comments').get_by_text('Testkommentar').count()==1
    page.locator('#reviews button',has_text='Ablehnen').first.click();assert page.evaluate('GDI.getState().changed')==0
    page.locator('[data-mode="editor"]').click();page.locator('#livePreview .visual-editable').first.click();page.locator('#livePreview .visual-editable').first.fill('1 Einführung – TEST');page.locator('#markdown').click();assert 'Einführung – TEST' in page.locator('#markdown').input_value()
    page.locator('#save').click();assert 'Einführung – TEST' in page.evaluate('GDI.getState().draft[11]')
    page.locator('[data-mode="download"]').click();page.locator('#checkAccess').click();print('Access check:',page.locator('#accessResult').inner_text()[:250]);
    with page.expect_download() as dl: page.locator('#exportMd').click()
    assert dl.value.suggested_filename=='index.md'; print('Markdown download:',dl.value.suggested_filename)
    # Make printable proof from modified source; exercise PDF output including change marks.
    page.evaluate('GDI.setPageMarkdown(12, GDI.getState().draft[11]+"\\n\\nTESTSATZ für die PDF-Ausgabe.\\n")')
    page.evaluate('GDI.preparePrint(true,true)');page.emulate_media(media='print');page.pdf(path='/mnt/data/GDI-DE-Test-Entwurf-Aenderungen.pdf',print_background=True,prefer_css_page_size=True,tagged=True,outline=True)
    page.evaluate('GDI.preparePrint(false,false)');page.pdf(path='/mnt/data/GDI-DE-Test-Entwurf.pdf',print_background=True,prefer_css_page_size=True,tagged=True,outline=True)
    print('Browser errors:',errors);assert not errors,errors
    browser.close()
