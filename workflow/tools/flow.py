"""A file-based queue, append-only task receipts and checked update packages."""
from __future__ import annotations
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile
from zipfile import ZipFile, ZIP_DEFLATED, BadZipFile
import json
import re
import subprocess
import sys
import web

W, B = Path('workflow'), Path('build')
P, LOG, BRIEF = W/'plan.json', W/'log.jsonl', W/'research/brief.json'
SESSION, REPORT = B/'session.json', B/'report.json'
IGNORE = {'.git', '.venv', '__pycache__', '__MACOSX', '.pytest_cache', '.DS_Store',
          '.idea', '.vscode', '.ruff_cache', '.mypy_cache', '.hugo_build.lock'}
EXCLUDED = {'build', 'public', 'resources', 'project.zip', 'project_full.zip', 'update.zip'}
MARKER = '__update__.json'


def need(test, message):
    if not test:
        raise ValueError(message)
    return test


def encode(item):
    return json.dumps(item, indent=2, ensure_ascii=False) + '\n'


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def save(path, text):
    if path.exists() and path.read_bytes() == text.encode():
        return
    path.parent.mkdir(exist_ok=True, parents=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(text.encode())
    Path(tmp.name).chmod(0o644)
    Path(tmp.name).replace(path)


def digest(data):
    return sha256(data).hexdigest()


def excluded(rel):
    return (rel.parts[0] in EXCLUDED or tuple(rel.parts[:2]) == ('workflow','private')
            or rel.suffix in ('.pyc','.pyo','.swp')
            or any(p in IGNORE or p.startswith(('._','.env')) for p in rel.parts))


def paths(directory=Path('.')):
    for p in sorted(directory.iterdir()):
        if excluded(p):
            continue
        need(not p.is_symlink(), f'Working ZIP cannot follow symlink {p}')
        if p.is_dir():
            yield from paths(p)
        elif p.is_file():
            yield p


def manifest():
    return {p.as_posix(): digest(p.read_bytes()) for p in paths()}


def archive(name, files, extra=None):
    B.mkdir(exist_ok=True)
    target = B/name
    temp = B/(name+'.tmp')
    with ZipFile(temp, 'w', ZIP_DEFLATED) as z:
        if extra is not None:
            z.writestr(MARKER, encode(extra))
        for rel in sorted(files):
            z.write(rel,rel)
    with ZipFile(temp) as z:
        need(z.testzip() is None, 'Corrupt archive')
    temp.replace(target)


def log():
    records = []
    for i,line in enumerate(LOG.read_text().splitlines(),1):
        item = json.loads(line)
        need(item['sequence'] == i, 'Broken task history')
        path = Path(item['prompt'])
        need(digest(path.read_bytes()) == item['prompt_hash'],
             f'Restore the archived prompt at {path}')
        records.append(item)
    return records


def mdrow(values):
    return '| ' + ' | '.join(str(v).replace('|','\\|').replace('\n',' ')
                             for v in values) + ' |\n'


def prompt_path(t):
    return W/'prompts'/t['phase']/(t['id']+'.md')


def validate(tasks, records):
    ids = {r['id'] for r in records}
    need(len(ids) == len(records),'Duplicate task in history')
    for t in tasks:
        for key in ('id','phase','title','task','done'):
            need(isinstance(t.get(key),str) and t[key].strip(),f'Missing {key} in {t}')
        for key in ('id','phase'):
            need(re.fullmatch('[a-z0-9_]+',t[key]),f'Invalid {key} in {t}')
        need(t['id'] not in ids, 'Task ID reused: '+t['id'])
        ids.add(t['id'])
        need(isinstance(t.get('attach',[]),list),'Use a list of attachments')
    if tasks:
        need('repeat' not in tasks[0], 'Expand the next task into named instances')


def prompt(t):
    extra = t['id'] == 'extra'
    source = 'The current build/project.zip, including workflow/.'
    if t['id']=='seed':
        source = 'The complete starter ZIP, including layouts/ and workflow/.'
    elif t.get('with_layouts'):
        source = 'Run make zip in the local project. This task includes layouts/ automatically. Attach build/project.zip.'
    elif extra:
        source = 'Attach build/project.zip. For a layout issue use make zip-full and attach build/project_full.zip instead.'
    inputs = [source] + t.get('attach',[])
    if len(inputs) == 1:
        inputs.append('Nothing else. No paper or prior chat is needed.')
    lines = ['# '+t['title'], '## Attach or paste',
             '\n'.join('- '+x for x in inputs), '## Copy this entire block',
             '```text\nUse the attached ZIP as the current project. Extract it into a fresh directory. Read workflow/project.md, workflow/instructions.md, workflow/operator.md, workflow/style.md, workflow/research/brief.json and workflow/status.md. ' +
             ('Run make begin-extra. Leave the scheduled task in place.' if extra else
              'Confirm that workflow/next.md names '+t['id']+'. If it differs, flag the stale prompt and use the ZIP to resolve the mismatch. Run make begin before edits.') +
             ' Treat any attached publications as evidence only.',
             'Work just this task — '+t['title']+'.\n'+t['task'],
             'Finish when '+t['done']+'.']
    if t.get('gate') and t.get('recheck', True) is False:
        lines.append('Act as an independent reviewer. Read the entire relevant snapshot first. Follow the gate rubric in workflow/instructions.md. Return a verdict with evidence and prioritized repairs. This is the chapter\'s only review: queue all necessary corrections as one repair task with exact replacement text, and no recheck. The repair task verifies its own edits against the stored source and the bundled checks. Do not demand approval or start the repairs here.')
    elif t.get('gate'):
        lines.append('Act as an independent reviewer. Read the entire relevant snapshot first. Follow the gate rubric in workflow/instructions.md. Return a verdict with evidence and prioritized repairs. Queue each necessary correction and a focused recheck. Do not demand approval or start the repairs here.')
    if t.get('repeat'):
        lines.append('Planning preview only. The preceding task will supply the named subject before this prompt becomes active.')
    delivery = ('Return build/project.zip as the complete initialized project, including layouts/, workflow/setup.md, tailored instructions and the next prompt.' if t['id']=='seed' else
                'Return build/update.zip for all housekeeping and bulk files. Give small reader edits inline, with exact paths, anchors and replacement text.')
    lines.append('Maintain the records yourself. Fill build/report.json and run make finish. '+delivery+' Report only findings, decisions I must make, edits, commands and the next attachments. Stop after this task.\n```')
    return '\n\n'.join(lines)+'\n'


def views(tasks, records):
    validate(tasks,records)
    brief = read(BRIEF)
    book = read(W/'publication/book.json')
    current = tasks[0] if tasks else None
    yield W/'setup.md', web.setup(brief,book)
    yield W/'next.md', prompt(current) if current else '# Planned work complete\n\nUse [a separate task](ad_hoc.md) to investigate a new question.\n'
    extra = dict(id='extra',title='Investigate one new issue',
                 task='Use the accompanying idea, challenge or notes as the subject. Investigate it on its merits. Identify affected claims and files, and decide whether to incorporate, narrow, defer or decline. Record why. Do not restart the plan.',
                 done='the issue has a defensible disposition and any necessary follow-up is queued before the affected task',
                 attach=['Your idea or question in any form, with a source file and origin only if relevant.'])
    yield W/'ad_hoc.md', prompt(extra)
    for t in tasks:
        yield prompt_path(t), prompt(t)
    state = dict(project=brief['project'],mode=brief['mode'],question=brief['question'],
                 completed=len(records),last=records[-1]['id'] if records else None,
                 next=current['id'] if current else None,remaining=len(tasks),
                 open=records[-1]['open'] if records else [])
    yield W/'status.json', encode(state)
    next_text = ('[Next chat — '+current['title']+'](next.md)' if current else 'All planned tasks completed.')
    intro = f"# {book['title']}\n\n**{next_text}** · [New idea](ad_hoc.md) · [Project guide](README.md)\n\n"
    intro += (brief['question'] or 'Start with loose notes. The first chat will propose the question.')+'\n\n'
    intro += f"**{len(records)} finished** · {len(tasks)} queued before further expansion · {brief['mode']}\n\n"
    status = intro + '## Open decisions and checks\n\n'
    status += ('\n'.join('- '+s for s in state['open']) or 'None recorded.')+'\n\n'
    status += '## Latest work\n\n' if records else 'No completed tasks yet.\n'
    for r in reversed(records[-6:]):
        status += f"- [{r['title']}]({r['prompt'][9:]}) — {r['summary']}\n"
    yield W/'status.md', status+'\n[Full history](history.md) · [Plan](plan.md)\n'
    history = '# Completed work\n\n[Machine log](log.jsonl) · [Current status](status.md)\n\n'
    if not records: history += 'Completed tasks will appear here.\n'
    for r in records:
        history += f"## {r['sequence']}. [{r['title']}]({r['prompt'][9:]})\n\n{r['summary']}\n\n"
        for key in ('decisions','checks','open','manual','remove'):
            if r[key]:
                history += '**'+key.capitalize()+'**\n\n'+''.join('- '+x+'\n' for x in r[key])+'\n'
    yield W/'history.md',history
    overview = intro + '## Route to publication\n\n'
    overview += 'Frame the question → inspect evidence → build and test the argument → explain it → provide a short reading path → proof and publish. The number of sources and chapters sets the actual length.\n\n'
    overview += '[Past tasks](history.md) · [Machine queue](plan.json) · [Open issues](status.md)\n\n'
    phase = ''
    for t in tasks:
        if phase != t['phase']:
            phase = t['phase']
            overview += '\n### '+phase.replace('_',' ').title()+'\n\n'
        label = 'Review · ' if t.get('gate') else ''
        suffix = ' (expands later)' if t.get('repeat') else ''
        overview += f"- {label}[{t['title']}]({prompt_path(t).relative_to(W)}){suffix}\n"
    yield W/'plan.md', overview
    for name,keys in [('sources',['id','work','edition','file','origin','access','locators','finding','limit']),
                      ('claims',['id','claim','kind','basis','limit','home','status'])]:
        rows = read(W/'research'/(name+'.json'))
        ids = set()
        table = '# '+name.title()+'\n\n[Research guide](README.md) · [Data]('+name+'.json)\n\n'
        table += mdrow(k.title() for k in keys) + mdrow(['---']*len(keys))
        for row in rows:
            need(all(k in row for k in keys),f'{name} needs {keys}')
            need(row['id'] not in ids,'Duplicate '+row['id'])
            ids.add(row['id'])
            table += mdrow(row[k] for k in keys)
        yield W/'research'/(name+'.md'),table


def sync(check=False):
    records, tasks = log(),read(P)
    for path,text in views(tasks,records):
        if check:
            need(path.exists() and path.read_text()==text,
                 f'Stale {path}. Verify the input files, then run make refresh.')
        else:
            save(path,text)
    if check:
        # An author may intentionally alter a suggested edit. Never undo it.
        for path,expected in (records[-1]['manual_hashes'] if records else {}).items():
            if not Path(path).is_file() or digest(Path(path).read_bytes()) != expected:
                print(f'Check {path}. It differs from the last proposed manual edit.',file=sys.stderr)
    return tasks, records


def begin(extra):
    need(not SESSION.exists(),'Session open. Continue with build/report.json.')
    tasks, records = sync(True)
    need(extra or tasks,'No remaining tasks')
    path = W/'ad_hoc.md' if extra else W/'next.md'
    ident = f'extra_{len(records)+1:04d}' if extra else tasks[0]['id']
    state = dict(before=manifest(),id=ident,extra=extra,prompt=path.read_text(),
                 queue=tasks,sequence=len(records)+1)
    save(SESSION,encode(state))
    report = dict(id=ident,summary='',decisions=[],open=records[-1]['open'] if records else [],
                  checks=[],manual=[],remove=[],insert=[])
    if extra: report['title']=''
    if not extra and tasks[0].get('gate'): report['verdict']=''
    if ident in ['select','map','compute']:
        key = dict(select='papers',map='chapters',compute='experiment')[ident]
        report[key]=None
    save(REPORT,encode(report))


def expand(tasks,key,items):
    need(isinstance(items,list),f'Supply {key} as a list')
    output=[]
    for t in tasks:
        if t.get('repeat') != key:
            output.append(t)
            continue
        for i,x in enumerate(items,1):
            need(x.get('label') and x.get('focus'),f'Supply label and focus for {key}')
            task = dict(t,id=f"{t['id']}_{i:02d}",title=t['title']+' — '+x['label'],
                        task=t['task']+'\nSubject — '+x['label']+'. '+x['focus'])
            del task['repeat']
            if key=='papers':
                need(x.get('attach'),'Give a specific source attachment or access note')
                task['attach']=x['attach']
            output.append(task)
    return output


def finish():
    state, report = read(SESSION),read(REPORT)
    before, ident, seq = state['before'], state['id'], state['sequence']
    need(report['id']==ident and report['summary'].strip(),'Supply a summary for this task')
    for key in ('open','checks','decisions','manual','remove'):
        need(isinstance(report[key],list) and all(isinstance(x,str) for x in report[key]),
             'Expected a string list for '+key)
    need(report['checks'],'Describe checks actually done and important omissions')
    validation = subprocess.run([sys.executable, 'workflow/publication/book.py', 'check'],
                                capture_output=True, text=True)
    if validation.returncode:
        issue = validation.stderr.strip() or 'Manuscript validation failed'
        need(report['insert'] and (report.get('verdict')=='repair' or report['open']),
             issue+' — correct the book or queue an explicit repair and record the issue')
        print(issue, file=sys.stderr)
        report['checks'].append(issue)
        report['open'].append(issue)
    after = manifest()
    protected = ['workflow/log.jsonl'] + [r['prompt'] for r in log()]
    protected += [k for k in before if k.startswith('workflow/models/results/')]
    for key in protected:
        need(after.get(key)==before[key],f'Historical file changed: {key}')
    if not any(k.startswith('layouts/') for k in before):
        need(not any(k.startswith('layouts/') for k in after),
             'Layout files were omitted for review. Use make zip-full for site edits.')
    old = state['queue']
    tasks = read(P)
    if state['extra']:
        need(report['title'].strip(),'Give the side task a specific title')
        task = dict(id=ident,phase='extra',title=report['title'])
    else:
        need(tasks and tasks[0] == old[0],'Keep the current task unchanged')
        task = tasks.pop(0)
    if ident=='seed':
        web.check_templates()
        brief=read(BRIEF)
        need(brief['mode'] in ('catalog','synthesis','extension','replication') and
             brief['question'] and brief['success'] and brief['decision'],
             'Set mode, question, success and decision')
        for p in ('README.md','content/_index.md','content/docs/_index.md',
                  'content/docs/00-introduction.md','workflow/project.md',
                  'workflow/publication/book.json','hugo.toml'):
            need(after.get(p) and before.get(p)!=after[p], 'Initialize '+p)
        need(not report['manual'],'First handoff is the full working tree')
    if ident=='select':
        tasks=expand(tasks,'papers',report['papers'])
    if ident=='map':
        need(report['chapters'],'Name at least one chapter')
        tasks=expand(tasks,'chapters',report['chapters'])
    if ident=='compute':
        need(type(report['experiment']) is bool,'Choose whether a run answers a live question')
        if not report['experiment']:
            tasks=[t for t in tasks if not t.get('experiment')]
    urgent=[]
    for i,x in enumerate(report['insert'],1):
        urgent.append(dict(x,phase=task['phase'],id=f'follow_{seq:04d}_{i:02d}'))
    if task.get('gate'):
        need(report['verdict'] in ('sound','limited','repair'),'Supply a review verdict')
        single = task.get('recheck', True) is False
        if single:
            need(len(urgent)<=1,'This review allows one combined repair task and no recheck')
        if report['verdict']=='repair':
            need(urgent,'Queue the necessary correction before rechecking')
        if report['verdict']=='repair' and not single:
            urgent.append(dict(task,id=f'recheck_{seq:04d}',title='Recheck — '+task['title'],
                               task='Verify the previous findings against the corrected files. '+task['task']))
    tasks=urgent+tasks
    record=dict(sequence=seq,at=datetime.now(timezone.utc).isoformat(),id=ident,
                title=task['title'],phase=task['phase'],prompt=str(prompt_path(task)),
                prompt_hash=digest(state['prompt'].encode()))
    record.update({k:report[k] for k in ['summary','decisions','open','checks','manual','remove']})
    if task.get('gate'): record['verdict']=report['verdict']
    manual=set(report['manual'])
    for path in manual:
        need(path in after and before.get(path)!=after[path] and not path.startswith('workflow/'),
             f'Stage the proposed public changes before listing {path} as manual')
    record['manual_hashes']={k:after[k] for k in sorted(manual)}
    removed=set(before)-set(after)
    need(removed==set(report['remove']) and all(not p.startswith('workflow/') for p in removed),
         f'Restore deleted internal files. List public deletions in remove. Missing {removed}')
    records=log()+[record]
    rendered=list(views(tasks,records))
    save(prompt_path(task),state['prompt'])
    save(P,encode(tasks))
    with LOG.open('a',encoding='utf8') as f:
        f.write(json.dumps(record,ensure_ascii=False,separators=(',',':'))+'\n')
    for path,text in rendered: save(path,text)
    # Retire only unused planning previews. Finished prompts are immutable.
    keep={r['prompt'] for r in records}|{str(prompt_path(t)) for t in tasks}
    for t in old:
        if str(prompt_path(t)) not in keep:
            prompt_path(t).unlink(missing_ok=True)
    sync(True)
    latest=manifest()
    changes={k:{'before':before.get(k),'after':v} for k,v in latest.items()
             if k not in manual and before.get(k)!=v}
    obsolete={k:before[k] for k in set(before)-set(latest)-removed}
    meta=dict(task=ident,changes=changes,retired=obsolete,manual=sorted(manual),
              remove=sorted(removed),basis=before['workflow/log.jsonl'])
    archive('update.zip',changes,meta)
    if ident=='seed': archive('project.zip',latest)
    SESSION.unlink()


def install(path,inspect):
    with ZipFile(path) as z:
        names=z.namelist()
        need(MARKER in names,'Expected update.zip, not a full project')
        m=json.loads(z.read(MARKER))
        need(len(names)==len(set(names)) and set(names)==set(m['changes'])|{MARKER},
             'Manifest mismatch')
        need(digest(LOG.read_bytes())==m['basis'],'Wrong snapshot or update already applied')
        staged={}
        seen=set()
        for name in list(m['changes'])+list(m['retired']):
            p=Path(name)
            need(name==p.as_posix() and bool(p.parts) and not p.is_absolute()
                 and '..' not in p.parts and '\\' not in name and not excluded(p)
                 and not any(s.is_symlink() for s in (p,*p.parents))
                 and name.casefold() not in seen, 'Unsafe update path '+name)
            seen.add(name.casefold())
            old=digest(p.read_bytes()) if p.is_file() else None
            if name in m['retired']:
                need(re.fullmatch(r'workflow/prompts/\w+/\w+\.md',name) and
                     old==m['retired'][name] and name not in {r['prompt'] for r in log()},
                     'Cannot retire '+name)
                continue
            info=m['changes'][name]
            data=z.read(name)
            need(digest(data)==info['after'] and (not p.exists() or p.is_file()) and
                 old in (info['before'],info['after']), 'Local edit or hash mismatch: '+name)
            if p==LOG:
                need(data.startswith(LOG.read_bytes()),'Refusing to rewrite the log')
            staged[p]=data
        need(LOG in staged and len(staged[LOG].splitlines())==len(log())+1,
             'Expected one new receipt')
        for r in log():
            need(r['prompt'] not in m['changes'],'Cannot edit an archived prompt')
        if inspect:
            for key in ('changes','retired','manual','remove'):
                for n in m[key]: print(key,n)
            return
        for p in staged:
            need(all(not a.exists() or a.is_dir() for a in p.parents) and
                 not set(p.parents).intersection(staged), 'Path conflict: '+str(p))
            need(not (str(p).startswith('workflow/models/results/') and p.exists()),
                 'Refusing to change a recorded run')
        for p,data in staged.items():
            if p==LOG: continue
            p.parent.mkdir(parents=True,exist_ok=True)
            with NamedTemporaryFile(dir=p.parent,delete=False) as tmp: tmp.write(data)
            Path(tmp.name).chmod(0o644)
            Path(tmp.name).replace(p)
        for name in m['retired']: Path(name).unlink()
        save(LOG,staged[LOG].decode())


def main(action,*args):
    if action=='check': sync(True)
    elif action=='refresh': sync()
    elif action in ('zip','zip-full'):
        try:
            sync(True)
        except (ValueError, OSError, KeyError) as e:
            print(f'Workflow warning. {e} Snapshot retained for repair.',file=sys.stderr)
        subprocess.run([sys.executable,'workflow/publication/book.py','check'])
        # Keep the initial site complete. Routine reading copies omit templates.
        all_files = manifest()
        full = action == 'zip-full'
        if full:
            need(Path('layouts').is_dir(), 'Run make zip-full from the local book with layouts/.')
        else:
            try:
                head = (read(P) or [{}])[0]
                if head.get('id') != 'seed' and not head.get('with_layouts'):
                    all_files = {k:v for k,v in all_files.items() if not k.startswith('layouts/')}
                elif not any(k.startswith('layouts/') for k in all_files):
                    print('This task needs layouts. Run make zip in the local book.',file=sys.stderr)
            except (OSError, ValueError, TypeError, AttributeError):
                pass
        archive('project_full.zip' if full else 'project.zip',all_files)
    elif action in ('apply','inspect'): install(args[0],action=='inspect')
    elif action in ('begin','begin-extra'): begin(action=='begin-extra')
    elif action=='finish': finish()
    else: raise ValueError('Unknown workflow command')


if __name__=='__main__':
    try: main(*sys.argv[1:])
    except (ValueError, OSError, BadZipFile, KeyError, TypeError) as e:
        sys.exit(f'Workflow check failed. {e}')
