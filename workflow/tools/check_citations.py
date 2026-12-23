"""Match every author-year citation in the manuscript to one bibliography entry.

Run from the project root. Prints problems and a one-line summary; exits 1 on
a citation without exactly one entry, an uncited entry, an entry out of
alphabetical order, an entry without a visible URL or a commit number. It checks identity only,
never whether a source supports the claim.
"""
import re
import sys
from pathlib import Path

DOCS = Path('content/docs')
BIB = DOCS / '98-references.md'
YEAR = r'(?:19|20)\d\d(?:–(?:19|20)\d\d|[a-z])?'


def entries():
    """Return [(name, year, body)] in file order."""
    text = BIB.read_text(encoding='utf-8')
    found = []
    for block in re.split(r'^---$', text.split('---', 2)[2], flags=re.M):
        for line in block.splitlines():
            head = line.replace('*', '').strip()
            m = re.fullmatch(rf'(.+?) \(({YEAR})\)\.', head)
            if line.startswith('**') and m:
                name = re.sub(r', [A-Z]\.$', '', m[1]).lower()
                found.append((name, m[2], block))
                break
    return found


def main():
    problems = []
    bib = entries()
    names = [name for name, _, _ in bib]
    if names != sorted(names):
        problems.append('bibliography is not alphabetical')
    count = {(name, year): 0 for name, year, _ in bib}
    if len(count) != len(bib):
        problems.append('duplicate author and year in the bibliography')
    for name, year, body in bib:
        if re.search(r'`[0-9a-f]{7,40}`', body):
            problems.append(f'commit number: {name} {year}')
        if not re.search(r'<https?://[^>]+>', body):
            problems.append(f'no visible URL: {name} {year}')
    # A long title may be cited by its opening words.
    short = {re.split(r', version | and mods ', n)[0] for n in names}
    known = '|'.join(re.escape(n) for n in
                     sorted(short | set(names), key=len, reverse=True))
    cite = re.compile(rf'(?<!\w)({known})(?:, | \()({YEAR}(?:, {YEAR})*)', re.I)
    # An unknown author is caught by the shape of a parenthetical citation.
    shape = re.compile(rf'\((?:[^()]*; )?([A-Z*][^();]*?), ({YEAR})[,)]')
    total = 0
    for path in sorted(Path('content').rglob('*.md')):
        if path == BIB:
            continue
        for number, line in enumerate(
                path.read_text(encoding='utf-8').splitlines(), 1):
            plain = line.replace('*', '')
            where = f'{path.name}:{number}'
            for m in cite.finditer(plain):
                for year in m[2].split(', '):
                    total += 1
                    hits = [k for k in count if k[1] == year
                            and k[0].startswith(m[1].lower())]
                    if len(hits) == 1:
                        count[hits[0]] += 1
                    else:
                        problems.append(f'{where}: {m[1]} {year} has '
                                        f'{len(hits)} entries')
            for m in shape.finditer(plain):
                if not re.fullmatch(known, m[1], re.I):
                    problems.append(f'{where}: unknown source {m[0]}')
    problems += [f'uncited: {n} {y}' for (n, y), c in count.items() if not c]
    print(*problems, sep='\n', end='\n' if problems else '')
    print(f'{total} citations, {len(bib)} entries, {len(problems)} problems')
    return bool(problems)


if __name__ == '__main__':
    sys.exit(main())
