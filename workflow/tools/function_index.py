#!/usr/bin/env python3
"""Write and check the tables of Appendix C, the file and function index.

Usage, from the project root:
  function_index.py            rewrite the generated part of the appendix
  function_index.py --check    change nothing; fail if the appendix is stale or
                               disagrees with the chapters

Inputs: research/code_inventory.json (files, lines, path labels, lineage),
research/chapter_map.md section 4 (homes on the walkthrough) and section 9
(homes of the other functions the book names, homes of the cut functions, and
stages the path label gets wrong), research/lineage.json (marked lines) and
the file table of research/lineage.md section 7.

Everything from the heading "## C.4" to the heading "## C.7" is generated. The
prose above it and the caller tables from C.7 on are edited by hand, and a run
leaves them alone. A chapter's function inventory with its callers goes to C.7
or a section after it.

The check reads every manuscript page and figure and fails when
- a function named in code font, in a c excerpt or in a figure has no row;
- a chapter's or C.7's function table or an excerpt label gives another file, line range or
  lineage label than the row;
- a row's home does not name the function, itself or in a range such as
  `G1` to `G24`, and the function is not in NOT_NAMED below.
Standard library only.
"""
import argparse
import collections
import itertools
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
RESEARCH = ROOT / 'workflow' / 'research'
DOCS = ROOT / 'content' / 'docs'
PAGE = DOCS / 'appendix-c-function-index.md'
CUT = '## C.4 '
HAND = '## C.7 '

LABEL = {'unchanged': "id's code", 'modified': "id's code as modified by Field",
         'replaced': "Field's code", 'new': "Field's code",
         'third-party': 'third-party code'}
STAGE = {'F': 'frame', 'E': 'callback', 'C': 'connect', 'L': 'load',
         'H': 'human', 'X': 'never called', '-': 'editor'}
# Functions whose home describes what they belong to without giving their name.
NOT_NAMED = {'DeathBubbles', 'Do_DropRune', 'DropRune', 'RegenerationSound',
             'HasteSound', 'player_chain1'}
FAMILY = re.compile(r'(?:G|Z)\d+|Z\d+_marker|S\d+_time_')
COMMENT = re.compile(r'//.*|"[^"\n]*"')
WORD = re.compile(r'(?<![.\w$])[A-Za-z_]\w*')
ANY_LABEL = re.compile(r"Field's code|id's code as modified by Field|id's code|third-party code")


def table_rows(text):
    for line in text.splitlines():
        if line.startswith('| '):
            yield [c.strip() for c in line.strip().strip('|').split('|')]


def section(text, number):
    found = re.search(rf'^## {number}\. .*?(?=^## |\Z)', text, re.M | re.S)
    if not found:
        raise SystemExit(f'chapter_map.md: no section {number}')
    return found[0]


def read_map():
    """Homes and stage corrections, keyed by (file, function)."""
    text = (RESEARCH / 'chapter_map.md').read_text(encoding='utf-8')
    homes, stages = {}, {}
    for part in (4, 9):
        for c in table_rows(section(text, part)):
            if len(c) < 5 or not c[1].startswith('`'):
                continue
            key = c[1].strip('`'), c[2].strip('`')
            if c[0].startswith('Stage: '):
                stages[key] = c[0][7:]
            elif key in homes and not homes[key].startswith('cut'):
                raise SystemExit(f'{key}: two homes, {homes[key]} and {c[0]}')
            else:
                homes[key] = c[0]
    unsettled = [k for k, h in homes.items() if h.startswith('cut')]
    if unsettled:
        raise SystemExit(f'no home settled for {unsettled}')
    return homes, stages


def pages():
    return {p.stem: p for p in DOCS.glob('*.md')}


def home_link(home):
    if home.startswith('Ch. '):
        n = int(home[4:])
        stem = next(s for s in pages() if s.startswith(f'{n:02d}-'))
        return stem, f'[Chapter {n}]({stem}.md)'
    if home == 'Appendix B':
        stem = next(s for s in pages() if s.startswith('appendix-b-'))
        return stem, f'[Appendix B]({stem}.md)'
    if home in ('Appendix C', 'Appendix C only'):
        return PAGE.stem, '[§C.3](#sec-c-3)'
    raise SystemExit(f'unknown home {home!r}')


