"""Maintain the distinction between actually read sources and catalog-only entries."""
import json, sys, unittest
from copy import deepcopy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from primary_sources import check_web_sources, use_web_reader
S='human-computer-interaction'
class WebEvidence(unittest.TestCase):
    def setUp(self):
        self.s=json.loads((ROOT/'courses'/S/'study.json').read_text())
        self.l=json.loads((ROOT/'data/course-materials'/f'{S}.json').read_text())
    def test_honest_ledger(self):
        self.assertTrue(use_web_reader(S,self.s))
        self.assertFalse(use_web_reader('java',self.s))
        self.assertEqual(check_web_sources(S,self.s,self.l),[])
    def test_no_archive_claims_or_original_links(self):
        for key,val in [('complete',True),('downloaded',1),('bytes',100),('expected',0)]:
            l=deepcopy(self.l);l[key]=val;self.assertTrue(check_web_sources(S,self.s,l))
        for key in ['source_page','download_url','sha256','local_file','processed_text']:
            l=deepcopy(self.l);l['records'][0][key]='x';self.assertTrue(check_web_sources(S,self.s,l))
    def test_primary_sources_only(self):
        for url in ['http://www.w3.org/', 'https://www.w3.org.example.com/','https://user@www.w3.org/']:
            s=deepcopy(self.s);s['primary_sources'][0]['url']=url;self.assertTrue(check_web_sources(S,s,self.l))
        s=deepcopy(self.s);s['questions'][0]['origin']='adapted';self.assertTrue(check_web_sources(S,s,self.l))
if __name__=='__main__':unittest.main()
