#!/usr/bin/env python3
"""Check the paperback and make a noninteractive KDP interior derivative."""
import argparse
import re
from pathlib import Path
import pymupdf as fitz


def check_fonts(path):
    with fitz.open(path) as pdf:
        fonts = {}

        for page in pdf:
            for font in page.get_fonts(full=True):
                xref = font[0]
                fonts[xref] = font[3]

        if not fonts:
            raise SystemExit(f"ERROR: No fonts detected in {path}")

        for xref, name in sorted(fonts.items()):
            if xref <= 0:
                raise SystemExit(
                    f"ERROR: Unembedded font in {path}: {name}"
                )

            _, _, _, data = pdf.extract_font(xref)

            if not data:
                raise SystemExit(
                    f"ERROR: Unembedded font in {path}: {name}"
                )

        return len(fonts)


def make_print(source, target, log):
    warnings = re.findall(r'^.*(?:Overfull \\hbox|Overfull \\vbox|Missing character:|undefined references|undefined on input|multiply defined).*$', log.read_text(errors='replace'), re.M)
    if warnings:
        raise RuntimeError('Resolve typesetting warnings before distributing:\n' + '\n'.join(warnings))
    with fitz.open(source) as pdf:
        assert len(pdf) % 2 == 0, 'Expected even page count (including final blank if needed)'
        assert all(abs(p.rect.width - 432) < .1 and abs(p.rect.height - 648) < .1 for p in pdf), 'Expected 6 x 9 in pages; change the preflight if changing trim size'
        assert not pdf.is_encrypted
        links = sum(len(p.get_links()) for p in pdf)
        assert links > 0 and pdf.get_toc(), 'Reading PDF should have working links and bookmarks'
        for p in pdf:
            for link in p.get_links():
                if link['kind'] == fitz.LINK_GOTO:
                    assert 0 <= link['page'] < len(pdf), f'Broken PDF destination on page {p.number+1}'
                p.delete_link(link)
            for annot in list(p.annots() or []):
                p.delete_annot(annot)
        pdf.set_toc([])
        pdf.set_metadata({})
        pdf.del_xml_metadata()
        pdf.save(target, garbage=4, deflate=True)
    with fitz.open(source) as a, fitz.open(target) as b:
        assert len(a) == len(b) and not b.get_toc()
        for x, y in zip(a, b):
            assert not y.get_links() and not list(y.annots() or [])
            assert x.rect == y.rect and x.get_text() == y.get_text()
            # Compare page appearance with annotations suppressed; does not rasterize the output PDF.
            assert x.get_pixmap(annots=False).samples == y.get_pixmap(annots=False).samples, f'Printed page changed: {x.number+1}'
    check_fonts(source)
    check_fonts(target)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('target', type=Path)
    p.add_argument('--log', type=Path, required=True)
    a = p.parse_args()
    make_print(a.source, a.target, a.log)
