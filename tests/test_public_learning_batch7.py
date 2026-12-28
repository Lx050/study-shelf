"""Check S7 worked answers, source boundaries, and the trifilar-pendulum correction."""
import json
import math
import unittest
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class IDs(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.values = []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        if 'id' in dict(attrs):
            self.values.append(dict(attrs)['id'])

class S7(unittest.TestCase):
    def test_sources(self):
        slugs = ['digital-circuits', 'circuit-analysis', 'physics-experiment',
                 'accounting', 'immovable-heritage-conservation']
        data = json.loads((ROOT/'data/public-learning-sources.json').read_text())
        lookup = {s['id']: s for s in data['sources']}
        ids = set()
        for slug in slugs:
            c = data['courses'][slug]
            ids.update(c['refs'])
            home = (ROOT/'courses'/slug/'index.html').read_text()
            guide = (ROOT/'courses'/slug/'guide.html').read_text()
            anchors = IDs(guide).values
            self.assertEqual(IDs(home).values.count('open-sources'), 1)
            self.assertEqual(home.count('data-source-category='), 6)
            self.assertIn(c['gap'], home)
            self.assertEqual(len(c['units']), 2)
            for u in c['units']:
                anchor = 'open-unit-' + u['module']
                self.assertEqual(anchors.count(anchor), 1)
                self.assertIn('guide.html#' + anchor, home)
                self.assertGreaterEqual(len(u['steps']), 4)
                self.assertTrue(set(u['refs']) <= set(c['refs']))
                self.assertIn(u['answer'], guide)
            for ref in c['refs']:
                self.assertIn(lookup[ref]['url'], home)
        self.assertEqual(len(ids), 16)

    def test_logic(self):
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    n = 4*a + 2*b + c
                    self.assertEqual((c,1-c,c,c)[2*a+b], n in (1,2,5,7))
        state=0
        seen=[]
        for e in (1,1,0,1,1,1):
            state = (state+e)%4
            seen.append(state)
        self.assertEqual(seen, [1,2,2,3,0,1])

    def test_electricity(self):
        par = lambda a,b: a*b/(a+b)
        self.assertEqual(par(F(6),3), 2)
        self.assertEqual(15*F(2,8), F(15,4))
        self.assertEqual(F(38,38+2), F(95,100))
        tau = par(F(4000),8000)*F(150,1_000_000)
        self.assertEqual(tau,F(2,5))
        self.assertAlmostEqual(8-6/math.e, 5.79, places=2)
        self.assertAlmostEqual(float(tau)*math.log(6), .717, places=3)

    def test_physics(self):
        gap=(F('29.2')-F('12.0'))/4
        self.assertEqual(2*gap*40,344)
        self.assertAlmostEqual((1.328-.500)/2e14*1.60e-19,6.624e-34,delta=1e-37)
        self.assertAlmostEqual(1.984/4.14e-15,4.79e14,delta=.005e14)
        d=json.loads((ROOT/'courses/physics-experiment/study.json').read_text())
        topic=next(m for m in d['modules'] if m['id']=='m04')
        self.assertNotIn('三线摆（恒力矩法）',topic['summary'])
        self.assertIn('K[(M₀＋m)T₁²－M₀T₀²]',topic['worked_example']['solution'])
        # Equal measured periods under different loads need not give zero inertia.
        self.assertEqual((3*2**2-2*2**2),4)
        self.assertIn('惯量',next(q['answer'] for q in d['questions'] if q['id']=='q16'))

    def test_accounts_and_conservation(self):
        self.assertEqual(18000-9000/3-4500,10500)
        self.assertEqual(6000-9000,-3000)
        self.assertEqual(50600+4200-3600,49950+1500+100-350)
        self.assertEqual(50600+4200-3600,51200)
        land=F(4)*F('2.5')/200
        self.assertEqual((24+18-6)*land,F('1.80'))
        self.assertEqual((30-24)*land,F('.30'))
        self.assertEqual(F(30-24,24), F(1,4))
        self.assertEqual((F('4.0')-F('.2'))-(F('2.0')+F('.2')),F('1.6'))

if __name__=='__main__':
    unittest.main()
