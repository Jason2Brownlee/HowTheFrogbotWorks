"""Source checks and format-neutral assembly for the book's Markdown dialect."""
import datetime as dt
import json
import re
import shutil
import subprocess as sp
import sys
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path

DOCS, FIG, OUT = map(Path, ('content/docs', 'static/figures', 'build'))
META = Path('workflow/publication/book.json')
DATA = json.loads(META.read_text())
TITLES = re.compile(r'^(Chapter (\d+): |Appendix ([A-Z]) — )(.+)$')
ANCHOR = re.compile(r'\s+\{#([a-z0-9-]+)\}\s*$')
LINK = re.compile(r'(!?)\[([^\]\n]*)\]\(([^)\s]+)\)')
NOTE = re.compile(r'\[\^([a-zA-Z0-9_-]+)\]')
OBJ = re.compile(r'^###### (Figure|Table) ([A-Z]|\d+)\.(\d+) — (.+) \{#([^}]+)\}$')
TAG = re.compile(r'v\d+\.\d+(?:\.\d+)?')


def need(value, message):
    if not value:
        raise ValueError(message)
    return value


def read(path):
    raw = path.read_text(encoding='utf8')
    m = need(re.fullmatch(r'---\n(.*?)\n---\n(.*)', raw, re.S),
             f'{path}: missing YAML front matter')
    title = need(re.search(r'^title: (".*")$', m[1], re.M),
                 f'{path}: double-quote the title')
    weight = re.search(r'^weight: (\d+)$', m[1], re.M)
    need(weight or path.stem == '_index', f'{path}: missing weight')
    return json.loads(title[1]), int(weight[1]) if weight else 0, m[2].strip()


def prose(body):
    """Leave fenced examples, inline code and math untouched by link rewriting."""
    fence = ''
    display = False
    for line in body.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = ''
            yield line, False
        elif marker:
            fence = marker[1]
            yield line, False
        elif line.strip() == '$$':
            display = not display
            yield line, False
        else:
            yield line, not display
    need(not fence and not display, 'Unclosed code or display math block')


def outside_code(line, operation):
    bits = re.split(r'(`+[^`]*`+)', line)
    return ''.join(b if i % 2 else operation(b) for i, b in enumerate(bits))


def svg(path):
    root = ET.parse(path).getroot()
    need(root.tag.endswith('svg') and root.get('viewBox'), f'{path}: SVG viewBox')
    for name in ['title', 'desc']:
        need(root.findtext('{*}' + name), f'{path}: missing {name}')


