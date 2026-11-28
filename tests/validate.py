"""Dependency-free structural checks for the generated site."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import hashlib
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
SITE_ORIGIN = 'https://sameena70.github.io'
RESUME_SHA256 = 'efc14a11672274be2de1d1e8d8322f1443627c21c8868674625b094fda8fc0db'


class PageParser(HTMLParser):
    """Collect structural tags, IDs, and internal asset/link references."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.dups = []
        self.refs = []
        self.h1 = 0
        self.footer = 0
        self.title = False
        self.main = 0

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if 'id' in attr_map:
            if attr_map['id'] in self.ids:
                self.dups.append(attr_map['id'])
            self.ids.add(attr_map['id'])
        if tag == 'h1':
            self.h1 += 1
        elif tag == 'main':
            self.main += 1
        elif tag == 'footer':
            self.footer += 1
        elif tag == 'title':
            self.title = True

        for key in ('href', 'src'):
            if key in attr_map:
                self.refs.append(attr_map[key])
        if tag == 'meta' and attr_map.get('property') == 'og:image':
            self.refs.append(attr_map['content'].replace(SITE_ORIGIN, ''))


def validate():
    files = list(DIST.rglob('*.html'))
    pages = {}
    errors = []
    checks = 0

    for html_file in files:
        parser = PageParser()
        text = html_file.read_text(encoding='utf-8')
        parser.feed(text)
        pages[html_file] = parser

        assertions = [
            (parser.h1 == 1, 'single H1'),
            (parser.main == 1, 'single main'),
            (parser.footer == 0, 'no footer'),
            (parser.title, 'title present'),
            (not parser.dups, 'unique ids'),
            (not re.search(r'\b(?:TODO|FIXME|TBD)\b|lorem ipsum', text, re.I), 'no draft placeholders'),
        ]
        for condition, msg in assertions:
            checks += 1
            if not condition:
                errors.append(f'{html_file}: {msg}')

    for html_file, parser in pages.items():
        for ref in parser.refs:
            parsed = urlsplit(ref)
            if parsed.scheme or parsed.netloc:
                continue
            if not parsed.path:
                target = html_file
            else:
                target = (
                    (DIST / unquote(parsed.path.lstrip('/')))
                    if parsed.path.startswith('/')
                    else html_file.parent / unquote(parsed.path)
                )
                if target.is_dir():
                    target = target / 'index.html'
            checks += 1
            if not target.is_file():
                errors.append(f'{html_file.relative_to(DIST)} broken {ref}')
                continue
            if parsed.fragment and target in pages and parsed.fragment not in pages[target].ids:
                errors.append(f'{html_file.relative_to(DIST)} missing fragment {ref}')

    resume_bytes = (DIST / 'resume/Sameena_Kausar_Resume.pdf').read_bytes()
    site_checks = [
        (len(files) == 15, 'expected 15 HTML files'),
        ((DIST / '.nojekyll').exists(), 'nojekyll'),
        (resume_bytes.startswith(b'%PDF'), 'resume PDF'),
        (hashlib.sha256(resume_bytes).hexdigest() == RESUME_SHA256, 'approved resume SHA256'),
        (len(ET.parse(DIST / 'sitemap.xml').getroot()) == 14, 'sitemap entries'),
    ]
    checks += len(site_checks)
    for ok, msg in site_checks:
        if not ok:
            errors.append(msg)

    print(f'{checks} structural checks, {len(errors)} errors; {len(files)} pages')
    for err in errors:
        print(err)
    if errors:
        sys.exit(1)


if __name__ == '__main__':
    validate()
