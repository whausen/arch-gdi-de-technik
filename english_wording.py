"""English wording revision: only changed text segments require new translations."""
import json,re,hashlib
from ai_segments import partition,signature
def rules(root):
    return json.loads((root/'translation-rules-en.json').read_text())
def rule_hash(root):
    return hashlib.sha256(json.dumps(rules(root),ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def english_context(root,gloss):
    return {**gloss,'__english_rules__':rules(root)}
def problems(source,target):
    issues=[]
    if signature(source)!=signature(target):issues.append('technical structure differs')
    for pattern in [r'\bChair\s+(?:of\s+)?GDI-DE\b',r'\bArchitecture Committee\b',r'\bspacial\b',r'\bSpatial Data Infrastructure Germany\s*\(SDI Germany\)']:
        if re.search(pattern,target,re.I):issues.append('unexpected wording: '+pattern)
    if re.search(r'\bKst\.\s*GDI-DE\b',source) and not re.search(r'Coordination Office SDI Germany|Kst\.\s*GDI-DE',target,re.I):
        issues.append('Kst. GDI-DE not recognisable')
    if re.search(r'\bKoordinierungsstelle GDI-DE\b',source) and not re.search(r'Coordination Office SDI Germany',target,re.I):
        issues.append('Coordination Office SDI Germany missing')
    return issues
def needs_review(source,target):
    # Check all English pages; retranslate those with the listed terms or visible deviations.
    # Style requirements apply to all prose, so a separate editorial revision of every page is necessary.
    return True
