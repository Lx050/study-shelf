"""Original answers, source boundaries and destinations for the third source batch."""
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
NEW = ('advanced-operating-systems','web-development','computer-basics','graduation-thesis','microcomputer-interface')

class IDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.refs = [], []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'a' and 'href' in a:
            self.refs.append(a['href'])

class BatchThree(unittest.TestCase):
    def test_page_frames(self):
        def simulate(refresh):
            order, faults, removed = [], 0, []
            for frame in (1,2,3,1,4,2):
                if frame in order:
                    if refresh:
                        order.remove(frame)
                        order.append(frame)
                else:
                    if len(order) == 3:
                        removed.append(order.pop(0))
                    order.append(frame)
                    faults += 1
            return faults, removed
        self.assertEqual(simulate(False), (4,[1]))
        self.assertEqual(simulate(True), (5,[2,3]))

    def test_independent_checks(self):
        self.assertEqual(urlencode([('q','ink art'),('page','2')]), 'q=ink+art&page=2')
        modes = {True: lambda v: v, False: lambda v: '默认'}
        self.assertEqual([m('山水') for m in modes.values()],['山水','默认'])
        x=13+(-6 & 255)
        self.assertEqual((x & 255, x >> 8), (7,1))
        self.assertEqual([n*F(1,2) for n in (24,18)],[12,9])
        old=(36,40,42,38); new=(30,34,40,32)
        self.assertEqual((sum(old)/4,sum(new)/4),(39,34))
        self.assertEqual(round(100*(sum(old)-sum(new))/sum(old),1),12.8)
        refs={}; self.assertEqual([refs.setdefault(key,len(refs)+1) for key in ('A','B','A')],[1,2,1])
        self.assertEqual((0x2ab3<<4)+0x13d,(0x2ab4<<4)+0x12d)
        self.assertEqual((0x2ab3<<4)+0x13d,0x2ac6d)
        self.assertEqual(1<<7 | 1<<4 | 1<<3,0x98)
        self.assertEqual([i+1 for i in range(8) if not (0xb6>>i)&1],[1,4,7])

    def test_integrated_sources(self):
        data=json.loads((ROOT/'data/public-learning-sources.json').read_text())
        cfg=json.loads((ROOT/'data/course-flow.json').read_text())
        sources={s['id']:s for s in data['sources']}
        self.assertEqual(len(sources),len(set(s['url'] for s in data['sources'])))
        new_refs=set()
        for slug in NEW:
            c=data['courses'][slug]
            ref_urls=[sources[s]['url'] for s in c['refs']]
            new_refs.update(c['refs'])
            self.assertEqual(len(c['units']),2)
            path=ROOT/'courses'/slug; guide=(path/'guide.html').read_text(); home=(path/'index.html').read_text()
            gids=IDs(); gids.feed(guide); aids=IDs();aids.feed(home)
            self.assertEqual(aids.ids.count('open-sources'),1)
            for ref in ref_urls: self.assertIn(ref.replace('&amp;','&'),aids.refs)
            for u in c['units']:
                anchor='open-unit-'+u['module']
                self.assertEqual(gids.ids.count(anchor),1)
                self.assertIn('guide.html#'+anchor,aids.refs)
                self.assertTrue(set(u['refs'])<=set(c['refs']))
                self.assertTrue(u['answer'] in guide and u['question'] in guide)
                if u.get('trace'):
                    self.assertIn(u['trace']['title'], guide)
            self.assertEqual(home.count('data-source-category='),6)
            self.assertIn(c['gap'],home)
            for k,v in cfg[slug]['resources'].items():
                self.assertRegex(home,'data-source-category="'+k+'".*?<span class="sf-status [^"]+">'+v['status']+'</span>')
        self.assertEqual(len(new_refs),18)

if __name__=='__main__': unittest.main()
