from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);page=b.new_page(accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(Path('/mnt/data/GDI-DE-Redaktionssystem-v0.3.0-RC2.html').read_text(),wait_until='load',timeout=120000);page.wait_for_function('window.GDI !== undefined');assert page.evaluate('GDI.referencePages')==83
 assert page.locator('[data-mode="original"]').inner_text()=='Originaldokument';assert page.evaluate('GDI.getState().changed')==0;assert not page.locator('#draftStatus').is_visible();assert not page.locator('#releaseCoverage').is_visible()
 page.locator('#next').click();assert page.evaluate('GDI.getState().page')==2
 page.evaluate('GDI.go(12)');page.locator('[data-mode="editor"]').click();old=page.locator('#markdown').input_value();page.locator('#markdown').fill(old+'\n\nRC2 TESTSATZ.');page.wait_for_timeout(250);assert 'RC2 TESTSATZ' in page.locator('#livePreview').inner_text();assert page.evaluate('GDI.getState().changed')==1
 page.locator('[data-mode="review"]').click();assert 'RC2 TESTSATZ' in page.locator('#reviews').inner_text();page.locator('#comment').fill('RC2 Testkommentar');page.locator('#addComment').click()
 page.locator('#language').select_option('fr');page.locator('[data-mode="download"]').click();assert page.locator('#pdfLanguage').input_value()=='de';assert page.locator('#pdfLanguage option[value="fr"]').is_disabled();assert page.locator('#pdfLanguage option[value="en"]').is_disabled()
 page.evaluate('window.print=()=>{window.printInvoked=(window.printInvoked||0)+1}')
 page.locator('#cleanPdf').click();page.wait_for_function('window.printInvoked===1');assert page.locator('#printroot').get_attribute('lang')=='de';assert 'RC2 TESTSATZ' in page.locator('#printroot').text_content();assert page.locator('#printroot .docsection').count()==83
 page.locator('#printComments').check();page.locator('#changesPdf').click();page.wait_for_function('window.printInvoked===2');assert 'RC2 Testkommentar' in page.locator('#printroot').text_content();assert page.locator('#printroot').get_attribute('lang')=='de'
 page.emulate_media(media='print');page.pdf(path='/mnt/data/rc2-proof.pdf',print_background=True,prefer_css_page_size=True,tagged=True,outline=True);page.emulate_media(media='screen');page.evaluate("window.dispatchEvent(new Event('afterprint'))")
 page.locator('[data-mode="ai"]').click();assert 'Audio 0/83' in page.locator('#aiCoverage').inner_text();page.locator('[data-mode="reader"]').click();page.locator('#speak').click();assert 'kein passendes KI-Audio' in page.locator('#speechStatus').inner_text();assert not errors,errors
 print('PASS: navigation, label, initial change count, edit, review, comments, PDF buttons from FR, 83 sections, language gating, generated PDF, KI status, missing audio, no JS errors');b.close()
