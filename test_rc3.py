from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']); page=b.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content(Path('/mnt/data/GDI-DE-Redaktionssystem-v0.3.0-RC3.html').read_text(),wait_until='domcontentloaded',timeout=120000);page.wait_for_function('window.GDI !== undefined');page.evaluate('GDI.reset()');assert page.evaluate('GDI.getState().changed')==0
 page.evaluate("GDI.setPageMarkdown(1,GDI.getState().draft[0].replace('4.1.0','4.2.0'));GDI.switchMode('review')")
 assert page.locator('#reviews del.inline-del').count()>0; assert page.locator('#reviews ins.inline-ins').count()>0
 print('Cover:',page.locator('#reviews .cover-meta').all_text_contents()[:2],flush=True)
 page.locator('#reviewList').click();assert page.locator('#reviews .reviewitem').count()==1;page.locator('#reviewInline').click();assert page.locator('#reviews .draft-sheet').count()==1
 page.evaluate("GDI.setPageMarkdown(2,GDI.getState().draft[1].replace('Arbeitskreis Architektur','Arbeitskreis Architektur – Test'));GDI.go(2)")
 assert page.locator('#reviews table ins').count()>0; assert page.locator('#reviews .document-info').count()==1
 page.evaluate("GDI.preparePrint(true,false,'de','inline')");assert page.locator('#printroot .docsection').count()==83;assert page.locator('#printroot .diffreport').count()==0;assert page.locator('#printroot table ins').count()>0
 page.emulate_media(media='print');page.pdf(path='/mnt/data/RC3-Inline-Test.pdf',page_ranges='1-2',print_background=True,prefer_css_page_size=True,tagged=True,outline=True);page.emulate_media(media='screen');page.evaluate("GDI.preparePrint(true,false,'de','list')");assert page.locator('#printroot .diffreport').count()==2
 page.evaluate("GDI.preparePrint(false,false,'de')");assert page.locator('#printroot .inline-ins').count()==0
 assert not errors,errors;print('PASS inline review, cover, table, list, clean PDF, inline PDF, 83 sections, no JS errors',flush=True);b.close()
