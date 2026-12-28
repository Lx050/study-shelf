"""Checks for the fourth public-reading batch; no network or private originals."""
import json
import unittest
from collections import Counter
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUGS = ['management','public-administration','organizational-behavior','advanced-algebra','heritage-environment']
class Links(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links = Counter(), []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids[a['id']] += 1
        if tag == 'a' and 'href' in a:
            self.links.append(a['href'])

class NewCases(unittest.TestCase):
    def test_source_paths_and_gaps(self):
        d=json.loads((ROOT/'data/public-learning-sources.json').read_text())
        cfg=json.loads((ROOT/'data/course-flow.json').read_text())
        refs={s['id']:s for s in d['sources']}
        added=set()
        for slug, pending in zip(SLUGS, [5,5,5,5,4]):
            c=d['courses'][slug]; added.update(c['refs'])
            home=(ROOT/'courses'/slug/'index.html').read_text()
            guide=(ROOT/'courses'/slug/'guide.html').read_text()
            h,g=Links(home), Links(guide)
            self.assertEqual(h.ids['open-sources'],1)
            self.assertIn(c['gap'],home)
            self.assertEqual(len(c['units']),2)
            self.assertEqual(sum(v['status']=='待补' for v in cfg[slug]['resources'].values()),pending)
            for ref in c['refs']:
                self.assertIn(refs[ref]['url'],h.links)
            for u in c['units']:
                target='open-unit-'+u['module']
                self.assertEqual(g.ids[target],1)
                self.assertIn('guide.html#'+target,h.links)
                self.assertIn(u['answer'],guide)
                self.assertGreaterEqual(len(u['steps']),4)
                self.assertTrue(set(u['refs'])<=set(c['refs']))
                self.assertTrue(all(refs[k]['url'] in g.links for k in u['refs']))
        self.assertEqual(len(added),14)
        self.assertEqual(len({refs[k]['url'] for k in added}),14)

    def test_management_and_behavior(self):
        self.assertEqual([510*100/500,470*100/500,450*100/500],[102,94,90])
        self.assertEqual((13-18)-(14-16),-3)
        self.assertEqual(F(24,9),F(8,3))
        self.assertEqual(F(24,6)*9,36)
        self.assertEqual(11-8,3)

    def test_algebra(self):
        f=lambda x:x**4+2*x**3-3*x+4
        self.assertEqual([f(1),f(-1)],[4,6])
        for x in range(-5,6):
            self.assertEqual((x*x-1)*(x*x+2*x+1)+5-x, f(x))
        T=lambda x,y,z:(x+2*y-z,2*x+4*y-2*z)
        self.assertEqual(T(-2,1,0),(0,0))
        self.assertEqual(T(1,0,1),(0,0))
        self.assertEqual([T(1,0,0),T(0,1,0),T(0,0,1)],[(1,2),(2,4),(-1,-2)])

    def test_climate(self):
        a,b = 7*90*4,7*55*8
        self.assertEqual((a,b,b-a), (2520,3080,560))
        self.assertEqual(F(90*4,55),F(72,11))
        self.assertEqual((90*4*60)//55,392)
        for r,spread in [([48,50,52,50],4),([40,60,40,60],20)]:
            self.assertEqual(sum(r)/4,50)
            self.assertEqual(max(r)-min(r),spread)

if __name__=='__main__': unittest.main()
