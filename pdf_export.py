import pymupdf as fitz
def destinations(raw):
    with fitz.open(stream=raw,filetype='pdf') as pdf:
        return {link['nameddest']:link['page']+1 for p in pdf for link in p.get_links() if link.get('nameddest','').startswith(('gdi-toc-target-','gdi-xref-page-')) and link.get('page',-1)>=0}
def export_bytes(page,changed=False,comments=False,lang="de",style="inline"):
    page.emulate_media(media="screen")
    page.evaluate("args=>GDI.preparePrint(...args)",[changed,comments,lang,style])
    page.emulate_media(media="print")
    targets=set(page.locator('#printroot .toc-row').evaluate_all('(rows)=>rows.map(r=>r.dataset.tocTarget)'))
    targets.update(page.locator('#printroot a[data-xref-page="1"]').evaluate_all('(rows)=>rows.map(r=>r.hash.slice(1))'))
    options=dict(print_background=True,prefer_css_page_size=True,tagged=True,outline=True)
    raw=page.pdf(**options); mapping=destinations(raw)
    print("first pass",len(mapping),"expected",len(targets),flush=True)
    for _ in range(5):
        if set(mapping)!=targets:raise RuntimeError('Unvollständige PDF-Inhaltsverzeichnis-Ziele: '+str(targets-set(mapping)))
        page.emulate_media(media='screen')
        page.evaluate('args=>GDI.preparePrint(...args)',[changed,comments,lang,style])
        page.evaluate('m=>GDI.setPrintTocPages(m)',mapping)
        page.emulate_media(media='print')
        raw=page.pdf(**options);actual=destinations(raw)
        if actual==mapping:
            print(f'{len(actual)} Inhaltsverzeichnisziele geprüft.',flush=True)
            return raw
        mapping=actual
    raise RuntimeError('PDF-Seitenzahlen konnten nicht stabilisiert werden.')
