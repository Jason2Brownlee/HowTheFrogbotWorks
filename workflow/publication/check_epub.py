#!/usr/bin/env python3
"""Normalize Pandoc EPUB spine semantics and validate all internal destinations."""
import argparse
from book import inventory
import posixpath
import re
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED

XHTML = '{http://www.w3.org/1999/xhtml}'
EPUB = '{http://www.idpf.org/2007/ops}'
OPF = '{http://www.idpf.org/2007/opf}'


def check(path):
    with ZipFile(path) as z:
        assert z.testzip() is None
        files = {n: z.read(n) for n in z.namelist()}
    opf_name = next(n for n in files if n.endswith('.opf'))
    opf = ET.fromstring(files[opf_name])
    base = posixpath.dirname(opf_name)
    manifest = {e.attrib['id']: posixpath.join(base, e.attrib['href'])
                for e in opf.findall(f'{OPF}manifest/{OPF}item')}
    assert all(n in files for n in manifest.values())
    spine = opf.findall(f'{OPF}spine/{OPF}itemref')
    documents = {n: ET.fromstring(data) for n, data in files.items() if n.endswith('.xhtml')}
    copyright_id = None
    expected = [s for s, *_ in inventory()]
    found = []
    for item in spine:
        key = item.attrib['idref']
        name = manifest[key]
        root = documents[name]
        section = root.find(f'.//{XHTML}section')
        if section is None:
            continue
        sid = section.get('id', '').removeprefix('id_')
        if sid not in expected:
            continue
        found.append(sid)
        if sid == '00-copyright':
            copyright_id = key
        if sid.startswith('00-'):
            kind = 'frontmatter'
        elif sid.startswith('appendix-') or re.match(r'^9[0-9]-', sid):
            kind = 'backmatter'
        elif re.match(r'^\d\d-', sid):
            kind = 'bodymatter'
        else:
            continue
        files[name] = re.sub(rb'(<body epub:type=")[^"]+("[^>]*>)',
                             rb'\g<1>' + kind.encode() + rb'\g<2>', files[name], count=1)
    assert found == expected, f'EPUB spine differs from manuscript: {found} vs {expected}'
    if copyright_id is not None:
        # Put the copyright before the visible navigation page, after the title page.
        data = files[opf_name].decode()
        nav = re.search(r'^[ \t]*<itemref idref="nav"[^>]*/>\n', data, re.M)
        assert nav, 'Missing visible navigation spine entry'
        nav_text = nav.group()
        data = data[:nav.start()] + data[nav.end():]
        pattern = rf'(^[ \t]*<itemref idref="{re.escape(copyright_id)}"[^>]*/>\n)'
        data, count = re.subn(pattern, lambda m: m[1] + nav_text, data, count=1, flags=re.M)
        assert count == 1
        files[opf_name] = data.encode()
    # An unset draft date is editorial text on the title page, not a date in OPF.
    files[opf_name] = re.sub(rb'\s*<dc:date[^>]*>\s*</dc:date>', b'', files[opf_name])
    # Check every actual generated XHTML target, including cross-chapter links.
    ids = {n: {e.get('id') for e in root.iter() if e.get('id')} for n, root in documents.items()}
    checked = 0
    for n, root in documents.items():
        for el in root.iter():
            for attr in ('href', 'src'):
                if attr not in el.attrib:
                    continue
                url = urlsplit(el.attrib[attr])
                if url.scheme or url.netloc:
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(n), unquote(url.path))) if url.path else n
                assert target in files, f'{n}: missing {target}'
                if url.fragment and target in ids:
                    assert unquote(url.fragment) in ids[target], f'{n}: missing {target}#{url.fragment}'
                checked += 1
    with tempfile.NamedTemporaryFile(dir=path.parent, suffix='.epub', delete=False) as f:
        tmp = Path(f.name)
    try:
        with ZipFile(tmp, 'w', ZIP_DEFLATED) as z:
            z.writestr('mimetype', files.pop('mimetype'), compress_type=ZIP_STORED)
            for n, data in files.items():
                z.writestr(n, data)
        tmp.replace(path)
        path.chmod(0o644)
    finally:
        tmp.unlink(missing_ok=True)



if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('epub', type=Path)
    check(parser.parse_args().epub)
