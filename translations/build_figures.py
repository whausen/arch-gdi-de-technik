#!/usr/bin/env python3
"""Rebuild bilingual diagram drafts from the immutable German source PNGs and editable label data."""
from pathlib import Path
from html import escape
import base64, json, re, hashlib, subprocess, io
import cv2, numpy as np
from PIL import Image, ImageFont
from figure_labels import F
ROOT=Path(__file__).resolve().parents[1]
# Fonts are used for measuring only; no font files are distributed.
font_paths={b:subprocess.check_output(['fc-match','-f','%{file}','DejaVu Sans'+(':style=Bold' if b else '')],text=True).strip() for b in (False,True)}
CAP=[
('GDI-DE architecture concept – overview of the architecture documents','Concept d’architecture de la GDI-DE – vue d’ensemble des documents d’architecture'),
('Notation elements in a state diagram','Éléments de notation d’un diagramme d’états'),
('Classification of standards','Classification des normes'),
('Schematic representation of the GDI-DE architecture','Représentation schématique de l’architecture de la GDI-DE'),
('Generic Publish-Find-Bind pattern','Modèle générique Publish-Find-Bind'),
('Publish-Find-Bind pattern applied to the GDI-DE architecture','Modèle Publish-Find-Bind appliqué à l’architecture de la GDI-DE'),
('Relationship between spatial datasets with dataset metadata, spatial data services with service metadata, and capabilities that can be retrieved directly from the service','Relation entre les données géographiques et leurs métadonnées, les services de données géographiques et leurs métadonnées, et les capacités accessibles directement via le service'),
('Linking spatial data and spatial data services via identifiers and hyperlinks','Couplage des données et services de données géographiques au moyen d’identifiants et d’hyperliens'),
('Schematic representation of an authentication and authorisation infrastructure (AAI)','Représentation schématique d’une infrastructure d’authentification et d’autorisation (AAI)'),
('Relationships between a national and a decentralised component','Relations entre un composant national et un composant décentralisé'),
('Component diagram of Geodatenkatalog.de','Diagramme de composants de Geodatenkatalog.de'),
('Component diagram of GDI-DE Testsuite','Diagramme de composants de GDI-DE Testsuite'),
('Component diagram of Geoportal.de','Diagramme de composants de Geoportal.de'),
('Component diagram of GDI-DE Registry','Diagramme de composants de GDI-DE Registry'),
('Component diagram of GDI-DE Monitor','Diagramme de composants de GDI-DE Monitor'),
('Simplified representation of the core process and roles in the GDI-DE','Représentation simplifiée du processus central et des rôles au sein de la GDI-DE'),
('Specialisation of national and decentralised provider roles','Spécialisation des rôles de fournisseurs nationaux et décentralisés'),
('UML sequence diagram describing interactions','Diagramme de séquence UML décrivant les interactions'),
('Sequence diagram: Providing spatial data','Diagramme de séquence : fourniture de données géographiques'),
('Sequence diagram: Providing metadata centrally','Diagramme de séquence : fourniture centralisée de métadonnées'),
('Sequence diagram: Discovering spatial data','Diagramme de séquence : recherche de données géographiques'),
('Sequence diagram: Integrating spatial data','Diagramme de séquence : intégration de données géographiques')]
# Descriptive alt text, rather than a repetition of the caption.
ALT=[
('Three levels: fundamental architecture documents, technical profiles and conventions, and recommendations for action.','Trois niveaux : documents d’architecture fondamentaux, profils et conventions techniques, et recommandations opérationnelles.'),
('State diagram showing initial, composite and history states, transitions, conditions and events.','Diagramme présentant les états initial, composite et historique, les transitions, les conditions et les événements.'),
('State transitions between under observation, fundamental, optional, not listed, phasing out and pending.','Transitions entre les états sous observation, fondamental, facultatif, non mentionné, en voie d’abandon et en attente.'),
('National and decentralised components linked over the Internet through standardised interfaces.','Composants nationaux et décentralisés reliés par Internet via des interfaces normalisées.'),
('Provider publishes in a catalogue, consumer searches the catalogue and uses the provider’s resource.','Le fournisseur publie dans un catalogue ; l’utilisateur le consulte et utilise la ressource du fournisseur.'),
('Decentralised discovery services publish metadata in Geodatenkatalog.de; applications search and use distributed spatial data services.','Les services de recherche décentralisés publient les métadonnées dans Geodatenkatalog.de ; les applications recherchent et utilisent les services distribués.'),
('Dataset and service metadata describe the respective resources; capabilities or an Atom feed describe the service.','Les métadonnées décrivent les ressources ; les capacités ou un flux Atom décrivent le service.'),
('Identifiers and hyperlinks connect metadata records, spatial datasets, services and capabilities.','Des identifiants et des hyperliens relient les métadonnées, les jeux de données, les services et leurs capacités.'),
('Federation of organisations with users, identity providers and service providers.','Fédération d’organisations comprenant des utilisateurs, des fournisseurs d’identité et des fournisseurs de service.'),
('National and decentralised components expose and require interfaces in the overall system.','Les composants nationaux et décentralisés fournissent et requièrent des interfaces dans le système global.'),
('Geoportal.de searches metadata through Geodatenkatalog.de, which collects metadata from decentralised components.','Geoportal.de recherche les métadonnées via Geodatenkatalog.de, qui collecte les métadonnées des composants décentralisés.'),
('The GDI-DE Testsuite offers conformance tests for spatial data services, spatial data and metadata.','GDI-DE Testsuite propose des tests de conformité pour les services, données et métadonnées géographiques.'),
('Geoportal.de integrates spatial data services and uses metadata from Geodatenkatalog.de.','Geoportal.de intègre les services de données géographiques et utilise les métadonnées de Geodatenkatalog.de.'),
('GDI-DE Registry provides registry content to spatial data and service components and supports maintaining registry content.','GDI-DE Registry fournit le contenu du registre aux composants de données et de services et permet sa gestion.'),
('GDI-DE Monitor uses metadata and runs tests via the GDI-DE Testsuite.','GDI-DE Monitor utilise les métadonnées et exécute des tests via GDI-DE Testsuite.'),
('Publish, find and bind processes and responsibilities of national, decentralised and using organisations.','Processus de publication, recherche et intégration et responsabilités des organisations nationales, décentralisées et utilisatrices.'),
('Hierarchy of provider roles for national components and decentralised technical components.','Hiérarchie des rôles de fournisseurs des composants techniques nationaux et décentralisés.'),
('UML example with two participants, alternative flows, message, reply and self-call.','Exemple UML avec deux participants, flux alternatifs, message, réponse et auto-appel.'),
('Ten steps for providing spatial data, including registration, storage, conformance tests, access rights and metadata publication.','Dix étapes de mise à disposition des données, notamment enregistrement, stockage, tests de conformité, droits d’accès et publication des métadonnées.'),
('Conformance test, retrieval interval and recurring metadata retrieval by Geodatenkatalog.de.','Test de conformité, intervalle de collecte et collecte récurrente des métadonnées par Geodatenkatalog.de.'),
('Geoportal.de builds a search index; users submit search terms or systems submit CSW queries.','Geoportal.de crée un index de recherche ; les utilisateurs soumettent des termes ou les systèmes des requêtes CSW.'),
('Humans access a dataset via Geoportal.de; systems call a spatial data service directly.','Les personnes accèdent à un jeu de données via Geoportal.de ; les systèmes appellent directement un service de données géographiques.')]