def inventory():
    tomllib.loads(Path('hugo.toml').read_text())
    read(Path('content/_index.md'))
    files = {p.stem: read(p) for p in DOCS.glob('*.md')}
    landing = files.pop('_index')
    order = sorted(files, key=lambda s: files[s][1])
    need(order and len({files[s][1] for s in order}) == len(files),
         'Give each manuscript page a distinct weight')
    ids, links, objects = {}, [], {}
    chapter = appendix = 0
    for stem in order + ['_index']:
        title, weight, body = landing if stem == '_index' else files[stem]
        need(body, f'{stem}: empty manuscript page')
        m = TITLES.match(title)
        tag = ''
        if m and m[2]:
            chapter += 1
            tag = str(chapter)
            need(not appendix and tag == m[2] and stem.startswith(f'{chapter:02d}-'),
                 f'{stem}: expected Chapter {chapter} in weight order')
        elif m:
            tag = chr(65 + appendix)
            appendix += 1
            need(tag == m[3] and stem.startswith('appendix-' + tag.lower() + '-'),
                 f'{stem}: expected Appendix {tag}')
        else:
            need(not title.startswith(('Chapter ', 'Appendix ')),
                 f'{stem}: check the chapter or appendix title syntax')
            if 'glossary' in stem:
                tag = 'G'
        ids[stem] = {}
        nums = {'Table': 0, 'Figure': 0}
        refs, defs = set(), []
        lines = list(prose(body))
        section = 0
        for i, (line, active) in enumerate(lines):
            if not active:
                continue
            where = f'{stem}, body line {i+1}'
            need(not line.startswith('# '), f'{where}: title comes from front matter')
            need('{{<' not in line and '{{%' not in line, f'{where}: shortcode in book')
            anchor = ANCHOR.search(line) if line.startswith('#') else None
            if anchor:
                need(anchor[1] not in ids[stem], f'{where}: duplicate #{anchor[1]}')
                ids[stem][anchor[1]] = line
            sec = re.match(r'^(#{2,5}) ((?:\d+|[A-Z])(?:\.\d+)+) ', line)
            if sec:
                parts = sec[2].split('.')
                if len(parts) == 2:
                    section += 1
                need(parts[:2] == [tag, str(section)] and anchor and
                     anchor[1] == 'sec-' + '-'.join(parts).lower(),
                     f'{where}: section number or anchor disagrees with {tag}.{section}')
            if line.startswith('###### '):
                obj = need(OBJ.match(line), f'{where}: invalid object heading')
                nums[obj[1]] += 1
                need(obj[2] == tag and int(obj[3]) == nums[obj[1]],
                     f'{where}: expected {obj[1]} {tag}.{nums[obj[1]]}')
                objects[(stem, obj[5])] = f'{obj[1]} {tag}.{obj[3]}'
                rest = [v for v, _ in lines[i+1:] if v.strip()][:2]
                if obj[1] == 'Figure':
                    need(len(rest) == 2 and rest[0].startswith('![') and
                         rest[1].startswith('*') and rest[1].endswith('*'),
                         f'{where}: supply a figure, then an italic caption')
                else:
                    need(rest and rest[0].startswith('|'), f'{where}: supply a table')
            clean = re.sub(r'`+[^`]*`+', '', line)
            # assemble() rewrites links only outside code, so such a link would break in print and EPUB
            need(not re.search(r'\[[^\]\n]*`[^\]\n]*\]\((?:#|[^)\s]*\.md)', line),
                 f'{where}: move the code out of the internal link label')
            foot = re.match(r'^\[\^([\w-]+)\]:', clean)
            if foot:
                defs.append(foot[1])
                clean = clean[foot.end():]
            refs.update(NOTE.findall(clean))
            for image, label, href in LINK.findall(clean):
                if image:
                    need(label and re.fullmatch(r'/figures/[\w-]+\.svg', href)
                         and (Path('static') / href[1:]).is_file(),
                         f'{where}: check alt text or image path {href}')
                elif href.startswith('#') or href.split('#')[0].endswith('.md'):
                    dest, _, fragment = href.partition('#')
                    links.append((where, dest[:-3] or stem, fragment, label))
        need(len(set(defs)) == len(defs) and set(defs) == refs,
             f'{stem}: duplicate, undefined or unused footnote {set(defs)^refs}')
    referenced = set()
    for where, dest, fragment, label in links:
        need(dest in files and (not fragment or fragment in ids[dest]),
             f'{where}: unresolved {dest}.md#{fragment}')
        if (dest, fragment) in objects and re.match(r'^(Figure|Table) ', label):
            need(label == objects[dest, fragment], f'{where}: check label {label}')
            referenced.add((dest, fragment))
        if re.fullmatch(r'§[\dA-Z.]+', label):
            need(fragment == 'sec-' + label[1:].lower().replace('.', '-'),
                 f'{where}: section label disagrees with link')
        if re.fullmatch(r'(Chapter \d+|Appendix [A-Z])', label):
            need(re.match(re.escape(label) + r'[: ]', files[dest][0]),
                 f'{where}: {label} points to {dest}')
    need(not (set(objects) - referenced),
         f'Missing in-text reference to {sorted(set(objects)-referenced)}')
    for path in FIG.glob('*.svg'):
        svg(path)
    return [(s, *files[s]) for s in order]


def raw(text):
    return '```{=latex}\n' + text + '\n```\n\n'


def assemble():
    result = []
    pages = inventory()
    main = appendix = back = False
    toc = raw(r'\cleardoublepage\tableofcontents')
    if pages[0][0] != '00-copyright':
        result.append(toc)
    for stem, title, _, body in pages:
        m = TITLES.match(title)
        if m and m[2] and not main:
            main = True
            result.append(raw(r'\mainmatter'))
        if m and m[3] and not appendix:
            appendix = True
            result.append(raw(r'\appendix'))
        if not m and (main or appendix) and not back and not stem.endswith('-conclusion'):
            back = True
            result.append(raw(r'\backmatter'))
        attrs = '' if m else ' .unnumbered'
        result.append(f'# {title} {{#{stem}{attrs}}}\n\n')
        if stem == '00-copyright':
            result.append(raw(r'\thispagestyle{empty}\vspace*{\fill}\begingroup\footnotesize'))
        def mapped(match):
            image, label, href = match.groups()
            if image:
                return f'![{label}](static{href})'
            target, _, fragment = href.partition('#')
            if target and not target.endswith('.md'):
                return match[0]
            slug = target[:-3] or stem
            return f'[{label}](#{slug}' + (f'--{fragment}' if fragment else '') + ')'
        def rewrite(line):
            return NOTE.sub(lambda n: f'[^{stem}-{n[1]}]', LINK.sub(mapped, line))
        for i, (line, active) in enumerate(prose(body)):
            if active:
                if line.startswith('##'):
                    a = ANCHOR.search(line)
                    frag = a[1] if a else f'heading-{i+1}'
                    line = ANCHOR.sub('', line) + f' {{#{stem}--{frag}}}'
                line = outside_code(line, rewrite)
            result.append(line + '\n')
        result.append('\n')
        if stem == '00-copyright':
            result.append(raw(r'\endgroup') + toc)
    OUT.mkdir(exist_ok=True)
    (OUT/'manuscript.md').write_text(''.join(result), encoding='utf8')
    meta = {k:v for k,v in DATA.items()
            if k in ('title','subtitle','author','date','lang','rights','identifier') and v}
    meta['shorttitle'] = DATA['short_title'] or DATA['title']
    if not DATA['ready']:
        meta['date'] = DATA['date'] or 'Working draft'
    (OUT/'metadata.yaml').write_text(''.join(f'{k}: {json.dumps(v,ensure_ascii=False)}\n'
                                             for k,v in meta.items()))
    full = DATA['title'] + (': ' + DATA['subtitle'] if DATA['subtitle'] else '')
    edition = 'metadata:\n  title: ' + json.dumps(full) + '\n  subtitle: ""\n'
    if DATA['cover']:
        need(Path(DATA['cover']).is_file(), 'Configured cover missing')
        edition += 'epub-cover-image: ' + json.dumps(DATA['cover']) + '\n'
    (OUT/'edition.yaml').write_text(edition)


