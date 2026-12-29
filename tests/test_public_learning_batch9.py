"""Regression checks for the S9 in-page reading and original worked examples."""
from fractions import Fraction as F
from pathlib import Path
from math import cos, sin, tau, isclose
from html.parser import HTMLParser
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from public_learning import ledger

class Tags(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links = [], []
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag == 'a' and 'href' in a: self.links.append(a['href'])

class S9(unittest.TestCase):
    def test_evidence_and_reading(self):
        batch = {'complex-analysis':3, 'college-physics':3, 'engineering-drawing':4,
                 'project-management':4, 'operating-systems':2}
        data, sources = ledger()
        cats = json.loads((ROOT/'data/course-flow.json').read_text())
        refs, figs = set(), set()
        for slug, gaps in batch.items():
            c = data['courses'][slug]
            refs.update(c['refs'])
            home = Tags(ROOT/'courses'/slug/'index.html')
            guide = Tags(ROOT/'courses'/slug/'guide.html')
            modules = {m['id'] for m in json.loads((ROOT/'courses'/slug/'study.json').read_text())['modules']}
            self.assertEqual(sum(v['status']=='待补' for v in cats[slug]['resources'].values()), gaps)
            self.assertEqual(home.ids.count('open-sources'), 1)
            self.assertEqual(len(c['units']), 2)
            for r in c['refs']: self.assertIn(sources[r]['url'], home.links)
            for u in c['units']:
                self.assertIn(u['module'], modules)
                target = 'open-unit-'+u['module']
                self.assertEqual(guide.ids.count(target), 1)
                self.assertIn('guide.html#'+target, home.links)
                self.assertGreaterEqual(len(u['steps']), 4)
                self.assertEqual(len(u['trace']['cols']), 3)
                for r in u['refs']: self.assertIn(sources[r]['url'], guide.links)
                if u.get('figure'): figs.add(u['figure'])
        self.assertEqual(len(refs), 16)
        self.assertEqual(figs, {'s9-projection', 's9-pv'})

    def test_complex(self):
        def contour(r, sign, n=1024):
            result = 0j
            for k in range(n):
                t = sign*tau*k/n; z = r*complex(cos(t),sin(t))
                result += ((z+2)/(z-1)**2)*(1j*z*sign*tau/n)
            return result
        for r,d,y in [(.5,1,0),(2,1,tau*1j),(2,-1,-tau*1j)]:
            self.assertLess(abs(contour(r,d)-y),1e-10)
        for z in [.4,2.0,6.0]:
            near = lambda a,n: -(z/a)**n/a
            far = lambda a,n: (a/z)**n/z
            estimate = sum(-.5*(near if abs(z)<1 else far)(1,n)+.5*(near if abs(z)<3 else far)(3,n) for n in range(160))
            self.assertAlmostEqual(estimate,1/((z-1)*(z-3)))
        self.assertEqual([0,-F(1,2),-F(1,2)+F(1,2)],[0,-F(1,2),0])

    def test_physics_and_projections(self):
        for frame, start, end in [(0,F(5,2),F(1,4)),(F(1,2),F(9,4),0)]:
            u,v = 2-frame,-1-frame; common=(u+v)/2
            self.assertEqual((u*u+v*v)/2,start)
            self.assertEqual(common**2,end)
            self.assertEqual(start-end,F(9,4))
        dU = F(3,2)*(3*200-2*100)
        self.assertEqual((dU,dU+200*(3-2),dU+100*(3-2)),(600,800,700))
        self.assertEqual(24**2+18**2,30**2)
        self.assertEqual(24**2+18**2+18**2,6**2*34)
        self.assertEqual(18**2+18**2,18**2*2)
        self.assertEqual((80*F(1,2)*F(3,4),56-16,80-56),(30,40,24))

    def test_project_and_os(self):
        def network(b,c):
            a,d,e=2,1,2
            return max(a+b+e,a+c+d+e)
        self.assertEqual([network(b,c) for b,c in [(6,4),(4,4),(6,2),(5,4)]],[10,9,10,9])
        self.assertEqual([p>=70 for p in (69,70,71)],[False,True,True])
        arr=[0,1,2]
        def simulate(shortest):
            left=[6,3,1];first={};finish={}; trace=[]
            for t in range(10):
                ready=[i for i in range(3) if arr[i]<=t and left[i]]
                j=min(ready,key=(lambda i:(left[i],i)) if shortest else (lambda i:arr[i]))
                first.setdefault(j,t)
                trace.append(j);left[j]-=1
                if left[j]==0:finish[j]=t+1
            return ''.join('ABC'[i] for i in trace),[finish[i]-arr[i] for i in range(3)],[first[i]-arr[i] for i in range(3)]
        self.assertEqual(simulate(False),('AAAAAABBBC',[6,8,8],[0,5,7]))
        self.assertEqual(simulate(True),('ABCBBAAAAA',[10,4,1],[0,0,0]))
        def phys(i):
            v,off=divmod(i,1024)
            return {3:9,4:2}[v]*1024+off
        self.assertEqual((phys(4095),phys(4096),phys(4096)-phys(4095)),(10239,2048,-8191))

if __name__ == '__main__':
    unittest.main()
