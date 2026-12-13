#!/usr/bin/env python3
"""Persistent, version-separated AI archives in GitHub Releases. No OpenAI calls."""
import argparse, json, os, pathlib, re, subprocess, tempfile, zipfile
from check_release import pages, glossary_hash, toc_hash, english_revision, pronunciation_revision
p=argparse.ArgumentParser()
p.add_argument('action',choices=['restore','save'])
p.add_argument('--root',type=pathlib.Path,default=pathlib.Path('.'))
p.add_argument('--edition',choices=['published','draft'],required=True)
p.add_argument('--seed-published',action='store_true')
a=p.parse_args(); root=a.root.resolve(); generated=root/'generated'; generated.mkdir(exist_ok=True)
repo=os.environ['GITHUB_REPOSITORY']
tag=lambda e:'ai-data-v092-'+e
valid=lambda n: bool(re.fullmatch(r'(?:de|en|fr)-\d{2}-[a-f0-9]{12}\.mp3',n))
def gh(*args,check=True):
    return subprocess.run(['gh',*args],capture_output=True,text=True,check=check)
def release(e):
    r=gh('api',f'repos/{repo}/releases/tags/{tag(e)}',check=False)
    if r.returncode:
        if 'HTTP 404' in r.stderr: return None
        raise RuntimeError('Cannot read AI archive release: '+r.stderr)
    return json.loads(r.stdout)
def load(e):
    rel=release(e)
    if not rel:return {}
    assets=[v for v in rel['assets'] if re.fullmatch(r'ai-[0-9]+-[0-9]+\.zip',v['name']) and v.get('state')=='uploaded']
    if not assets:return {}
    latest=max(assets,key=lambda v:(v['created_at'],v['id']))
    with tempfile.TemporaryDirectory() as tmp:
        f=pathlib.Path(tmp)/latest['name']
        gh('release','download',tag(e),'--repo',repo,'--pattern',f.name,'--dir',tmp)
        with zipfile.ZipFile(f) as z:
            records=json.loads(z.read('results.json'))
            if 'segments.json' in z.namelist():
                cache=generated/'segments.json'; existing=json.loads(cache.read_text()) if cache.exists() else {}; existing.update(json.loads(z.read('segments.json')));cache.write_text(json.dumps(existing,ensure_ascii=False))
            for n in z.namelist():
                if valid(n) and not (generated/n).exists():
                    (generated/n).write_bytes(z.read(n))
            return records
def merge(current,candidate):
    src=pages(root); ghh=glossary_hash(root); th=toc_hash(root); wr=english_revision(root); pr=pronunciation_revision(root); dr=pronunciation_revision(root,'de')
    for lang in ('de','en','fr'):
        target=current.setdefault(lang,{})
        for n,v in candidate.get(lang,{}).items():
            if v.get('source')!=src.get(n) or v.get('glossary_hash')!=ghh:continue
            existing=target.get(n,{})
            def score(e):
                if e.get('source')!=src.get(n) or e.get('glossary_hash')!=ghh:return -1
                audio=e.get('audio','')
                ok=audio.startswith('generated/') and valid(audio[10:]) and (root/audio).is_file()
                if n in ('4','5','6') and '<!-- gdi-toc -->' in src[n]:ok=ok and e.get('toc_source_hash')==th
                if lang=='de' and dr:ok=ok and e.get('audio_pronunciation_revision')==dr
                return int(bool(e.get('markdown')) or lang=='de')+2*int(ok)+ (8*int(e.get('wording_revision')==wr)+4*int(e.get('audio_wording_revision')==wr and e.get('audio_pronunciation_revision')==pr) if lang=='en' and wr else 0)
            if score(v)>score(existing):target[n]=v
    return current
manifest=generated/'results.json'
if a.action=='restore':
    data=json.loads(manifest.read_text()) if manifest.exists() else {}
    data=merge(data,load(a.edition))
    if a.seed_published and a.edition=='draft':data=merge(data,load('published'))
    manifest.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
else:
    if not manifest.exists():raise RuntimeError('No manifest to save')
    if not release(a.edition):
        gh('release','create',tag(a.edition),'--repo',repo,'--target','main','--prerelease','--latest=false','--title','KI-Arbeitsdaten '+a.edition,'--notes','Automatisch erzeugte, ungeprüfte Sprachdaten. Keine fachliche Dokumentfreigabe.')
    with tempfile.TemporaryDirectory() as tmp:
        f=pathlib.Path(tmp)/('ai-'+os.environ['GITHUB_RUN_ID']+'-'+os.environ['GITHUB_RUN_ATTEMPT']+'.zip')
        with zipfile.ZipFile(f,'w',compression=zipfile.ZIP_DEFLATED) as z:
            z.write(manifest,'results.json')
            if (generated/'segments.json').exists():z.write(generated/'segments.json','segments.json')
            for v in generated.glob('*.mp3'):
                if valid(v.name):z.write(v,v.name)
        gh('release','upload',tag(a.edition),str(f),'--repo',repo)
