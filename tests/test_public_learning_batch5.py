"""Independent arithmetic and provenance checks for five public-reading extensions."""
import json
import unittest
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path
from statistics import median

ROOT=Path(__file__).resolve().parents[1]
SLUGS=('computer-graphics','digital-image-processing','mathematical-analysis','optics','microeconomics')

class Tags(HTMLParser):
    def __init__(self, path):
        super().__init__(); self.ids=[]; self.links=[]
        self.feed(path.read_text())
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])

class PublicLearningFive(unittest.TestCase):
    def test_routes_and_source_boundaries(self):
        data=json.loads((ROOT/'data/public-learning-sources.json').read_text())
        cfg=json.loads((ROOT/'data/course-flow.json').read_text())
        lookup={s['id']:s for s in data['sources']}
        used=set()
        for slug in SLUGS:
            c=data['courses'][slug]; used.update(c['refs'])
            base=ROOT/'courses'/slug
            home,guide=Tags(base/'index.html'),Tags(base/'guide.html')
            self.assertEqual(len(c['units']),2)
            self.assertEqual(home.ids.count('open-sources'),1)
            self.assertEqual(sum(v['status']=='待补' for v in cfg[slug]['resources'].values()),4)
            self.assertIn(c['gap'],(base/'index.html').read_text())
            self.assertTrue(all(lookup[r]['url'] in home.links for r in c['refs']))
            for u in c['units']:
                anchor='open-unit-'+u['module']
                self.assertEqual(guide.ids.count(anchor),1)
                self.assertIn('guide.html#'+anchor,home.links)
                self.assertGreaterEqual(len(u['steps']),4)
                self.assertIn(u['answer'],(base/'guide.html').read_text())
                self.assertTrue(all(lookup[r]['url'] in guide.links for r in u['refs']))
                self.assertNotIn('nwu-micro-2017',u['refs'])
        self.assertEqual(len(used),15)
        self.assertEqual(len({lookup[r]['url'] for r in used}),15)

    def test_graphics_and_images(self):
        hits=sum(x+y<=F('.9') for x in [F('.25'),F('.75')] for y in [F('.25'),F('.75')])
        area=F('.9')**2/2
        blend=lambda coverage: coverage+(1-coverage)*F('.2')
        self.assertEqual([hits,blend(F(hits,4)),blend(area)],[1,F('.4'),F('.524')])
        lerp=lambda a,b:tuple(x+(y-x)*F(1,4) for x,y in zip(a,b))
        def curve(b):
            return lerp(lerp((0,0),b),lerp(b,(12,0)))
        self.assertEqual([curve((4,8)),curve((4,10))],[(F('2.25'),3),(F('2.25'),F('3.75'))])
        for n,expect in [(1,30),(3,70)]:
            window=[10]*(9-n)+[190]*n
            self.assertEqual((sum(window)/9,median(window)),(expect,10))
        square=[(x,y) for x in (-1,0,1) for y in (-1,0,1)]
        cross=[(x,y) for x,y in square if x*y==0]
        def grow(mask):return {(u+x,y) for u in (0,2) for x,y in mask}
        self.assertEqual([len(grow(cross)),len(grow(square))],[9,15])

    def test_analysis_and_optics(self):
        err=lambda n:abs(F(4*n+1,2*n+3)-2)
        self.assertGreaterEqual(err(123),F(1,50)); self.assertLess(err(124),F(1,50))
        for n in [1,5,20,100]:
            self.assertGreaterEqual(sum(F(1,k) for k in range(n+1,2*n+1)),F(1,2))
        displacement=F('41.8')-F('4.0')
        self.assertEqual(2*displacement*1000/120,630)
        self.assertLess(abs(2*displacement*1000/119-F('635.3')),F(1,10))
        l,r=F('-7.1'),F('4.9')
        self.assertEqual(((l+r)/2,r-l),(F('-1.1'),12))
        self.assertEqual(F('0.0006')*1500/((r-l)/2),F('0.15'))

    def test_economics(self):
        self.assertEqual(F(-30,105)/F(2,9),-F(9,7))
        self.assertEqual(90*10-120*8,-60)
        b=lambda q:24-F(q,2)
        s=lambda q:6+F(q,4)
        self.assertEqual(b(24),s(24))
        self.assertEqual((b(20),s(20),b(20)-s(20)),(14,11,3))
        self.assertEqual((20*3,F((24-20)*3,2)),(60,6))

if __name__=='__main__':
    unittest.main()
