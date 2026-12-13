#!/usr/bin/env python3
"""Opt-in, server-side AI generation. API key only in environment."""
import argparse, hashlib, json, os, re, urllib.request, urllib.error, pathlib, html, tempfile, subprocess, time
from check_release import glossary_hash, toc_hash, pages as load_pages
from ai_segments import translate, SCHEMA
from english_wording import english_context, rule_hash, problems
from html.parser import HTMLParser
P=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--pages',default='all',help='comma-separated pages or all');p.add_argument('--languages',default='de,en,fr');p.add_argument('--audio',action='store_true');p.add_argument('--translate-model',default=os.getenv('TRANSLATE_MODEL','gpt-4.1-mini'));p.add_argument('--tts-model',default=os.getenv('TTS_MODEL','gpt-4o-mini-tts'));p.add_argument('--voice',default='coral');p.add_argument('--root',type=pathlib.Path,default=P);a=p.parse_args();P=a.root.resolve()
key=os.environ.get('OPENAI_API_KEY'); assert key,'OPENAI_API_KEY fehlt; keine API-Aufrufe ausgeführt.'
md=(P/'index.md').read_text(); pattern=r'^<a id="seite-(\d+)"></a>\s*\n\s*<!-- Originalseite \1 -->\s*\n?'; matches=list(re.finditer(pattern,md,re.M)); pages={int(m[1]):md[m.end():matches[i+1].start() if i+1<len(matches) else len(md)].rstrip()+'\n' for i,m in enumerate(matches)}
assert pages=={int(k):v for k,v in load_pages(P).items()}; gh=glossary_hash(P); gloss=json.loads((P/'glossary.json').read_text()); out=P/'generated';out.mkdir(exist_ok=True);manifest=out/'results.json'; results=json.loads(manifest.read_text()) if manifest.exists() else {}
memory_file=out/'segments.json'; memory=json.loads(memory_file.read_text()) if memory_file.exists() else {}
def checkpoint():
    tmp=memory_file.with_suffix('.tmp');tmp.write_text(json.dumps(memory,ensure_ascii=False));tmp.replace(memory_file)
errors=[]
english_gloss=english_context(P,gloss)
wording_revision=rule_hash(P)
def context(lang):return english_gloss if lang=='en' else gloss
def translation_key(source,lang):return digest([source,lang,context(lang),a.translate_model,SCHEMA])
langs=a.languages.split(','); assert set(langs)<= {'de','en','fr'}; nums=list(pages) if a.pages=='all' else [int(n) for n in a.pages.split(',')]; assert all(n in pages for n in nums)
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def request(path,body):
    req=urllib.request.Request('https://api.openai.com/v1/'+path,data=json.dumps(body).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req,timeout=180) as response: return response.read()
        except urllib.error.HTTPError as exc:
            if exc.code not in (429,500,502,503,504) or attempt==4: raise
            time.sleep(min(60,2**(attempt+1)))
        except (urllib.error.URLError,TimeoutError):
            if attempt==4: raise
            time.sleep(2**(attempt+1))
def complete(system,text):
    r=json.loads(request('chat/completions',{'model':a.translate_model,'response_format':{'type':'json_object'},'messages':[{'role':'system','content':system},{'role':'user','content':text}]}));return r['choices'][0]['message']['content'].strip()+'\n'
def save():
    tmp=manifest.with_suffix('.tmp');tmp.write_text(json.dumps(results,ensure_ascii=False,indent=2));tmp.replace(manifest)
def structure(s):
    return re.findall(r'\]\(([^)]+)\)|<a id="([^"]+)"',s)
def pronounce(s,lang):
    terms={k:v.get('speech_'+lang) for k,v in gloss.items() if v.get('speech_'+lang)}
    if lang in ('de','en') and (P/f'pronunciation-{lang}.json').is_file():terms.update(json.loads((P/f'pronunciation-{lang}.json').read_text()))
    if terms:s=re.sub(r'(?<!\w)(?:'+'|'.join(map(re.escape,sorted(terms,key=len,reverse=True)))+r')(?!\w)',lambda m:terms[m[0]],s)
    return s
def spoken(s,lang):
    s=re.sub(r'<a\b[^>]*>\s*</a>','',s);s=re.sub(r'!\[([^]]*)\]\([^)]*\)',r'\1',s);s=re.sub(r'\[([^]]*)\]\([^)]*\)',r'\1',s);s=re.sub(r'<[^>]+>','',s);s=re.sub(r'^\s*\|?[ :|\-]+\|?\s*$','',s,flags=re.M);s=re.sub(r'[#*`|]',' ',s);s=html.unescape(s)
    s=pronounce(s,lang)
    return re.sub(r'\s+',' ',s).strip()
