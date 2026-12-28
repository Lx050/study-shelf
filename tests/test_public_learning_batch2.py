"""Verify numerical examples and that locally archived source statuses remain distinct."""
import json, math, re, unittest
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NEW = ('engineering-mathematics','paleontology','college-chemistry','general-chemistry','foreign-literature')


class IDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []
    def handle_starttag(self,tag,attrs):
        pairs=dict(attrs)
        if 'id' in pairs:
            self.values.append(pairs['id'])


class Supplement(unittest.TestCase):
    def test_warmup_results(self):
        det=lambda a,b:a[0]*b[1]-a[1]*b[0]
        u,v=(2,1),(1,-1)
        shifted=tuple(vi+2*ui for ui,vi in zip(u,v))
        self.assertEqual([det(u,v),det(u,shifted),det(shifted,u)],[-3,-3,3])
        overlap=lambda t:max(0,min(3,t)-max(0,t-1))
        self.assertEqual([overlap(t) for t in (F(1,2),2,F(7,2),4)],[F(1,2),1,F(1,2),0])
        self.assertTrue(all(overlap(F(i,8))==1 for i in range(8,25)))
        v=F('11.86')-F('1.36')
        c_dil=F('.08000')*v/F('25.00')
        self.assertEqual((v,c_dil,c_dil*100/5),(F('10.50'),F('.03360'),F('.672')))
        a=[F(x) for x in ('9.81','9.82','9.83')]
        b=[F(x) for x in ('9.94','10.00','10.06')]
        self.assertEqual((max(a)-min(a),max(b)-min(b),sum(a)/3,sum(b)/3),(F('.02'),F('.12'),F('9.82'),10))
        # At constant temperature a sudden twofold expansion gives 2Q.
        aq,bq=F(4,5),F(3,8)
        self.assertEqual(((bq/2)/(aq/2)**2)/(bq/aq**2),2)
        self.assertEqual([round(4.76+math.log10((n-.5)/(n+.5)),2) for n in [10.,1.]],[4.72,4.28])

    def test_sources_and_existing_coverage(self):
        data=json.loads((ROOT/'data/public-learning-sources.json').read_text())
        cfg=json.loads((ROOT/'data/course-flow.json').read_text())
        refs={s['id']:s for s in data['sources']}
        self.assertEqual(len(refs),len(set(s['url'] for s in refs.values())))
        for slug in NEW:
            c=data['courses'][slug]
            study=json.loads((ROOT/'courses'/slug/'study.json').read_text())
            guide=(ROOT/'courses'/slug/'guide.html').read_text()
            home=(ROOT/'courses'/slug/'index.html').read_text()
            ids=IDs();ids.feed(guide)
            mid={m['id'] for m in study['modules']}
            self.assertEqual(len(c['units']),2)
            for u in c['units']:
                self.assertIn(u['module'],mid)
                self.assertEqual(ids.values.count('open-unit-'+u['module']),1)
                self.assertTrue(set(u['refs'])<=set(c['refs']))
                self.assertTrue(all(r in refs for r in u['refs']))
            self.assertEqual(home.count('data-source-category='), 6)
            for cat,r in cfg[slug]['resources'].items():
                pattern=r'data-source-category="'+re.escape(cat)+r'".*?<span class="sf-status [^"]+">'+re.escape(r['status'])+r'</span>'
                self.assertRegex(home,pattern)
            self.assertIn(c['gap'], home)
        self.assertIn('2020',data['courses']['engineering-mathematics']['gap'])
        self.assertIn('未核验到可运行',data['courses']['paleontology']['gap'])
        self.assertIn('相邻公开课',data['courses']['foreign-literature']['gap'])
        imgs=(ROOT/'courses/engineering-mathematics/guide.html').read_text()
        self.assertIn('先画边，再看高',imgs)
        self.assertIn('固定长窗不动',imgs)

if __name__=='__main__':
    unittest.main()
