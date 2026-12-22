#!/usr/bin/env python3
"""Check that every fenced `c` block in a chapter is an exact excerpt of the stored source.

Usage: check_excerpts.py content/docs/02-the-waypoint-graph.md [more chapters]

Label. Every block that opens with a line that is exactly ```c is labeled by the paragraph
immediately before it: the run of non-blank lines that ends at the last non-blank line above
the fence, stopped by a blank line or by another fence. Anywhere in that paragraph, `From`
(capital F, as a word) or `Also from`, followed by a space and a file name ending in `.qc` in
backticks, names the source, as in *From `marker.qc`, `TravelTime()` ...* or in the middle
of a sentence, as in "... three loops over Field's client list. From `botai.qc`:". If the
paragraph names more than one, the last one counts. Write `in 0.13` directly after the file
name (From `botai.qc` in 0.13) to check against workflow/code/0.13/src instead of 0.12c.
Lower-case uses such as "read from `world.qc`" or "Values from `defs.qc`" are not labels.

Continuation. A paragraph that contains `Also from` but names no `.qc` file, as in
*Also from `Calc_G_time_1()`: ...*, continues the previous labeled block of the same chapter
and is checked against that block's file and version. With no earlier labeled block it is
unlabeled.

Unlabeled blocks fail. A ```c block whose paragraph carries no label, or whose label names a
file that is not stored, is reported with its line number and makes the exit status 1. Text
sketches and other listings must use another fence language (`text`), which is ignored.

Segments. Inside a block, a line that is only `// [lines omitted` and the rest of the
bracket (any indentation, optional text after the bracket) separates segments. Each segment
must appear, in order, as consecutive source lines after tabs become four spaces and CR is
dropped. A block may be shifted left as a whole: every line must then lack the same number of
leading spaces, so relative indentation is still checked. Exit status 1 if any segment fails or any block is unlabeled.

Output: one line per failure as path:line: message, then per chapter
`path: B blocks checked, S segments match, F do not, U blocks unlabeled`.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = {'0.12c': ROOT/'workflow/code/0.12c/src', '0.13': ROOT/'workflow/code/0.13/src'}
FENCE_C = re.compile(r'^```c\s*$')
LABEL = re.compile(r'(?<![A-Za-z])(?:From|Also from) `([A-Za-z0-9_]+\.qc)`( in 0\.13)?')
ALSO = re.compile(r'(?<![A-Za-z])Also from\b')
OMIT = re.compile(r'\s*// \[lines omitted')

def source_lines(version, name):
    p = SRC[version]/name
    if not p.is_file():
        return None
    raw = p.read_bytes().decode('latin-1').replace('\r', '')
    return [l.replace('\t', '    ') for l in raw.split('\n')]

def paragraph_before(text, i):
    """Return the paragraph, joined into one line, that ends just above line i."""
    k = i - 1
    while k >= 0 and not text[k].strip():
        k -= 1
    lines = []
    while k >= 0 and text[k].strip() and not text[k].startswith('```'):
        lines.append(text[k]); k -= 1
    return ' '.join(reversed(lines))

def find_label(para, previous):
    hits = list(LABEL.finditer(para))
    if hits:
        m = hits[-1]
        return m.group(1), '0.13' if m.group(2) else '0.12c'
    if ALSO.search(para) and previous:
        return previous
    return None

def match(segs, src, shift):
    """Return the segments not found, in order, when the whole block is shifted left."""
    pad, missing, pos = ' ' * shift, [], 0
    for s in segs:
        want = [pad + l if l.strip() else '' for l in s]
        for st in range(pos, len(src) - len(s) + 1):
            if all((g if g.strip() else '') == w for g, w in zip(src[st:st+len(s)], want)):
                pos = st + len(s); break
        else:
            missing.append(s)
    return missing

def check(path):
    text = pathlib.Path(path).read_text(encoding='utf-8').split('\n')
    blocks = ok = bad = unlabeled = 0
    previous = None
    i = 0
    while i < len(text):
        if FENCE_C.match(text[i]):
            j = i + 1
            while j < len(text) and not text[j].startswith('```'): j += 1
            body = text[i+1:j]
            label = find_label(paragraph_before(text, i), previous)
            src = source_lines(label[1], label[0]) if label else None
            if label is None:
                unlabeled += 1
                print(f'{path}:{i+1}: ```c block has no From label naming a .qc file in the paragraph before it')
            elif src is None:
                unlabeled += 1
                print(f'{path}:{i+1}: label names {label[0]}, which is not stored under {label[1]}')
            else:
                previous = label
                blocks += 1
                name, ver = label
                segs, cur = [], []
                for l in body:
                    if OMIT.match(l):
                        if cur: segs.append(cur)
                        cur = []
                    else:
                        cur.append(l)
                if cur: segs.append(cur)
                shifts = [0] + sorted({len(l) - len(l.lstrip()) for l in src if l.strip()} - {0})
                best = min((match(segs, src, k) for k in shifts), key=lambda r: len(r))
                for s in best:
                    bad += 1
                    print(f'{path}:{i+1}: segment not found in {ver} {name}, in order: {s[0][:70]!r}')
                ok += len(segs) - len(best)
            i = j
        i += 1
    return blocks, ok, bad, unlabeled

if __name__ == '__main__':
    failed = 0
    for p in sys.argv[1:]:
        blocks, ok, bad, unlabeled = check(p)
        print(f'{p}: {blocks} blocks checked, {ok} segments match, {bad} do not, {unlabeled} blocks unlabeled')
        failed += bad + unlabeled
    sys.exit(1 if failed else 0)
