from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(Path('/mnt/data/GDI-DE-Redaktionssystem-v0.2.0.html').read_text(),wait_until='load',timeout=90000);page.wait_for_function('window.GDI !== undefined');assert page.evaluate('GDI.referencePages')==83
 page.locator('#language').select_option('en');assert page.locator('#book').get_by_text('GDI-DE Architecture – Technology',exact=True).count()==1
 page.evaluate('GDI.go(12)');assert page.locator('#book').get_by_text('1 Introduction',exact=True).count()==1
 page.locator('#language').select_option('fr');assert page.locator('#book').get_by_text('Le concept d’architecture',exact=False).count()>0
 page.evaluate('GDI.go(13)');assert 'indisponible' in page.locator('#book').inner_text()
 page.evaluate('GDI.go(12)');page.locator('[data-mode="editor"]').click();old=page.locator('#markdown').input_value();page.locator('#markdown').fill(old+'\n\nTEST');page.wait_for_timeout(250);assert 'TEST' in page.locator('#livePreview').inner_text()
 page.locator('#language').select_option('en');assert 'not yet available' in page.locator('#book').inner_text();page.locator('[data-mode="ai"]').click();assert 'speech_de' in page.locator('#glossary').input_value()
 page.locator('[data-mode="reader"]').click();page.locator('#speak').click();assert 'kein passendes KI-Audio' in page.locator('#speechStatus').inner_text()
 page.locator('#language').select_option('de');page.evaluate('GDI.preparePrint(true,false)');assert 'TEST' in page.locator('#printroot').text_content();assert not errors,errors
 print('PASS: 83 pages, EN/FR sample, stale translation protection, editor, glossary, missing audio and print DOM; no JS errors');b.close()