def run(command, log):
    with log.open('w') as stream:
        result = sp.run(command, stdout=stream, stderr=sp.STDOUT)
    if result.returncode:
        raise ValueError(log.read_text(errors='replace')[-2000:] + f'\nSee {log}')


def convert(app):
    directory = OUT / 'figures'
    directory.mkdir(exist_ok=True)
    for svgfile in sorted(FIG.glob('*.svg')):
        dest = directory / (svgfile.stem + '.pdf')
        run([app, str(svgfile), '--export-text-to-path', '--export-filename='+str(dest)],
            dest.with_suffix('.log'))


def typeset(app):
    run([app, '-silent', '-xelatex', '-interaction=nonstopmode', '-halt-on-error',
         '-file-line-error', '-outdir=build', 'build/manuscript.tex'], OUT/'latexmk.log')
    log = (OUT/'manuscript.log').read_text(errors='replace')
    for line in log.splitlines():
        if re.search(r'Overfull|Missing character:|LaTeX Warning:|Package .* Warning:', line):
            print(line, file=sys.stderr)


def release(tag=False):
    need(DATA['ready'] is True, 'Confirm edition metadata and set ready in book.json')
    for key in ['title','author','rights','version','website','repository','identifier']:
        need(DATA[key] and DATA[key] != 'Working title', 'Check metadata field ' + key)
    dt.date.fromisoformat(DATA['date'])
    need(TAG.fullmatch(DATA['version']), 'Expected version v1.0 or v1.0.0')
    pages = inventory()
    stems = {s for s,*_ in pages}
    need({'00-copyright','00-preface','00-summary','00-introduction',
          '90-conclusion'} <= stems, 'Missing required front or closing matter')
    chapters = [(s,body) for s,t,_,body in pages if t.startswith('Chapter ')]
    need(chapters, 'Supply numbered chapters')
    for stem, body in chapters:
        need(re.match(r'^\*.+\?\*\n\n[^#]', body) and
             '## What this means in practice {#practical-meaning}' in body,
             f'{stem}: complete the short reading path')
    dest = Path('static/downloads')
    if tag:
        need(not sp.check_output(['git','status','--porcelain']).strip(),
             'Commit the reviewed edition before tagging')
        for name in ('manuscript.pdf','ebook.epub'):
            sp.run(['git','ls-files','--error-unmatch',str(dest/name)],
                   stdout=sp.DEVNULL,check=True)
            for page in (Path('README.md'), Path('content/_index.md')):
                need('downloads/'+name in page.read_text(), f'{page}: missing {name} link')
        return
    need(not re.search(r'Overfull|Missing character:|undefined references|multiply defined',
                       (OUT/'manuscript.log').read_text(errors='replace')),
         'Resolve remaining typesetting warnings before distribution')
    dest.mkdir(parents=True,exist_ok=True)
    for name in ('manuscript.pdf','ebook.epub'):
        shutil.copyfile(OUT/name,dest/name)


if __name__ == '__main__':
    try:
        cmd = sys.argv[1]
        if cmd == 'check': inventory()
        elif cmd == 'assemble': assemble()
        elif cmd == 'convert': convert(sys.argv[2])
        elif cmd == 'typeset': typeset(sys.argv[2])
        elif cmd == 'downloads': release()
        elif cmd == 'pretag': release(True)
        elif cmd == 'version':
            if TAG.fullmatch(DATA['version']): print(DATA['version'])
        else: raise ValueError(cmd)
    except (OSError, ValueError, ET.ParseError, sp.CalledProcessError) as error:
        sys.exit(f'Book check failed. {error}')
