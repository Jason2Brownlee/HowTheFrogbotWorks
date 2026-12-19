#!/usr/bin/env python3
"""Check that every fenced `c` block in a chapter is an exact excerpt of the stored source.

Usage: check_excerpts.py content/docs/02-the-waypoint-graph.md [more chapters]

A block is preceded (within three lines) by a line that starts with `From` or `*From` and
names a file in backticks, as in *From `marker.qc`, `TravelTime()` ...*. Add `in 0.13` after
the file name to check against workflow/code/0.13/src instead of 0.12c. Inside a block, a
line that is only `// [lines omitted]` (any indentation, optional text after the bracket)
separates segments. Each segment must appear, in order, as consecutive source lines after
tabs become four spaces and CR is dropped. Blocks with no `From` line (the text sketches use
`text`) are skipped. Exit status 1 if any segment fails.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = {'0.12c': ROOT/'workflow/code/0.12c/src', '0.13': ROOT/'workflow/code/0.13/src'}

def source_lines(version, name):
    p = SRC[version]/name
    raw = p.read_bytes().decode('latin-1').replace('\r', '')
    return [l.replace('\t', '    ') for l in raw.split('\n')]

def check(path):
    text = pathlib.Path(path).read_text(encoding='utf-8').split('\n')
    bad = ok = 0
    i = 0
    while i < len(text):
        if text[i].startswith('```c'):
            j = i + 1
            while not text[j].startswith('```'): j += 1
            body = text[i+1:j]
            label = None
            for k in range(i-1, max(i-4, -1), -1):
                if re.match(r'\*?From ', text[k]):
                    label = text[k]; break
            if label is None:
                i = j + 1; continue
            m = re.search(r'`([A-Za-z0-9_]+\.qc)`', label)
            ver = '0.13' if re.search(r'in 0\.13', label) else '0.12c'
            src = source_lines(ver, m.group(1))
            segs, cur = [], []
            for l in body:
                if re.match(r'\s*// \[lines omitted', l):
                    if cur: segs.append(cur)
                    cur = []
                else:
                    cur.append(l)
            if cur: segs.append(cur)
            pos = 0
            for s in segs:
                found = None
                for st in range(pos, len(src) - len(s) + 1):
                    if src[st:st+len(s)] == s:
                        found = st; break
                if found is None:
                    bad += 1
                    print(f'{path}:{i+1}: segment not found in {ver} {m.group(1)}, in order: {s[0][:70]!r}')
                else:
                    ok += 1; pos = found + len(s)
            i = j
        i += 1
    return ok, bad

if __name__ == '__main__':
    tot_bad = 0
    for p in sys.argv[1:]:
        ok, bad = check(p)
        print(f'{p}: {ok} segments match, {bad} do not')
        tot_bad += bad
    sys.exit(1 if tot_bad else 0)