for n in nums:
    source=pages[n]
    for lang in langs:
        cache=results.setdefault(lang,{}); old=cache.get(str(n),{}); tf=translation_key(source,lang); e=dict(old) if old.get('source')==source else {'source':source}
        if lang!='de' and e.get('translation_hash')!=tf:
            try:
                text=translate(source,lang,context(lang),a.translate_model,memory,complete,checkpoint)
                if lang=='en' and problems(source,text):raise ValueError('; '.join(problems(source,text)))
                if not text.strip() or structure(text)!=structure(source):raise ValueError('Links/anchors changed')
            except (ValueError,TypeError) as exc:
                errors.append(f'{lang}:{n}: {exc}');print(errors[-1],flush=True);continue
            e={'source':source,'markdown':text,'translation_hash':tf,'kind':'AI translation, unreviewed'}
        if lang=='en':e['wording_revision']=wording_revision
        e['glossary_hash']=gh
        cache[str(n)]=e;save()
# Audio is generated after translation, including the actual dynamic TOC headings.
if a.audio:
    for n in nums:
      source=pages[n]
      for lang in langs:
        cache=results[lang];e=cache.get(str(n),{})
        if e.get('source')!=source or (lang!='de' and e.get('translation_hash')!=translation_key(source,lang)):continue
        if a.audio:
            text=spoken(e.get('markdown',source),lang)
            if n in (4,5,6) and '<!-- gdi-toc -->' in source:
                headings=[]
                for j,s in pages.items():
                    if j in (5,6):continue
                    t=s if lang=='de' else results.get(lang,{}).get(str(j),{}).get('markdown','')
                    if not t:break
                    headings.extend(re.findall(r'^#{1,6}[ \t]+(.+)$',t,re.M))
                else:
                    t=None
                if t is not None:continue
                k=n-4; start=len(headings)*k//3; end=len(headings)*(k+1)//3
                text={'de':'Inhaltsverzeichnis','en':'Table of contents','fr':'Table des matières'}[lang]+'. '+'. '.join(headings[start:end])
                if lang in ('de','en'):text=pronounce(text,lang)
                e['toc_source_hash']=toc_hash(P)
            instructions='Read naturally in '+{'de':'German','en':'English','fr':'French'}[lang]+'. Professional, clear, calm technical narration. Pronounce spelled-out initials separately.'
            audio_key=[text,gloss,a.tts_model,a.voice,lang]
            if lang=='de' and 'GDI-DE' in text:
                instructions+=" Sprich GDI-DE als fünf deutsche Einzelbuchstaben aus, G, D und I flüssig hintereinander, dann D und E mit einer nur minimalen Sprechpause. Keine übertriebene Betonung und keine englischen Buchstabennamen."
                audio_key.append(instructions)
            af=digest(audio_key); fname=f'{lang}-{n:02d}-{af[:12]}.mp3'
            if not (out/fname).exists() or (out/fname).stat().st_size<=100:
                chunks=[]; part=''
                for word in text.split():
                    if len(part)+len(word)+1>3000 and part:chunks.append(part);part=''
                    part=(part+' '+word).strip()
                if part:chunks.append(part)
                if not chunks:errors.append(f'{lang}:{n}: No spoken text');continue
                with tempfile.TemporaryDirectory() as tmp:
                    files=[]
                    for i,chunk in enumerate(chunks):
                        b=request('audio/speech',{'model':a.tts_model,'voice':a.voice,'input':chunk,'response_format':'mp3','instructions':instructions}); f=pathlib.Path(tmp)/f'{i:03}.mp3';f.write_bytes(b);files.append(f)
                    if len(files)==1:(out/(fname+'.tmp')).write_bytes(files[0].read_bytes());(out/(fname+'.tmp')).replace(out/fname)
                    else:
                        listing=pathlib.Path(tmp)/'list.txt';listing.write_text(''.join(f"file '{f.name}'\n" for f in files));subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listing),'-c:a','libmp3lame',str(out/('tmp-'+fname))],check=True);(out/('tmp-'+fname)).replace(out/fname)

            e.update(audio='generated/'+fname,audio_hash=af)
            if lang=='de':e['audio_pronunciation_revision']=digest(json.loads((P/'pronunciation-de.json').read_text()))
            if lang=='en':e['audio_wording_revision']=wording_revision;e['audio_pronunciation_revision']=digest(json.loads((P/'pronunciation-en.json').read_text()))
        cache[str(n)]=e;save();print(lang,n,'ready',flush=True)

(out/'generation-errors.json').write_text(json.dumps(errors,ensure_ascii=False,indent=2))
if errors:
    print('\n'.join(errors),flush=True)
    print(f'::warning::{len(errors)} Sprachdaten konnten nicht vollständig erzeugt werden; Teilstand wird gesichert.')
