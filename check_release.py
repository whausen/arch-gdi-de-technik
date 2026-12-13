#!/usr/bin/env python3
"""Reject partial/stale multilingual releases. Checks assets, source and glossary, not translation quality."""
import argparse, hashlib, json, pathlib, re, sys, subprocess
ROOT=pathlib.Path(__file__).resolve().parent
LANGS=('de','en','fr')
def english_revision(root):
    p=root/'translation-rules-en.json'
    return hashlib.sha256(json.dumps(json.loads(p.read_text()),ensure_ascii=False,sort_keys=True).encode()).hexdigest() if p.exists() else None
def pronunciation_revision(root, lang='en'):
    p=root/f'pronunciation-{lang}.json'
    return hashlib.sha256(json.dumps(json.loads(p.read_text()),ensure_ascii=False,sort_keys=True).encode()).hexdigest() if p.exists() else None
def pages(root=ROOT):
    md=(root/'index.md').read_text(); ms=list(re.finditer(r'^<a id="seite-(\d+)"></a>\s*\n\s*<!-- Originalseite \1 -->\s*\n?',md,re.M))
    if [int(m[1]) for m in ms]!=list(range(1,84)): raise ValueError('83 Seitenmarker in korrekter Reihenfolge erforderlich')
    return {str(i+1):md[m.end():ms[i+1].start() if i+1<len(ms) else len(md)].rstrip()+'\n' for i,m in enumerate(ms)}
def glossary_hash(root=ROOT):
    return hashlib.sha256(json.dumps(json.loads((root/'glossary.json').read_text()),ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def toc_hash(root=ROOT):
    headings=[re.findall(r'^#{1,6}[ \t]+(.+)$',s,re.M) for n,s in pages(root).items() if n not in ('5','6')]
    return hashlib.sha256(json.dumps(headings,ensure_ascii=False).encode()).hexdigest()
def report(root=ROOT, probe=False):
    src=pages(root); gh=glossary_hash(root); result=json.loads((root/'generated/results.json').read_text()); counts={}; missing=[]; th=toc_hash(root); wr=english_revision(root); pr=pronunciation_revision(root); dr=pronunciation_revision(root,'de')
    for l in LANGS:
        t=a=0
        for n,s in src.items():
            e=result.get(l,{}).get(n,{}); current=e.get('source')==s and e.get('glossary_hash')==gh
            translated=l=='de' or (current and bool(e.get('translation_hash')) and bool(str(e.get('markdown','')).strip()))
            if l=='en' and wr:translated=translated and e.get('wording_revision')==wr
            t+=translated
            p=e.get('audio',''); f=root/p
            audio=current and translated and bool(e.get('audio_hash')) and bool(re.fullmatch(r'generated/'+l+r'-'+n.zfill(2)+r'-[a-f0-9]{12}\.mp3',p)) and f.is_file() and f.stat().st_size>100
            if n in ('4','5','6') and '<!-- gdi-toc -->' in s: audio=audio and e.get('toc_source_hash')==th
            if l=='en' and wr:audio=audio and e.get('audio_wording_revision')==wr and e.get('audio_pronunciation_revision')==pr
            if l=='de' and dr:audio=audio and e.get('audio_pronunciation_revision')==dr
            if audio and probe:
                x=subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_name','-of','csv=p=0',str(f)],capture_output=True,text=True); audio=x.returncode==0 and 'mp3' in x.stdout
            a+=audio
            if not translated: missing.append(f'{l}:{n}:translation')
            if not audio: missing.append(f'{l}:{n}:audio')
        counts[l]={'text':t,'audio':a,'total':len(src)}
    figures={}
    manifest=root/'figure-translations.json'
    if manifest.exists():
        data=json.loads(manifest.read_text())
        for lang in ('en','fr'):
            ok=reviewed=0
            for path,rec in data.items():
                f=root/path; v=rec.get(lang,{})
                valid=f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==rec.get('sourceHash') and bool(v.get('caption')) and bool(v.get('alt')) and bool(v.get('file')) and (root/v['file']).is_file()
                ok+=bool(valid);reviewed+=bool(valid and v.get('status')=='reviewed')
                if not valid:missing.append(f'{lang}:figure:{rec.get("number",path)}')
            figures[lang]={'available':ok,'reviewed':reviewed,'total':len(data)}
    return {'complete':not missing,'coverage':counts,'figures':figures,'missing':missing,'glossary_hash':gh}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--require-complete',action='store_true');p.add_argument('--probe',action='store_true');a=p.parse_args();r=report(probe=a.probe);print(json.dumps(r,ensure_ascii=False,indent=2));sys.exit(1 if a.require_complete and not r['complete'] else 0)
