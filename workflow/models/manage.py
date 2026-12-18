"""Replay the active study without mutating its recorded output."""
from pathlib import Path
from hashlib import sha256
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path('workflow/models')
SRC = HERE/'src'
CONFIG = HERE/'config.json'
BUILD = Path('build')
OUT = BUILD/'reproduction'


def fingerprints(directory):
    return {str(f.relative_to(directory)):sha256(f.read_bytes()).hexdigest()
            for f in sorted(directory.rglob('*')) if f.is_file()
            and '__pycache__' not in f.parts and f.suffix != '.pyc'}


def execute(*args):
    result = subprocess.run([sys.executable,*map(str,args)],capture_output=True,
                            env=dict(os.environ,PYTHONHASHSEED='0',PYTHONDONTWRITEBYTECODE='1'))
    if result.returncode:
        sys.exit((result.stdout+result.stderr).decode(errors='replace') or 'Model failed')
    for line in result.stderr.decode(errors='replace').splitlines():
        if 'warning' in line.lower(): print(line,file=sys.stderr)


def check(test,message):
    if not test: sys.exit(message)


def main(command):
    check(CONFIG.exists(),'No study configured. See workflow/models/README.md.')
    conf = json.loads(CONFIG.read_text())
    key=conf['run_id']
    check(re.fullmatch('[a-z0-9_]+',key) and isinstance(conf['seed'],int),
          'Use a snake_case run_id and integer seed')
    dest=HERE/'results'/key
    BUILD.mkdir(exist_ok=True)
    if command=='test':
        check(any(SRC.glob('test_*.py')),'Supply independent test_*.py controls')
        execute('-m','unittest','discover','-s',SRC)
    elif command=='run':
        with tempfile.TemporaryDirectory(dir=BUILD) as tmp:
            work=Path(tmp)
            (work/'data').mkdir()
            shutil.copyfile(CONFIG,work/'config.json')
            execute(SRC/'run.py',work/'config.json',work/'data')
            json.loads((work/'data/summary.json').read_text())
            check((work/'data/raw.jsonl').is_file(),'Missing raw.jsonl')
            report=dict(python=platform.python_version(),system=platform.platform(),
                        source=fingerprints(SRC),data=fingerprints(work/'data'))
            (work/'environment.json').write_text(json.dumps(report,indent=2)+'\n')
            if OUT.exists(): shutil.rmtree(OUT)
            work.rename(OUT)
    elif command=='record':
        check(not dest.exists(),f'{key} exists. Use make compare or assign a new run_id.')
        shutil.copytree(OUT,dest)
        shutil.copytree(SRC,dest/'source',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    elif command=='compare':
        check(dest.exists(),'Record the first run before comparing.')
        old=json.loads((dest/'environment.json').read_text())
        check(fingerprints(dest/'source')==old['source']==fingerprints(SRC),
              'Source differs. Inspect changes or issue a new run ID.')
        check((dest/'config.json').read_bytes()==CONFIG.read_bytes(),'Configuration changed')
        check(fingerprints(dest/'data')==old['data']==fingerprints(OUT/'data'),
              'Data mismatch. Compare build/reproduction with the recorded files.')
    elif command=='figures':
        names=conf.get('generated',[])
        check(names and all(re.fullmatch(r'f\d+_[a-z0-9_]+\.svg',x) for x in names),
              'Declare generated SVG names in config.json')
        with tempfile.TemporaryDirectory(dir=BUILD) as tmp:
            execute(SRC/'figures.py',dest/'data/summary.json',tmp)
            check(set(fingerprints(Path(tmp)))==set(names),'Unexpected generated file set')
            for name in names: shutil.copyfile(Path(tmp)/name,Path('static/figures')/name)
    else: sys.exit('Unknown model target')


if __name__=='__main__':
    main(sys.argv[1])
