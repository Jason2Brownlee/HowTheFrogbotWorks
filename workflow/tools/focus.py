"""Small, read-only extracts from the current book. Run with --help."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
W = ROOT / 'workflow'
R = W / 'research'


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def short_path(chapters):
    docs = ROOT / 'content/docs'
    summary, closing = docs/'00-summary.md', docs/'90-conclusion.md'
    if summary.exists():
        yield summary.read_text()
    for ch in chapters:
        path = ROOT / ch['file']
        body = re.sub(r'\A---\n.*?\n---\n', '', path.read_text(), count=1, flags=re.S)
        first = re.search(r'^## ', body, re.M)
        ends = list(re.finditer(r'^## .*\{#practical-meaning\}\s*$', body, re.M))
        if not first or len(ends) != 1 or first.start() >= ends[0].start():
            raise ValueError(f'Check opening and practical heading in {path.name}')
        after = re.search(r'^## ', body[ends[0].end():], re.M)
        stop = ends[0].end() + after.start() if after else len(body)
        yield f"# {ch['label']}\n\n{body[:first.start()].strip()}\n\n{body[ends[0].start():stop].strip()}"
    if closing.exists():
        yield closing.read_text()


def functions(n, body):
    homes = set(re.findall(r'^\| Ch\. '+str(n)+r' \| `([^`]+)` \| `([^`]+)`',
                           (R/'chapter_map.md').read_text(), re.M))
    names = set(re.findall(r'\w+', body))
    for row in read(R/'code_inventory.json')['functions']:
        home = (row['file'], row['function']) in homes
        if home or row['function'] in names:
            yield dict(row, home_here=home)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=['claims','functions','issues','short','brief'])
    parser.add_argument('chapter', nargs='?', type=int, help='chapter number, optional for short and issues')
    parser.add_argument('-q','--find', help='case-insensitive literal filter on complete records')
    parser.add_argument('--full', action='store_true', help='include claim basis, call lists and complete issue text')
    a = parser.parse_args()
    chapters = read(R/'brief.json')['chapters']
    n = a.chapter
    if n is not None and not 1 <= n <= len(chapters):
        parser.error('chapter outside book')
    ch = chapters[n-1] if n else None
    if a.kind == 'short':
        for part in short_path([ch] if ch else chapters):
            print(part, end='\n\n')
        return
    if a.kind == 'issues':
        pattern = n and rf'\b(?:chapters?|ch\.)\s*0?{n}\b|§{n}\.|(?:reader|code_check)_0?{n}\b|docs/{n:02d}-'
        for i, issue in enumerate(read(W/'status.json')['open'], 1):
            if n and not re.search(pattern, issue, re.I):
                continue
            if not a.find or a.find.lower() in issue.lower():
                print(i, issue if a.full or len(issue)<=200 else issue[:200]+'…')
        return
    if not ch:
        parser.error('supply a chapter number')
    if a.kind == 'brief':
        print(ch['focus'])
        return
    if a.kind == 'claims':
        rows = (r for r in read(R/'claims.json') if Path(ch['file']).name in r['home'])
        keys = ('id','claim','status')
    else:
        rows = functions(n, (ROOT/ch['file']).read_text())
        keys = ('file','start','end','function','build','home_here')
    for row in rows:
        if not a.find or any(a.find.lower() in str(v).lower() for v in row.values()):
            print(json.dumps(row if a.full else {k:row[k] for k in keys}, ensure_ascii=False))


if __name__ == '__main__':
    main()
