"""Check S6 worked answers, source roles, and rendered course entries."""
import itertools
import json
import math
import statistics
import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
SLUGS = ('data-structures', 'discrete-mathematics', 'signals-and-systems',
         'computer-architecture', 'experimental-data-analysis')

class Ids(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = []
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        identifier = dict(attrs).get('id')
        if identifier: self.ids.append(identifier)

class LearningBatchSix(unittest.TestCase):
    def test_binding(self):
        data = json.loads((ROOT/'data/public-learning-sources.json').read_text())
        lookup = {s['id']:s for s in data['sources']}
        refs = set()
        for slug in SLUGS:
            source = data['courses'][slug]
            home = ROOT/'courses'/slug/'index.html'
            guide = ROOT/'courses'/slug/'guide.html'
            self.assertEqual(Ids(home).ids.count('open-sources'), 1)
            self.assertIn(source['gap'], home.read_text())
            self.assertEqual(len(source['units']), 2)
            refs.update(source['refs'])
            for ident in source['refs']:
                self.assertIn(lookup[ident]['url'], home.read_text())
            for item in source['units']:
                self.assertEqual(Ids(guide).ids.count('open-unit-'+item['module']), 1)
                self.assertIn('guide.html#open-unit-'+item['module'], home.read_text())
                self.assertIn(item['answer'], guide.read_text())
                self.assertGreaterEqual(len(item['steps']), 4)
                self.assertTrue(set(item['refs']) <= set(source['refs']))
                self.assertFalse(set(item['refs']) & {'nwu-dm-identity','nwu-ds-fall26'})
        self.assertEqual(len(refs),15)

    def test_structures(self):
        h=[None,18,12,15,6,8,19]
        k=len(h)-1
        while k>1 and h[k//2]<h[k]:
            h[k],h[k//2]=h[k//2],h[k]
            k//=2
        self.assertEqual(h[1:],[19,12,18,6,8,15])
        h[1]=h.pop()
        k=1
        while 2*k<len(h):
            j=2*k
            if j+1<len(h) and h[j+1]>h[j]:j+=1
            if h[j]<=h[k]:break
            h[k],h[j]=h[j],h[k]
            k=j
        self.assertEqual(h[1:],[18,12,15,6,8])
        def orders(edges):
            return [''.join(p) for p in itertools.permutations('ABCD') if all(p.index(a)<p.index(b) for a,b in edges)]
        self.assertEqual(orders(['AC','BC','CD']),['ABCD','BACD'])
        self.assertEqual(orders(['AC','BC','CD','DB']),[])

    def test_discrete(self):
        # 7 disjoint Venn regions: A only, B only, C only, AB, AC, BC, ABC
        parts=[8,7,6,5,4,3,3]
        self.assertEqual([sum(parts[i] for i in ids) for ids in [(0,3,4,6),(1,3,5,6),(2,4,5,6)]],[20,18,16])
        self.assertEqual([sum(parts),sum(parts[:3])],[36,21])
        edges=lambda path: sorted(''.join(sorted(p)) for p in zip(path,path[1:]))
        full=sorted(['AB','BC','CD','AD','AC','AE','CE'])
        self.assertEqual(edges('ABCDAECA'),full)
        self.assertEqual(edges('EABC DAC'.replace(' ','')),[e for e in full if e!='CE'])

    def test_signals(self):
        h={0:2,1:1,2:-1}
        self.assertEqual([sum(w*h.get(n-k,0) for k,w in [(0,1),(2,-2)]) for n in range(-1,6)],[0,2,1,-5,-2,2,0])
        for n in range(-15,16):
            self.assertAlmostEqual(math.cos(math.tau*90*n/400),math.cos(math.tau*310*n/400))

    def test_architecture(self):
        def hits(ways):
            sets=[[] for i in range(4//ways)]; result=[]
            for block in [0,4,1,0,4,1]:
                s=sets[block%len(sets)]; occupied=block in s; result.append(occupied)
                if occupied:s.remove(block)
                elif len(s)==ways:s.pop(0)
                s.append(block)
            return result
        self.assertEqual(hits(1),[0,0,0,0,0,1])
        self.assertEqual(hits(2),[0,0,0,1,1,1])
        total=lambda t,n:(len(t)+n-1)*(max(t)+1)
        self.assertEqual([(total([6,4],n),total([3,3,4],n)) for n in (1,2)],[(14,15),(21,20)])

    def test_uncertainty(self):
        v=[9.8,10.0,10.0,10.2]
        self.assertEqual(statistics.mean(v),10)
        self.assertAlmostEqual(statistics.stdev(v),math.sqrt(.08/3))
        self.assertAlmostEqual(statistics.stdev(v)/2,.08165,places=5)
        self.assertAlmostEqual(math.sqrt(.2**2*2),.283,places=3)
        self.assertAlmostEqual(math.sqrt(.2**2*2+2*.3**2/3),.374,places=3)

if __name__=='__main__':
    unittest.main()