def sections(text):
    """(number, anchor, heading, body) for each numbered section of a page."""
    out = []
    for m in re.finditer(r'^## ([\dA-Z]+\.\d+) (.*?) \{#(sec-[\w-]+)\}\n(.*?)(?=^## |\Z)', text, re.M | re.S):
        out.append((m[1], m[3], m[2], m[4]))
    return out


def best_section(name, parts):
    """The section that explains a function, judged from the page itself.

    In order: the section whose heading names it, the section link in its own table row,
    the section that shows its code, then the section that mentions it most. Overview, dm6,
    summary and 0.13 sections count only when nothing else names it.
    """
    word = re.compile(rf'(?<!\w){re.escape(name)}(?!\w|\.qc)')    # a function, not its file
    late = re.compile(r'dm6 duel|depends? on|Other implementation|What changed|0\.13')
    for part in parts:
        if word.search(part[2]):
            return part
    for part in parts:
        for line in part[3].splitlines():
            if line.startswith('|') and word.search(line.split('|')[1]):
                link = re.search(r'\[(?:[^\]]*)§([\w.]+)\]\(#(sec-[\w-]+)\) *\|\s*$', line)
                if link:
                    return next(q for q in parts if q[1] == link[2])
    for part in (q for q in parts if not late.search(q[2])):
        if re.search(rf'^```c\n(?:(?!^```).)*?\) {re.escape(name)} =', part[3], re.M | re.S):
            return part
        if re.search(rf'`{re.escape(name)}\(\)`[^\n]*code\)', part[3]):
            return part
    counts = [(len(word.findall(q[3])), -i, q) for i, q in enumerate(parts)
              if not late.search(q[2]) and not q[0].endswith('.1') and 'reads' not in q[2]]
    counts = [c for c in counts if c[0]] or [(len(word.findall(q[3])), -i, q) for i, q in enumerate(parts)
                                             if word.search(q[3])]
    return max(counts, key=lambda c: c[:2])[2] if counts else None


def lineage_of(value):
    return None if value == '-' else LABEL[value.split(' ')[0]]


def span(row):
    a, b = row['start'], row['end']
    return str(a) if a == b else f'{a}–{b}'


def build():
    """One record per function, from the QuakeWorld build where it has one."""
    homes, stages = read_map()
    defs = collections.defaultdict(list)
    for r in json.loads((RESEARCH / 'code_inventory.json').read_text())['functions']:
        defs[r['file'], r['function']].append(r)
    lineage = json.loads((RESEARCH / 'lineage.json').read_text())['builds']
    marked = {(r['file'], r['function']) for b in lineage.values()
              for r in b['functions'] if r['marked_tokens'] and r['class'] != 'third-party'}
    out = {}
    for key, home in homes.items():
        if key not in defs:
            raise SystemExit(f'{key}: not in code_inventory.json')
        qw = next((r for r in defs[key] if r['path_QUAKEWORLD'] != '-'), None)
        nq = next((r for r in defs[key] if r['path_QUAKE'] != '-'), None)
        main = qw or nq or defs[key][0]
        build_name = 'QUAKEWORLD' if qw else 'QUAKE'
        label = lineage_of(main['lineage_' + build_name]) if qw or nq else "Field's code"
        third = ''
        if label == 'third-party code':
            third = {'CTF': ' (CTF)', 'observer': ' (observer modes)'}[main['third_party']]
        lines = span(main)
        if qw and nq and qw is not nq:
            lines += f'; NetQuake {span(nq)}'
        other = lineage_of(nq['lineage_QUAKE']) if qw and nq else None
        name = key[1]
        if name in out:
            raise SystemExit(f'{name}: defined in two files')
        out[name] = dict(
            file=key[0], name=name, start=main['start'], end=main['end'], lines=lines,
            stage=stages.get(key, STAGE[main['path_' + build_name][0]]),
            home=home, page=home_link(home)[0], link=home_link(home)[1], label=label,
            third=third, only='' if qw and nq else 'NetQuake' if nq else 'QuakeWorld' if qw else 'MANUAL',
            netquake=other if other and other != label else '',
            marked=('KasCam' if 'KasCam' in main['third_party'] else 'CTF') if key in marked else '')
    parts = {stem: sections(path.read_text(encoding='utf-8')) for stem, path in pages().items()}
    for r in out.values():
        found = best_section(r['name'], parts[r['page']]) if r['page'] != PAGE.stem else None
        if found:
            r['link'] = f"[§{found[0]}]({r['page']}.md#{found[1]})"
    for r in out.values():      # G2, Z7 or S9_time_ is explained where the first of its kind is
        if FAMILY.fullmatch(r['name']):
            r['link'] = out[re.sub(r'\d+', '1', r['name'])]['link']
    return out


