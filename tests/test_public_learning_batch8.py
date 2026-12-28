"""Keep S8 example outputs, evidence categories and reference links reproducible."""
import itertools
import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as F
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from validate_library import contains_local_path
from public_learning import ledger
SLUGS = ('database-systems','java','crowds-and-networks','software-testing','artificial-intelligence')


class Tags(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.hrefs = [], []
        self.feed(path.read_text())
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag=='a' and 'href' in a: self.hrefs.append(a['href'])


class S8(unittest.TestCase):
    def test_materials_and_anchors(self):
        data,lookup=ledger()
        flow=json.loads((ROOT/'data/course-flow.json').read_text())
        refs=set()
        for slug,n_missing in zip(SLUGS,(2,3,3,3,3)):
            home=Tags(ROOT/'courses'/slug/'index.html')
            guide=Tags(ROOT/'courses'/slug/'guide.html')
            c=data['courses'][slug]; refs.update(c['refs'])
            self.assertEqual(sum(v['status']=='待补' for v in flow[slug]['resources'].values()),n_missing)
            self.assertEqual(home.ids.count('open-sources'),1)
            self.assertEqual(len(c['units']),2)
            for rid in c['refs']: self.assertIn(lookup[rid]['url'],home.hrefs)
            for u in c['units']:
                anchor='open-unit-'+u['module']
                self.assertEqual(guide.ids.count(anchor),1)
                self.assertIn('guide.html#'+anchor,home.hrefs)
                self.assertGreaterEqual(len(u['steps']),4)
                for rid in u['refs']: self.assertIn(lookup[rid]['url'],guide.hrefs)
                self.assertEqual(len(u['trace']['cols']),3)
        self.assertEqual(len(refs),18)

    def test_local_path_policy(self):
        src=ledger()[1]['cornell-ncm-ties']['url']
        ok=f'<a href="{src}">公开教材</a>'
        self.assertFalse(contains_local_path(ok,(src,)))
        for bad in ['/tmp/private.png','file:///home/student/x','<a href="/home/student/file">本地</a>','/home/student/x']:
            self.assertTrue(contains_local_path(ok+bad,(src,)))
        self.assertTrue(contains_local_path('<a href="https://some-other.example/home/person">missing review</a>',(src,)))

    def test_database(self):
        with sqlite3.connect(':memory:') as db:
            db.execute('CREATE TABLE R(P TEXT,S TEXT,T TEXT)')
            db.executemany('INSERT INTO R VALUES(?,?,?)',[('甲','01','林'),('乙','02','林')])
            original=set(db.execute('SELECT * FROM R'))
            wrong=set(db.execute('SELECT P,S,T FROM (SELECT DISTINCT P,T FROM R) NATURAL JOIN (SELECT DISTINCT S,T FROM R)'))
            good=set(db.execute('SELECT P,S,T FROM (SELECT DISTINCT P,S FROM R) NATURAL JOIN (SELECT DISTINCT S,T FROM R)'))
            self.assertEqual(wrong-original,{('甲','02','林'),('乙','01','林')})
            self.assertEqual(good,original)
        ops=[(1,'r','A'),(2,'w','A'),(3,'r','B'),(1,'w','B'),(3,'w','C'),(2,'r','C')]
        def serial(xs):
            edges={(a,b) for (a,t,x),(b,u,y) in itertools.combinations(xs,2) if a!=b and x==y and 'w' in (t,u)}
            return [p for p in itertools.permutations([1,2,3]) if all(p.index(a)<p.index(b) for a,b in edges)]
        self.assertEqual(serial(ops),[(3,1,2)])
        self.assertEqual(serial(ops[:-2]+ops[-2:][::-1]),[])

    @unittest.skipUnless(shutil.which('java'), 'Java runtime not installed')
    def test_real_java(self):
        codes=[u['code'] for u in ledger()[0]['courses']['java']['units']]
        with tempfile.TemporaryDirectory() as tmp:
            for name,code,lines,old,new in (
                ('TagDemo',codes[0],['[发光]','[普通]'],'System.out.println(b.show());','System.out.println(a.level());'),
                ('ReadDemo',codes[1],['AD4','ACD-2','BD-1'],'} catch (NumberFormatException e) {','} catch (Exception e) { return -9; } catch (NumberFormatException e) {')):
                source=Path(tmp)/(name+'.java')
                source.write_text(code)
                compiler=shutil.which('javac')
                cmd=([compiler] if compiler else ['java','-m','jdk.compiler/com.sun.tools.javac.Main'])+['-source','17','-target','17',str(source)]
                result=subprocess.run(cmd,capture_output=True,text=True)
                self.assertEqual(result.returncode,0,result.stderr)
                self.assertEqual(subprocess.check_output(['java','-cp',tmp,name],text=True).splitlines(),lines)
                self.assertIn(old,code)
                source.write_text(code.replace(old,new))
                self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)

    def test_networks(self):
        edges=['AB','AC','BC','CD','DE','DF','EF']
        def step(active):
            new=set(active)
            for v in 'ABCDEF':
                nbr={e.replace(v,'') for e in edges if v in e}
                if 2*len(nbr & active)>=len(nbr):new.add(v)
            return new
        self.assertEqual(step(step(set('AB'))),set('ABC'))
        self.assertEqual(step(set('AE')),set('ABEF'))
        self.assertEqual(step(step(set('AE'))),set('ABCDEF'))
        out=['B','AC','BD','B']; vec=[F(1,4)]*4
        for expected in [[15,55,15,15],[27,35,27,11]]:
            vec=[F(1,20)+F(4,5)*sum(w/len(o) for w,o in zip(vec,out) if v in o) for v in 'ABCD']
            self.assertEqual(vec,[F(x,100) for x in expected])
            self.assertEqual(sum(vec),1)

    def test_branch_orders_and_hmm(self):
        leaves={'A':[7,10,9],'B':[4,9,1],'C':[8,3,6]}
        def solve(order):
            alpha=float('-inf');count=0
            for branch in order:
                beta=float('inf')
                for x in leaves[branch]:
                    count+=1;beta=min(beta,x)
                    if beta<=alpha:break
                alpha=max(alpha,beta)
            return alpha,count
        self.assertEqual(solve('ABC'),(7,6));self.assertEqual(solve('CBA'),(7,9))
        weights=[F(a*b*c,1000) for a,b,c in [(6,4,7),(6,6,8),(4,8,7),(4,2,8)]]
        self.assertEqual((weights[0]+weights[2])/sum(weights),F(49,93))
        self.assertEqual(weights.index(max(weights)),1)
        self.assertEqual(max(weights)/sum(weights),F(12,31))

    def test_testing_counterexamples(self):
        rows=[('N',0),('S',1),('N',2),('N',3),('N',4),('N',5),('S',6)]
        spec=lambda t,q:1<=q<=(3 if t=='S' else 5)
        actual=lambda t,q:1<=q<=5
        self.assertTrue(all(spec(*r)==actual(*r) for r in rows+[('S',3)]))
        self.assertNotEqual(spec('S',4),actual('S',4))
        oracle=lambda student,delivery:10-2*student+3*delivery
        impl=lambda student,delivery:13 if delivery else 10-2*student
        self.assertEqual([(a,b) for a,b in itertools.product((0,1),repeat=2) if oracle(a,b)!=impl(a,b)],[(1,1)])
        self.assertEqual((oracle(1,1),impl(1,1)),(11,13))


if __name__=='__main__':
    unittest.main()
