#!/usr/bin/env python3
"""Check the paperback and make a noninteractive KDP interior derivative."""
import argparse
import math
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


# KDP paperback, 8.27 x 11.69 in, no bleed. Read 23 December 2026 in a copy
# stored on 27 October 2026 of
# https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6
TRIM = (8.27 * 72, 11.69 * 72)
MIN_PAGES, MAX_PAGES = 24, 780  # black ink on white paper
OUTSIDE = 0.25 * 72
GUTTER = ((150, 0.375), (300, 0.5), (500, 0.625), (700, 0.75), (828, 0.875))


def check_size(pdf):
    assert MIN_PAGES <= len(pdf) <= MAX_PAGES, f'KDP takes {MIN_PAGES} to {MAX_PAGES} pages at this size, not {len(pdf)}'
    assert all(abs(p.rect.width - TRIM[0]) < .1 and abs(p.rect.height - TRIM[1]) < .1 for p in pdf), 'Expected A4 pages, 8.27 x 11.69 in; change the preflight if changing trim size'


def check_margins(pdf):
    """Measure the ink on every page against KDP's gutter and outer margins."""
    gutter = next(inches for limit, inches in GUTTER if len(pdf) <= limit) * 72
    for p in pdf:
        pix = p.get_pixmap(colorspace=fitz.csGRAY, annots=False)
        width, height, data = pix.width, pix.height, pix.samples
        blank = b'\xff' * width
        rows = [data[i*pix.stride:i*pix.stride+width] for i in range(height)]
        inked = [i for i, row in enumerate(rows) if row != blank]
        if not inked:
            continue
        left = min(width - len(rows[i].lstrip(b'\xff')) for i in inked)
        right = min(width - len(rows[i].rstrip(b'\xff')) for i in inked)
        recto = p.number % 2 == 0
        inside, outside = (left, right) if recto else (right, left)
        # A pixel is one point. Allow one for antialiasing.
        for name, space, least in (('gutter', inside, gutter), ('outer margin', outside, OUTSIDE),
                                   ('top margin', inked[0], OUTSIDE), ('bottom margin', height - 1 - inked[-1], OUTSIDE)):
            assert space >= math.floor(least) - 1, f'Page {p.number+1}: {name} is {space/72:.2f} in, KDP needs {least/72:.3f} in'


def make_print(source, target, log):
    warnings = re.findall(r'^.*(?:Overfull \\hbox|Overfull \\vbox|Missing character:|undefined references|undefined on input|multiply defined).*$', log.read_text(errors='replace'), re.M)
    if warnings:
        raise RuntimeError('Resolve typesetting warnings before distributing:\n' + '\n'.join(warnings))
    with fitz.open(source) as pdf:
        assert len(pdf) % 2 == 0, 'Expected even page count (including final blank if needed)'
        check_size(pdf)
        check_margins(pdf)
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