def alphabet(index):
    """Every function by name, in letter tables that leave out the numbered families."""
    rows = sorted((r for r in index.values() if not FAMILY.fullmatch(r['name'])),
                  key=lambda r: (r['name'].lower(), r['name']))
    out = ['## C.6 Functions by name {#sec-c-6}', '',
           'If you know a function\'s name but not its file, start here. *Explained in* is the section'
           ' that covers it. The numbered lookup functions of `marker.qc` are left out.', '']
    for letter, group in itertools.groupby(rows, key=lambda r: r['name'][0].upper()):
        out += [f'**{letter}**', '', '| Function | File | Explained in |', '|---|---|---|']
        out += [f"| `{r['name']}` | `{r['file']}` | {r['link']} |" for r in group]
        out.append('')
    return '\n'.join(out)


def join(names):
    names = [f'`{n}`' for n in names]
    return names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]


def file_classes():
    """The QuakeWorld and NetQuake class of each file, from lineage.md section 7."""
    text = section((RESEARCH / 'lineage.md').read_text(encoding='utf-8'), 7)
    out = {}
    for c in table_rows(text):
        if c[0].startswith('`'):
            nq, nq_share, qw, qw_share = c[1:5]
            out[c[0].strip('`')] = (re.sub(r' \(.*', '', qw), qw_share,
                                    re.sub(r' \(.*', '', nq), nq_share)
    return out


def notes(rows):
    out = []
    for build_name in ('NetQuake', 'QuakeWorld'):
        names = [r['name'] for r in rows if r['only'] == build_name]
        if names:
            out.append(f"Only the {build_name} build compiles {join(names)}.")
    names = [r['name'] for r in rows if r['only'] == 'MANUAL']
    if names:
        out.append(f"Only the `MANUAL` build compiles {join(names)}, whose label rests on the file, not on a comparison.")
    groups = collections.defaultdict(list)
    for r in rows:
        if r['netquake']:
            groups[r['netquake']].append(r['name'])
    for label, names in groups.items():
        verb = 'is' if len(names) == 1 else 'are'
        out.append(f"In the NetQuake build {join(names)} {verb} {label}.")
    for kind in ('CTF', 'KasCam'):
        names = [r['name'] for r in rows if r['marked'] == kind]
        if names:
            verb = 'contains' if len(names) == 1 else 'contain'
            out.append(f"{join(names)} {verb} lines that Field marks as {kind} code.")
    return '*' + ' '.join(out) + '*' if out else ''


def index_table(rows, number, title):
    body = [f'###### Table C.{number} — {title} {{#table-c-{number}}}', '',
            '| Function | Lines | Stage | Explained in | Lineage |', '|---|---|---|---|---|']
    body += [f"| `{r['name']}` | {r['lines']} | {r['stage']} | {r['link']} | {r['label']}{r['third']} |"
             for r in rows]
    note = notes(rows)
    return '\n'.join(body + (['', note] if note else []))


def about(name, cls):
    kind, share, _, _ = cls
    if kind == 'not compiled':
        return 'The QuakeWorld build does not compile this file.'
    if kind == 'new':
        return 'The file is Field\'s own and has no id counterpart.'
    if kind == 'third-party':
        return 'The file is third-party code.'
    return f"In the QuakeWorld build {share} of the file's tokens are id's surviving text."