def text_layout(label,lang):
    s=label[lang]; size=label['size']; w=label['w']-6; h=label['h']-3
    # Prefer authored line breaks, wrap only if necessary. Fit within the existing region.
    raw=s.split('\n')
    for px in range(int(size),5,-1):
        font=ImageFont.truetype(font_paths[label['bold']],px)
        lines=[]
        for ln in raw:
            if font.getlength(ln)<=w:lines.append(ln);continue
            line=''
            for word in ln.split():
                candidate=(line+' '+word).strip()
                if line and font.getlength(candidate)>w:lines.append(line);line=word
                else:line=candidate
            lines.append(line)
        if all(font.getlength(l)<=w for l in lines) and len(lines)*px*1.14<=h:
            return px,lines
    return 6,raw

def svg_label(label,lang,source_img):
    x,y,w,h=[label[k] for k in ('x','y','w','h')]
    rotation=label['rot']; align=label['align']; size,lines=text_layout(label,lang)
    # Match the most common light background colour in the original label region where unrotated.
    color=label['bg']
    if not rotation:
        crop=source_img.crop((int(x),int(y),int(x+w),int(y+h))).convert('RGB')
        candidates=crop.getcolors(maxcolors=crop.width*crop.height) or []
        if candidates:
            count,rgb=max(candidates)
            if count>crop.width*crop.height*.13 and min(rgb)>95:
                color='#%02x%02x%02x'%rgb
    if label.get('inpaint'): color='none'
    xx=x+w/2 if align=='center' else x+3 if align=='left' else x+w-3
    anchor={'center':'middle','left':'start','right':'end'}[align]
    baseline=y+h/2+(size*.35)-(len(lines)-1)*size*1.14/2
    return (f'<g transform="rotate({rotation} {x+w/2} {y+h/2})" data-label="{escape(label["en"],quote=True)}">' 
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>'
            f'<text x="{xx}" y="{baseline:.2f}" fill="{label["fg"]}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" font-weight="{"700" if label["bold"] else "400"}" text-anchor="{anchor}">' + ''.join(f'<tspan x="{xx}" dy="{0 if i==0 else size*1.14:.2f}">{escape(line)}</tspan>' for i,line in enumerate(lines))+'</text></g>')

