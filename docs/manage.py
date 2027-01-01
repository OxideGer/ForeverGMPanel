"""Maintain translated READMEs and a separate GitHub wiki checkout. Python 3.10+."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

DOCS = Path(__file__).resolve().parent
REPO = DOCS.parent
CONFIG = json.loads((DOCS / 'languages.json').read_text(encoding='utf-8'))
NAME = CONFIG['repository']
LANG = CONFIG['languages']
PAGES = list(LANG['en']['titles'])
BASE = 'https://github.com/OxideGer/' + NAME
WIKI = BASE + '/wiki'
NAV = re.compile(r'<!-- languages:start -->.*?<!-- languages:end -->\n*', re.S)
REV = re.compile(r'<!-- translated-from: ([a-f0-9]{64}) -->\n*')
ANCHOR = re.compile(r'<a name="doc-[a-z0-9-]+"></a>\n')
LINK = re.compile(r'\]\(([^)]+)\)')


def clean(text):
    return ANCHOR.sub('', REV.sub('', NAV.sub('', text))).strip() + '\n'


def digest(text):
    return hashlib.sha256(clean(text).encode()).hexdigest()


def slug(lang, page):
    return page if lang == 'en' else lang.upper() + '-' + page


def url(lang, page):
    return WIKI + '/' + slug(lang, page)


def readme(lang):
    return REPO / 'README.md' if lang == 'en' else DOCS / 'readme' / f'README.{lang}.md'


def bar(lang, page):
    def dest(code):
        if page != 'README':
            return url(code, page)
        if code == 'en':
            return '../../README.md'
        return ('docs/readme/' if lang == 'en' else '') + readme(code).name

    links = [f"**{d['name']}**" if code == lang else f"[{d['name']}]({dest(code)})"
             for code, d in LANG.items()]
    rows = ['🌐 ' + ' · '.join(links[:5]) + '  ', ' · '.join(links[5:])]
    if page != 'README':
        data = LANG[lang]
        rows.extend(['', '<details>', f"<summary><strong>{data['contents']}</strong></summary>", ''])
        for key, title in data['titles'].items():
            rows.append('- ' + (f'**{title}**' if key == page else f'[{title}]({url(lang,key)})'))
        rows += ['', '</details>']
    return '<!-- languages:start -->\n' + '\n'.join(rows).replace('  \n','<br>\n') + '\n<!-- languages:end -->\n\n'


def anchors(english):
    return [re.sub('[^a-z0-9 -]', '', h.lower()).replace(' ', '-')
            for h in re.findall(r'^## (.+)$', english, re.M)]


def localize(target, lang, page):
    if lang == 'en':
        return target
    if target == WIKI or target.startswith(WIKI + '/'):
        part = target[len(WIKI):].strip('/') or 'Home'
        for code in LANG:
            if part.startswith(code.upper() + '-'):
                part = part[len(code)+1:]
                break
        return url(lang, part)
    if target in (BASE, BASE + '#installation'):
        return BASE + '/blob/' + NAME + '-dev/docs/readme/' + readme(lang).name + (
            '#doc-installation' if target.endswith('#installation') else '')
    if page == 'README':
        if target.startswith('#'):
            return target if target.startswith('#doc-') else '#doc-' + target[1:]
        if not target.startswith(('https://','../../')):
            return '../../' + target
    return target


def render(body, lang, page, english, revision):
    text = LINK.sub(lambda m: '](' + localize(m[1], lang, page) + ')', clean(body))
    menu = bar(lang, page)
    if page == 'README':
        if lang != 'en':
            ids = iter(anchors(english))
            text = re.sub(r'^## ', lambda _: '<a name="doc-' + next(ids) + '"></a>\n## ', text, flags=re.M)
        image = re.search(r'^!\[.*?\]\(.*?\)\n\n', text, re.M)
        if not image:
            raise ValueError('Missing README cover')
        text = text[:image.end()] + menu + text[image.end():]
    else:
        text = menu + text
    if lang != 'en':
        text += f'\n<!-- translated-from: {revision} -->\n'
    return text


def validate(source, body, lang, page):
    problems = []
    for label, pattern in [('sections', r'^(#{1,6}) '), ('code', r'`([^`\n]+)`'),
                           ('alerts', r'\[!(?:IMPORTANT|WARNING|TIP|CAUTION|NOTE)\]'),
                           ('version', r'(?<!\d)\d+\.\d+\.\d+(?:\.\d+)?(?:-beta\d+)?(?!\d)')]:
        def signature(text):
            matches = re.findall(pattern, text, re.M)
            return matches if label == 'sections' else Counter(matches)
        if signature(source) != signature(body):
            problems.append(label)
    links = Counter(localize(t, lang, page) for t in LINK.findall(source))
    if links != Counter(LINK.findall(body)):
        problems.append('link targets')
    for t in links:
        if t.startswith(WIKI + '/') and t not in {url(lang,p) for p in PAGES}:
            problems.append('unknown page ' + t)
        if t.startswith('#') and t.removeprefix('#').removeprefix('doc-') not in anchors(source):
            problems.append('unknown anchor ' + t)
        if not t.startswith(('https://','#')) and not (readme(lang).parent / t).is_file():
            problems.append('missing file ' + t)
    def tables(text):
        return [r.count('|') for r in text.splitlines() if r.startswith('|')]
    if tables(source) != tables(body):
        problems.append('table layout')
    if body.count('**') % 2 or body.count('`') % 2:
        problems.append('markup')
    if lang != 'en' and source == body:
        problems.append('untranslated')
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wiki', type=Path, default=REPO.parent / (NAME + '.wiki'))
    parser.add_argument('--write', action='store_true', help='Refresh generated navigation and links')
    parser.add_argument('--approve', action='append', default=[], metavar='LANG/PAGE',
                        help='Record a translated page as matching current English after review')
    args = parser.parse_args()
    if not (args.wiki / 'Home.md').is_file():
        parser.error('Pass the matching wiki checkout with --wiki')
    if args.approve and not args.write:
        parser.error('--approve requires --write')
    errors = []
    def check(file, wanted):
        if not file.exists() or file.read_text(encoding='utf-8') != wanted:
            if args.write:
                file.write_text(wanted, encoding='utf-8', newline='\n')
            else:
                errors.append(f'{file.name}: refresh generated content')
    for code, data in LANG.items():
        current = 0
        if set(data['titles']) != set(PAGES):
            errors.append(f'{code}: incomplete navigation labels')
        for page in ['README', *PAGES]:
            def path(c):
                return readme(c) if page=='README' else args.wiki / (slug(c, page) + '.md')
            key = code + '/' + page
            if not path(code).is_file() or not path('en').is_file():
                errors.append(key + ': missing page')
                continue
            original = clean(path('en').read_text(encoding='utf-8'))
            translated = path(code).read_text(encoding='utf-8')
            revision = REV.search(translated)
            expected = digest(original)
            rev = expected if key in args.approve or code=='en' else (revision[1] if revision else '')
            if rev != expected:
                errors.append(key + ': translation needs review')
            if len(anchors(translated)) != len(anchors(original)):
                errors.append(key + ': section count')
                continue
            wanted = render(translated, code, page, original, rev)
            problems = validate(original, clean(wanted), code, page)
            if problems:
                errors.append(key + ': ' + ', '.join(problems))
                continue
            if rev:
                check(path(code), wanted)
            if rev == expected:
                current += 1
        print(f'{code:6} {current:2}/{len(PAGES)+1} current')
    sidebar = ['### 🌐 Languages', ''] + [f"- [{d['name']}]({url(c, 'Home')})" for c,d in LANG.items()]
    sidebar += ['', '### Quick links', '', f'- [Download]({BASE}#installation)',
                f'- [Changelog]({BASE}/blob/{NAME}-dev/{NAME}/CHANGELOG.txt)',
                f'- [Report an issue]({BASE}/issues)', '- [Discord](https://discord.gg/QJBM6tR3E4)']
    check(args.wiki / '_Sidebar.md', '\n'.join(sidebar) + '\n')
    check(args.wiki / '_Footer.md', f'[{NAME.replace("Panel"," Panel")}]({BASE}) · [Issues]({BASE}/issues) · [Discord](https://discord.gg/QJBM6tR3E4)\n')
    for error in errors:
        print(error)
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