def generate(index):
    classes = file_classes()
    by_file = collections.defaultdict(list)
    for r in index.values():
        by_file[r['file']].append(r)
    unknown = set(by_file) - set(classes)
    if unknown:
        raise SystemExit(f'files without a class: {sorted(unknown)}')
    tables, where, number = [], {}, 4
    for n, name in enumerate(sorted(by_file), 1):
        rows = sorted(by_file[name], key=lambda r: r['start'])
        parts = [rows]
        if any(FAMILY.fullmatch(r['name']) for r in rows):
            parts = [[r for r in rows if not FAMILY.fullmatch(r['name'])],
                     [r for r in rows if FAMILY.fullmatch(r['name'])]]
        where[name] = number
        first = f'[Table C.{number}](#table-c-{number})'
        count = f"{len(parts[0])} function" + ('' if len(parts[0]) == 1 else 's')
        text = [f'### C.5.{n} `{name}` {{#sec-c-5-{n}}}', '',
                f'{first} lists {count}. {about(name, classes[name])}']
        if len(parts) == 2:
            text[-1] += (f' [Table C.{number+1}](#table-c-{number+1}) lists the {len(parts[1])} numbered'
                         ' functions of the zone, goal and sub-zone tables, which are copies of four short'
                         ' functions with other numbers ([§2.7](02-the-waypoint-graph.md#sec-2-7)).')
        for i, part in enumerate(parts):
            title = f'The functions of `{name}`' if i == 0 else f'The numbered functions of `{name}`'
            text += ['', index_table(part, number, title)]
            number += 1
        tables.append('\n'.join(text))
    out = ['## C.4 The files {#sec-c-4}', '',
           '[Table C.3](#table-c-3) lists the 32 source files that `preprogs.src` compiles, in alphabetical order, with the table that indexes each. A file with no table holds no function that the book names. The classes are those of [§C.2](#sec-c-2), applied to a whole file. A class describes a file, not each function in it: `items.qc` counts as replaced, yet its spawn functions are id\'s code as modified by Field.', '',
           '###### Table C.3 — The source files and how much of each is id\'s {#table-c-3}', '',
           '| File | Functions | QuakeWorld class | id share | NetQuake class | id share |',
           '|---|---|---|---:|---|---:|']
    if len(classes) != 32:
        raise SystemExit(f'{len(classes)} files in lineage.md section 7, the text says 32')
    for name in sorted(classes):
        qw, qw_share, nq, nq_share = classes[name]
        n = where.get(name)
        cell = f'{len(by_file[name])}, [Table C.{n}](#table-c-{n})' if n else 'none'
        out.append(f'| `{name}` | {cell} | {qw} | {qw_share} | {nq} | {nq_share} |')
    out += ['', '*The id share is the part of a file\'s tokens, after the build\'s preprocessor branches are resolved, that survive in order from id\'s file of the same name. A dash means that id has no such file. `server.qc` is compared with QuakeWorld\'s file in both builds, because id\'s 1.06 has none.*', '',
            '## C.5 The index {#sec-c-5}', '',
            'The files are in alphabetical order, and the functions of a file are in line order.', '']
    return '\n'.join(out) + '\n' + '\n\n'.join(tables) + '\n\n' + alphabet(index)


def named(index, text):
    """Functions a page names in code font or a c excerpt, with the ranges it gives."""
    found = set()
    for block in re.findall(r'^```c\n(.*?)^```', text, re.S | re.M):
        found.update(w for w in WORD.findall(COMMENT.sub('', block)))
    text = re.sub(r'^```.*?^```', '', text, flags=re.S | re.M)
    for m in re.findall(r'`(\w+)`((?:, `_\w+`)+)', text):     # `lose_x_a`, `_b`, `_c`
        for tail in re.findall(r'`(_\w+)`', m[1]):
            found.update(n for n in index if n.startswith(m[0].split('_')[0] + '_') and n.endswith(tail))
    for a, b in re.findall(r'`(\w+)`(?: to |–| … )`(\w+)`', text):
        found.update(expand(index, a, b))
    for code in re.findall(r'`([^`\n]+)`', text):
        if code.endswith('*'):
            found.update(n for n in index if n.startswith(code[:-1]))
        found.update(WORD.findall(code))
    return found


def expand(index, a, b):
    """The functions from a to b: a numbered family, or the same file in line order."""
    ma, mb = re.fullmatch(r'(\D+)(\d+)(\D*)', a), re.fullmatch(r'(\D+)(\d+)(\D*)', b)
    if ma and mb and ma[1] == mb[1] and ma[3] == mb[3]:
        return [f'{ma[1]}{i}{ma[3]}' for i in range(int(ma[2]), int(mb[2]) + 1)]
    if a in index and b in index and index[a]['file'] == index[b]['file']:
        lo, hi = index[a]['start'], index[b]['start']
        stem, tail = a.split('_')[0], a[-1]
        return [n for n, r in index.items() if r['file'] == index[a]['file']
                and lo <= r['start'] <= hi and n.startswith(stem) and n[-1] == tail]
    return []