def main():
    layout=json.loads((ROOT/'figure-layout.json').read_text()); paths=list(layout)
    md=(ROOT/'index.md').read_text()
    caps=dict((int(n),t) for n,t in re.findall(r'^\*Abbildung (\d+): (.*?)\*\s*$',md,re.M))
    assert len(paths)==len(F)==len(CAP)==22 and len(caps)==22
    manifest={}
    for n,path in enumerate(paths,1):
        f=ROOT/path; img=Image.open(f).convert('RGB'); rec=F[n]; w,h=rec['width'],rec['height']; scaled=img.resize((w,h))
        # Source image is embedded to make SVGs self-contained, including file:// usage.
        if any(l.get('inpaint') for l in rec['labels']):
            arr=np.array(scaled); mask=np.zeros((h,w),np.uint8)
            for l in rec['labels']:
                if not l.get('inpaint'):continue
                poly=cv2.boxPoints(((l['x']+l['w']/2,l['y']+l['h']/2),(l['w'],l['h']),l['rot'])).astype(np.int32)
                area=np.zeros((h,w),np.uint8);cv2.fillConvexPoly(area,poly,255)
                if n==6 and l['x']==313: area[266:,:]=0
                dark=np.min(arr,axis=2)<180
                m=np.where((area>0)&dark,255,0).astype(np.uint8)
                mask=cv2.bitwise_or(mask,cv2.dilate(m,np.ones((3,3),np.uint8)))
            clean=cv2.inpaint(arr,mask,4,cv2.INPAINT_TELEA);buf=io.BytesIO();Image.fromarray(clean).save(buf,format='PNG');original=base64.b64encode(buf.getvalue()).decode()
        else: original=base64.b64encode(f.read_bytes()).decode()
        recs={'number':n,'page':layout[path]['page'],'sourceHash':hashlib.sha256(f.read_bytes()).hexdigest(),'de':{'caption':caps[n],'alt':caps[n],'file':path,'status':'original'}}
        for i,lang in enumerate(('en','fr')):
            title=CAP[n-1][i]; alt=ALT[n-1][i]; dest=f'assets/images/figure-{n:02d}-{lang}.svg'
            svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xml:lang="{lang}" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{escape(title)}</title><desc>{escape(alt)}</desc><image x="0" y="0" width="{w}" height="{h}" xlink:href="data:image/png;base64,{original}"/>'+''.join(svg_label(l,lang,scaled) for l in rec['labels'])+'</svg>'
            (ROOT/dest).write_text(svg,encoding='utf8');recs[lang]={'file':dest,'caption':title,'alt':alt,'status':'draft','labelCount':len(rec['labels'])}
        manifest[path]=recs
    (ROOT/'figure-translations.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(len(manifest),'figures /',len(manifest)*2,'translations;',sum(len(r['labels']) for r in F.values()),'editable labels per language')
if __name__=='__main__':main()
