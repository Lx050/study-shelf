"""S10: verify published evidence labels and independently recompute the original cases."""
import json
import math
import unittest
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BATCH = {'electromagnetic-fields-waves':('m05','m08'), 'mathematical-methods-physics':('m04','m06'),
         'college-english':('m07','m08'), 'modern-chinese-history':('m04','m07'), 'software-engineering':('m03','m04')}

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.categories = [], [], []
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if 'id' in attrs: self.ids.append(attrs['id'])
        if tag=='a' and 'href' in attrs: self.links.append(attrs['href'])
        if 'data-source-category' in attrs: self.categories.append(attrs['data-source-category'])

class Batch10(unittest.TestCase):
    def test_source_evidence_and_anchors(self):
        data=json.loads((ROOT/'data/public-learning-sources.json').read_text())
        cfg=json.loads((ROOT/'data/course-flow.json').read_text())
        refs={s['id']:s for s in data['sources']}
        urls={s['url'] for s in data['sources']}
        self.assertEqual(len(refs),len(urls))
        used=set()
        fig=set()
        shelf=Page(ROOT/'library-sources.html')
        for slug, modules in BATCH.items():
            c=data['courses'][slug]
            self.assertEqual(c['checked'],'2026-12-29')
            self.assertEqual(tuple(u['module'] for u in c['units']),modules)
            self.assertEqual(sum(r['status']=='待补' for r in cfg[slug]['resources'].values()),4)
            self.assertEqual(sum(r['status']=='部分覆盖' for r in cfg[slug]['resources'].values()),2)
            self.assertIn('./courses/'+slug+'/index.html#open-sources',shelf.links)
            p=ROOT/'courses'/slug
            h,g=Page(p/'index.html'),Page(p/'guide.html')
            self.assertCountEqual(h.categories,cfg[slug]['resources'].keys())
            self.assertEqual(h.ids.count('open-sources'),1)
            used.update(c['refs'])
            study={m['id'] for m in json.loads((p/'study.json').read_text())['modules']}
            self.assertTrue(set(modules)<=study)
            for k in c['refs']:
                self.assertIn(refs[k]['url'],h.links)
                self.assertTrue(refs[k]['evidence'])
            for u in c['units']:
                anchor='open-unit-'+u['module']
                self.assertIn('guide.html#'+anchor,h.links)
                self.assertEqual(g.ids.count(anchor),1)
                self.assertTrue(all(refs[k]['url'] in g.links for k in u['refs']))
                self.assertGreaterEqual(len(u['steps']),4)
                self.assertEqual(len(u['trace']['cols']),3)
                self.assertEqual(len(u['trace']['rows']),3)
                if u.get('figure'): fig.add(u['figure'])
        self.assertEqual(len(used),16)
        self.assertCountEqual(fig,['s10-boundary','s10-heat'])
    def test_electromagnetism(self):
        ex=F(2*12,6); ey=9
        self.assertEqual(ex,4)
        self.assertEqual(ex**2+ey**2,97)
        self.assertAlmostEqual(math.degrees(math.atan2(ey,ex)),66.04,places=2)
        z1,z2=F(1),F(1,3)
        gamma=(z2-z1)/(z2+z1)
        tau=1+gamma
        self.assertEqual((gamma,tau,gamma**2,z1/z2*tau**2),(F(-1,2),F(1,2),F(1,4),F(3,4)))
        self.assertEqual(gamma**2+z1/z2*tau**2,1)
    def test_laplace_and_heat(self):
        for s in map(F,[0,1,4,8]):
            y=3/(s+1)+1/(s+2)-2/(s+3)
            self.assertEqual((s**2+5*s+6)*y-2*s-11,6/(s+1))
        coeff=[3,1,-2]
        self.assertEqual(sum(coeff),2)
        self.assertEqual(sum(-i*c for i,c in enumerate(coeff,1)),1)
        k=.01; half=math.log(2)/(k*math.pi**2)
        self.assertAlmostEqual(half,7.02,places=2)
        self.assertAlmostEqual(math.exp(-9*k*math.pi**2*half),1/512)
        self.assertEqual(20+8*F(1,2)-3*F(1,512),F(12285,512))
    def test_software_performance_boundary(self):
        target=950
        self.assertEqual(F(940,1000),F(94,100))
        self.assertEqual(F(target,1000),F(95,100))
        self.assertLess(940,target)
        # A short mean need not make enough requests satisfy the deadline.
        samples=[1]*940+[3]*60
        self.assertLess(sum(samples)/len(samples),2)
        self.assertLess(sum(t<=2 for t in samples),target)

if __name__=='__main__':
    unittest.main()