def check(index):
    inventory = {r['function'] for r in json.loads((RESEARCH / 'code_inventory.json').read_text())['functions']}
    errors, seen, compared = [], {}, collections.Counter()
    for stem, path in sorted(pages().items()):
        text = path.read_text(encoding='utf-8')
        if stem == PAGE.stem:
            text = HAND + text.split('\n' + HAND)[1]
        else:
            seen[stem] = named(index, text)
        for name in sorted((named(index, text) & inventory) - set(index)):
            errors.append(f'{stem}: `{name}` has no row')
        header = None
        for i, line in enumerate(text.splitlines(), 1):
            for m in re.finditer(r"`(\w+\.qc)`, `(\w+)\(\)`,? \(([^)]*code[^)]*)\)", line):
                row, label = index.get(m[2]), ANY_LABEL.match(m[3])
                if row and label:
                    compared['excerpt labels'] += 1
                    if (row['file'], row['label']) != (m[1], label[0]):
                        errors.append(f'{stem}:{i}: excerpt of {m[2]} disagrees with the row')
            if not line.startswith('|'):
                header = None
                continue
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if header is None:
                header = cells
                continue
            if header[0] != 'Function' or len(cells) != len(header):
                continue
            cell = dict(zip(header, cells))
            names = [n for n in re.findall(r'`(\w+)`', cells[0]) if n in index]
            place = cell.get('File, lines', cell.get('File', ''))
            files = set(re.findall(r'`(\w+\.qc)`', place))
            spans = re.findall(r'(?<![\d–])(\d+)–(\d+)', place)
            whole = re.fullmatch(r'`\w+`(?:, `\w+`)*', cells[0]) and cells[0].count('`') == 2 * len(names)
            for k, name in enumerate(names):
                row = index[name]
                compared['table cells'] += 1
                if files and row['file'] not in files:
                    errors.append(f"{stem}:{i}: {name} is in {row['file']}")
                if whole and len(spans) == len(names) and tuple(map(int, spans[k])) != (row['start'], row['end']):
                    errors.append(f"{stem}:{i}: {name} spans {row['start']}–{row['end']}")
                if 'Lineage' in cell and row['label'] not in ANY_LABEL.findall(cell['Lineage']):
                    errors.append(f"{stem}:{i}: {name} is {row['label']}")
    figures = set()
    for path in (ROOT / 'static' / 'figures').glob('*.svg'):
        text = re.sub(r'<[^>]+>', '|', path.read_text(encoding='utf-8'))
        figures.update(re.findall(r'(\w+)\(\)', text))
    for name in sorted((figures & inventory) - set(index)):
        errors.append(f'a figure names {name}, which has no row')
    seen[PAGE.stem] = named(index, PAGE.read_text(encoding='utf-8').split(CUT)[0])
    for r in index.values():
        absent = r['name'] not in seen[r['page']]
        if absent != (r['name'] in NOT_NAMED):
            errors.append(f"{r['name']}: home {r['home']} " + ('does not name it' if absent else 'names it; drop it from NOT_NAMED'))
    return errors, compared


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--check', action='store_true', help='change nothing and report disagreements')
    args = ap.parse_args()
    index = build()
    text = PAGE.read_text(encoding='utf-8')
    for mark in (CUT, HAND):
        if text.count('\n' + mark) != 1:
            raise SystemExit(f'{PAGE.name}: needs one heading {mark!r}')
    fresh = (text.split('\n' + CUT)[0].rstrip('\n') + '\n\n' + generate(index).rstrip('\n')
             + '\n\n' + HAND + text.split('\n' + HAND)[1])
    if not args.check:
        PAGE.write_text(fresh, encoding='utf-8')
    errors, compared = check(index)
    if args.check and fresh != text:
        errors.append(f'{PAGE.name} is stale: run function_index.py')
    if f'{len(index)} functions' not in fresh.split(CUT)[0]:
        errors.append(f'{PAGE.name}: the opening should say {len(index)} functions')
    for e in errors:
        print(e)
    homes = collections.Counter(r['home'] for r in index.values())
    print(f"{len(index)} functions in {len({r['file'] for r in index.values()})} files; "
          + ', '.join(f'{k} {v}' for k, v in compared.items()) + ' compared; '
          + ', '.join(f'{k}: {v}' for k, v in sorted(homes.items())))
    sys.exit(bool(errors))


if __name__ == '__main__':
    main()
