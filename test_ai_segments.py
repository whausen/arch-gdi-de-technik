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
if __name__=='__main__':unittest.main()
