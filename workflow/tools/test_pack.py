"""Regression checks in disposable copies. No local project files are edited."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT=Path.cwd()
FLOW='workflow/tools/flow.py'
BOOK='workflow/publication/book.py'


class PackTest(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home=Path(temp.name)
        self.p=self.home/'chat'
        for part in ('tools','publication','models'):
            shutil.copytree(ROOT/'workflow'/part,self.p/'workflow'/part,
                            ignore=shutil.ignore_patterns('results','src','config.json',
                                                           '__pycache__','*.pyc'))
        for part in ('workflow/research','workflow/models/src','workflow/models/results',
                     'content/docs','static/figures'):
            (self.p/part).mkdir(parents=True,exist_ok=True)
        # The fixture has no static assets beyond figures, so it uses no cover.
        self.write('workflow/publication/book.json',
                   self.read('workflow/publication/book.json')|dict(cover=''))
        for name in ('sources','claims'):
            self.write('workflow/research/'+name+'.json',[])
        self.write('workflow/research/brief.json',dict(project='Example',question='How?',mode='catalog'))
        self.write('workflow/log.jsonl','')
        self.write('hugo.toml','title = "Example"\n')
        for path in ['content/_index.md','content/docs/_index.md']:
            self.write(path,'---\ntitle: "An example"\n---\n\nA synopsis.\n')
        self.write('content/docs/00-introduction.md',
                   '---\ntitle: "Introduction"\nweight: 9\n---\n\nQuestion.\n')
        self.write('workflow/plan.json',[
            self.task('first'),self.task('audit',gate=True),self.task('last')])
        self.flow('refresh')

    def task(self,key,**kw):
        return dict(id=key,title=key,phase='example',task='Test the package.',
                    done='the test passes',**kw)

    def write(self,name,value):
        (self.p/name).write_text(value if isinstance(value,str) else json.dumps(value))

    def read(self,name):
        return json.loads((self.p/name).read_text())

    def execute(self,cmd,*,where=None,fails=False):
        r=subprocess.run([sys.executable,*cmd],cwd=where or self.p,capture_output=True,text=True)
        self.assertEqual(bool(r.returncode),fails,r.stderr or r.stdout)
        return r

    def flow(self,*args,**kw):
        return self.execute([FLOW,*args],**kw)

    def finish(self,**kw):
        r=self.read('build/report.json')
        r.update(summary='Regression test',checks=['Temporary copy'],**kw)
        self.write('build/report.json',r)
        self.flow('finish')
        self.flow('check')

    def test_manual_extra_and_repair(self):
        local=self.home/'author'
        shutil.copytree(self.p,local)
        self.flow('begin')
        self.write('README.md','Manual text.')
        self.finish(manual=['README.md'])
        update=self.p/'build/update.zip'
        with ZipFile(update) as z:
            self.assertNotIn('README.md',z.namelist())
        self.flow('apply',update,where=local)
        self.assertFalse((local/'README.md').exists())
        (local/'README.md').write_text('Manual text.')
        self.flow('check',where=local)
        self.flow('apply',update,where=local,fails=True)
        self.flow('begin-extra')
        self.finish(title='A new idea')
        self.assertEqual(self.read('workflow/status.json')['next'],'audit')
        self.flow('begin')
        self.finish(verdict='repair',insert=[dict(reason='Missing source',title='Fix claim',task='Fix X.',done='X holds')])
        self.assertEqual([x['title'] for x in self.read('workflow/plan.json')],
                         ['Fix claim','Recheck — audit','last'])
        self.flow('begin')
        self.finish()
        self.flow('begin')
        self.finish(verdict='sound')
        self.assertEqual(self.read('workflow/status.json')['next'],'last')
        self.write('workflow/prompts/example/first.md','Tampered')
        self.flow('check',fails=True)

    def test_single_review_without_recheck(self):
        self.write('workflow/plan.json',[
            self.task('check',gate=True,recheck=False),self.task('last')])
        self.flow('refresh')
        self.assertIn('no recheck',(self.p/'workflow/next.md').read_text())
        self.flow('begin')
        r=self.read('build/report.json')
        two=[dict(reason='Blocked verification',title='Fix A',task='Fix A.',done='A holds'),
             dict(reason='Missing data',title='Fix B',task='Fix B.',done='B holds')]
        r.update(summary='Regression test',checks=['Temporary copy'],verdict='repair',insert=two)
        self.write('build/report.json',r)
        self.flow('finish',fails=True)
        self.finish(verdict='repair',insert=two[:1])
        self.assertEqual([x['title'] for x in self.read('workflow/plan.json')],
                         ['Fix A','last'])

    def test_conflict_and_snapshot(self):
        local=self.home/'author'
        self.write('README.md','Original')
        shutil.copytree(self.p,local)
        self.flow('begin')
        self.write('README.md','Packaged')
        self.finish()
        (local/'README.md').write_text('Local work')
        update=self.p/'build/update.zip'
        self.flow('apply',update,where=local,fails=True)
        self.assertEqual((local/'workflow/log.jsonl').read_text(),'')
        self.assertEqual((local/'README.md').read_text(),'Local work')
        (local/'README.md').write_text('Original')
        self.flow('apply',update,where=local)
        self.assertEqual((local/'README.md').read_text(),'Packaged')
        self.flow('zip')
        with ZipFile(self.p/'build/project.zip') as z:
            self.assertFalse(any(k.startswith('build/') for k in z.namelist()))
            self.assertIn('workflow/log.jsonl',z.namelist())

    def test_layout_selection(self):
        (self.p/'layouts').mkdir()
        path='layouts/all.html'
        self.write(path,'A local template')
        for first,with_layouts,expected in (
                ('seed',False,True),('boundary',False,False),('public',True,True)):
            self.write('workflow/plan.json',[self.task(first,with_layouts=with_layouts)])
            self.flow('refresh')
            self.flow('zip')
            with ZipFile(self.p/'build/project.zip') as z:
                self.assertEqual(path in z.namelist(),expected)
                self.assertIn('hugo.toml',z.namelist())
                self.assertIn('workflow/setup.md',z.namelist())
        self.flow('zip-full')
        with ZipFile(self.p/'build/project_full.zip') as z:
            self.assertEqual(z.read(path),b'A local template')
        self.assertIn('mkdir Example',(self.p/'workflow/setup.md').read_text())

    def test_expand(self):
        self.write('workflow/plan.json',[self.task('select'),self.task('source',repeat='papers'),
            self.task('map'),self.task('core',repeat='chapters'),self.task('compute'),
            self.task('run',experiment=True),self.task('end')])
        self.flow('refresh')
        self.flow('begin')
        self.finish(papers=[dict(label='L01',focus='Check p. 5.',attach=['Attach study.pdf'])])
        self.assertIn('study.pdf',(self.p/'workflow/next.md').read_text())
        self.flow('begin')
        self.finish()
        self.flow('begin')
        self.finish(chapters=[dict(label='Chapter 1',focus='01-method.md')])
        self.flow('begin')
        self.finish()
        self.flow('begin')
        self.finish(experiment=False)
        self.assertEqual(self.read('workflow/status.json')['next'],'end')

    def test_chapter_local_links_and_notes(self):
        for n in (1,2):
            self.write(f'content/docs/0{n}-method.md',
                f'---\ntitle: "Chapter {n}: Method"\nweight: {n*10}\n---\n\n'
                f'*How?*\n\nRead [Chapter 2](02-method.md).[^1]\n\n'
                f'## {n}.1 Method {{#sec-{n}-1}}\n\n[Meaning](#practical-meaning)\n\n'
                '## What this means in practice {#practical-meaning}\n\nUse it.\n\n'
                f'[^1]: Note for chapter {n}.\n')
        self.execute([BOOK,'assemble'])
        md=(self.p/'build/manuscript.md').read_text()
        for n in (1,2):
            self.assertIn(f'[^0{n}-method-1]',md)
            self.assertIn(f'(#0{n}-method--practical-meaning)',md)
        self.write('content/docs/01-method.md',md.split('## ')[0])
        self.execute([BOOK,'check'],fails=True)

    def test_focus_and_context(self):
        helper = 'workflow/tools/focus.py'
        chapter = 'content/docs/01-case.md'
        self.write(chapter, '---\ntitle: "Chapter 1: Case"\nweight: 10\n---\n\nOpening\n\n'
                   '## 1.1 Example\n\nExampleFunction()\n\n'
                   '## What this means in practice {#practical-meaning}\n\nEnding\n')
        self.write('workflow/research/brief.json',dict(project='Example',question='How?',mode='catalog',
                   chapters=[dict(label='Chapter 1',file=chapter,focus='Check the example')]))
        self.flow('refresh')
        for name in ('next','ad_hoc'):
            prompt = (self.p/f'workflow/{name}.md').read_text()
            self.assertIn('Read workflow/context.md',prompt)
            self.assertNotIn('Read workflow/project.md',prompt)
        self.assertLessEqual(len((self.p/'workflow/context.md').read_text().split()),1500)
        self.write('workflow/status.json',dict(open=['Chapter 1: issue','Chapter 10: other']))
        self.write('workflow/research/claims.json',[dict(id='C1',home=chapter,claim='one',status='supported'),
                                                  dict(id='C2',home='other')])
        self.write('workflow/research/chapter_map.md','| Ch. 1 | `a.qc` | `Home` |')
        self.write('workflow/research/code_inventory.json',dict(functions=[
            dict(file='a.qc',function=name) for name in ('Home','ExampleFunction','Unrelated')]))
        def extract(*args):
            return self.execute([helper,*args]).stdout
        short=extract('short')
        self.assertIn('Opening',short)
        self.assertIn('Ending',short)
        self.assertNotIn('ExampleFunction',short)
        self.assertEqual(json.loads(extract('claims','1'))['id'],'C1')
        self.assertEqual(extract('issues','1').strip(),'1 Chapter 1: issue')
        self.assertEqual(len(extract('functions','1','--full').splitlines()),2)
        self.assertTrue(json.loads(extract('functions','1','--full','-q','Home'))['home_here'])
        self.execute([helper,'claims','0'],fails=True)

    def test_followup_requires_reason(self):
        self.flow('begin')
        r=self.read('build/report.json')
        r.update(summary='Test',checks=['Test'],insert=[dict(title='Extra',task='Read',done='Done')])
        self.write('build/report.json',r)
        self.flow('finish',fails=True)
        self.assertEqual(self.read('workflow/status.json')['next'],'first')

    def test_study(self):
        self.write('workflow/models/config.json',dict(run_id='r01',seed=17))
        self.write('workflow/models/src/test_control.py',
                   'import unittest\nclass Test(unittest.TestCase):\n def test_control(self): self.assertEqual(2+2,4)\n')
        self.write('workflow/models/src/run.py',
            'import json,sys,random\nfrom pathlib import Path\n'
            'r=random.Random(json.loads(Path(sys.argv[1]).read_text())["seed"])\n'
            'a=[r.randrange(20) for _ in range(5)]\n'
            'out=Path(sys.argv[2])\n(out/"summary.json").write_text(json.dumps(sum(a)))\n'
            '(out/"raw.jsonl").write_text("\\n".join(map(str,a)))\n')
        for cmd in ['test','run','record','run','compare']:
            self.execute(['workflow/models/manage.py',cmd])
        self.execute(['workflow/models/manage.py','record'],fails=True)


if __name__=='__main__':
    result=unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(PackTest).run(result)
    for _,details in result.failures+result.errors: print(details,file=sys.stderr)
    sys.exit(not result.wasSuccessful())
