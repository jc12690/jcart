#!/usr/bin/env python3
"""
Copies the site's Google Fonts into assets/fonts/ so every page loads its type
from jarredmcarter.com itself.

    python3 tools/fonts.py

Why: a page that links Google's stylesheet can't draw any text until the
visitor's phone has opened a second connection, to fonts.googleapis.com, and
fetched it. On a phone in Instagram's browser, far from Google's nearest
server, that was most of a second before the first paint (Cloudflare's
real-visitor numbers for /quickbio/, December 2026). Served from this site, the
fonts come over the connection the page already opened.

What it does: asks Google for the stylesheets the pages used to link (with a
Safari user agent, so the answer is woff2 split into character sets), keeps
only the character sets the site's text uses (Latin and Latin Extended always),
downloads those files, and writes assets/fonts/fonts.css. Every page links that
one stylesheet; a browser downloads a font file only when a page draws a
character in it.

Rerun it after adding a font family or weight (add it to FAMILIES below), or
after adding text in an alphabet the site hasn't used before. Then check the
pages, since Google may have updated a font.

All these fonts are under the SIL Open Font License 1.1, which allows hosting
them yourself. The license and copyright travel inside each font file.
"""
import html, os, re, ssl, sys, urllib.request

# The python.org build of Python ships without the Mac's certificates, so use
# certifi's list when it's installed. Apple's own python3 works either way.
try:
    import certifi
    TLS = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    TLS = ssl.create_default_context()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'fonts')

# Everything any page uses, in Google Fonts' own spelling.
FAMILIES = [
    'Big+Shoulders+Display:wght@800',
    'Geist:wght@400;500',
    'Geist+Mono:wght@400;500',
    'Instrument+Serif:ital@0;1',
    'Pacifico',
    'Silkscreen:wght@400;700',
    'Space+Grotesk:wght@400;500;700',
]
CSS_URL = 'https://fonts.googleapis.com/css2?' + '&'.join('family=' + f for f in FAMILIES) + '&display=swap'
UA = ('Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 '
      '(KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1')
ALWAYS = {'latin', 'latin-ext'}
TEXT_FILES = ('.html', '.js', '.json', '.css')
SKIP_DIRS = {'.git', 'tools', 'node_modules', 'fonts'}


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60, context=TLS) as r:
        return r.read()


def site_chars():
    """Every character in the site's pages, scripts, styles, and content."""
    chars = set()
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f.endswith(TEXT_FILES):
                with open(os.path.join(d, f), encoding='utf-8', errors='ignore') as fh:
                    text = fh.read()
                chars |= set(html.unescape(text))
                for m in re.finditer(r'\\([0-9a-fA-F]{4,6})', text):   # CSS and JS escapes like \2197
                    chars.add(chr(int(m.group(1), 16)))
    return {ord(c) for c in chars}


def covers(unicode_range, codepoints):
    for part in unicode_range.split(','):
        part = part.strip().replace('U+', '')
        lo, _, hi = part.partition('-')
        lo, hi = int(lo, 16), int(hi or lo, 16)
        if any(lo <= c <= hi for c in codepoints):
            return True
    return False


def main():
    css = get(CSS_URL).decode()
    blocks = re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})', css, re.S)
    if not blocks:
        sys.exit('Google sent no @font-face rules; nothing was changed.')
    used = site_chars()

    keep = []
    for subset, block in blocks:
        rng = re.search(r'unicode-range: ([^;]+);', block).group(1)
        if subset in ALWAYS or covers(rng, used):
            keep.append((subset, block))

    # Name each file family-style-subset, adding the weight only where one
    # family ships a separate file per weight.
    def facts(block):
        fam = re.search(r"font-family: '([^']+)'", block).group(1)
        style = re.search(r'font-style: (\w+)', block).group(1)
        weight = re.search(r'font-weight: ([\d ]+)', block).group(1).strip()
        url = re.search(r'url\((\S+?)\)', block).group(1)
        return fam, style, weight, url
    urls_per_key = {}
    for subset, block in keep:
        fam, style, weight, url = facts(block)
        urls_per_key.setdefault((fam, style, subset), set()).add(url)
    names = {}
    for subset, block in keep:
        fam, style, weight, url = facts(block)
        slug = re.sub(r'[^a-z0-9]+', '-', fam.lower()).strip('-')
        name = f'{slug}-{style}-{subset}'
        if len(urls_per_key[(fam, style, subset)]) > 1:
            name += f'-{weight}'
        names[url] = name + '.woff2'

    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if old.endswith('.woff2') and old not in names.values():
            os.remove(os.path.join(OUT, old))
    total = 0
    for url, name in sorted(names.items(), key=lambda kv: kv[1]):
        data = get(url)
        if data[:4] != b'wOF2':
            sys.exit(f'{url} is not a woff2 file; stopped before writing fonts.css.')
        with open(os.path.join(OUT, name), 'wb') as fh:
            fh.write(data)
        total += len(data)

    out = ['/* The site\'s fonts, served from jarredmcarter.com. Written by tools/fonts.py,',
           '   so rerun that instead of editing this file. SIL Open Font License 1.1. */', '']
    for subset, block in keep:
        url = facts(block)[3]
        out.append(f'/* {subset} */')
        out.append(block.replace(f'url({url})', f'url({names[url]})'))
    with open(os.path.join(OUT, 'fonts.css'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(out) + '\n')
    print(f'{len(keep)} of {len(blocks)} @font-face rules kept; '
          f'{len(names)} files, {total / 1024:.0f} KB, in assets/fonts/')


if __name__ == '__main__':
    main()
