import unittest
from ai_segments import partition, signature, translate, validate_text
class Segments(unittest.TestCase):
    def test_roundtrip(self):
        src='<a id="abschnitt-5"></a>\n\n## 5 Geodaten\n\n| Text | [Kapitel 2](#kap "gdi-xref") |\n| --- | --- |\n| Bild | ![Karte](assets/map.png) |\n\n<!-- gdi-toc -->\n[^note]: https://example.org/a\n'
        self.assertEqual(''.join(s for _,s in partition(src)),src)
        seen=[]; memory={}
        def fake(system,payload):
            import json
            obj=json.loads(payload);seen.extend(obj.values())
            return json.dumps({k:v.replace('Geodaten','Geodata').replace('Kapitel','Chapter').replace('Karte','Map') for k,v in obj.items()})
        result=translate(src,'en',{},'test',memory,fake,lambda:None)
        self.assertEqual(signature(src),signature(result))
        self.assertIn('[Chapter 2](#kap "gdi-xref")',result)
        self.assertFalse(any('#kap' in v or 'assets/map.png' in v for v in seen))
        seen.clear();translate(src,'en',{},'test',memory,fake,lambda:None);self.assertEqual(seen,[])
    def test_reject_markup(self):
        for s in ['[link]','<a>','a|b','a\nb','https://example.org']:self.assertFalse(validate_text(s))
    def test_punctuation_and_addresses(self):
        import json
        src='Text ([Kapitel 2](#kap "gdi-xref")) und www.gdi-de.org sowie support@gdi-de.org.\n'
        seen=[]
        def fake(system,payload):
            obj=json.loads(payload);seen.extend(obj.values())
            return json.dumps({k:v.replace('Kapitel','Chapter').replace('und','and').replace('sowie','as well as') for k,v in obj.items()})
        result=translate(src,'en',{},'test',{},fake,lambda:None)
        self.assertIn('#kap "gdi-xref"',result)
        self.assertIn('support@gdi-de.org',result)
        self.assertFalse(any('www.gdi-de.org' in v or 'support@gdi-de.org' in v for v in seen))
    def test_document_roundtrip(self):
        import pathlib,json
        from check_release import pages
        for n,src in pages(pathlib.Path(__file__).resolve().parent).items():
            with self.subTest(page=n):
                result=translate(src,'en',{},'test',{},lambda system,payload:payload,lambda:None)
                self.assertEqual(src,result)
    def test_english_wording(self):
        from english_wording import problems, english_context, rule_hash
        from pathlib import Path
        root=Path(__file__).resolve().parent
        self.assertTrue(problems('Kst. GDI-DE','Chair GDI-DE'))
        self.assertFalse(problems('Kst. GDI-DE','Coordination Office SDI Germany'))
        self.assertTrue(problems('Geodaten','spacial data'))
        self.assertEqual(english_context(root,{})['__english_rules__']['terms']['Kst. GDI-DE'],'Coordination Office SDI Germany')
        self.assertEqual(len(rule_hash(root)),64)
    def test_german_pronunciation(self):
        import json,re
        from pathlib import Path
        from check_release import pronunciation_revision
        root=Path(__file__).resolve().parent
        terms=json.loads((root/'pronunciation-de.json').read_text())
        pattern=r'(?<!\w)(?:'+'|'.join(map(re.escape,sorted(terms,key=len,reverse=True)))+r')(?!\w)'
        result=re.sub(pattern,lambda m:terms[m[0]],'NGIS 2.0, GDI-DE und HTTPS; DIGITAL')
        self.assertEqual(result,'Enn Giss zwei Punkt null, Geh Deh Ih, Deh Eh und Hah Teh Teh Peh Ess; DIGITAL')
        self.assertEqual(len(pronunciation_revision(root,'de')),64)
if __name__=='__main__':unittest.main()
