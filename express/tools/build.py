#!/usr/bin/env python3
"""Makes the HTML of the Express documentation out of pages/*.md.

    pip install markdown
    python3 tools/build.py --express ../../Express

The reference is read from the comments in the sources of Express, which is what the folder
is for. A page asks for it with a block

    ```api system/ui/controls.xpr
    Button TButton -LinesFor          names in the order they are shown. -Name leaves out a
    ```                               member of the class before it, +Create puts one in

It stops when a link, an anchor or a name leads nowhere.
"""
import argparse, html, json, os, re, sys
import markdown
import api

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = 'https://github.com/slackydev/Express/blob/main/'

# the menu: a line of stops for each part
LINES = [
    ('start', 'Get started', [
        ('index', 'Overview'), ('getting-started', 'Build and run'), ('executables', 'Make an executable'),
        ('embedding', 'Embed Express'), ('questions', 'Common questions')]),
    ('language', 'The language', [
        ('language', 'The basics'), ('types', 'Arrays, records and sets'), ('functions', 'Functions'),
        ('classes', 'Classes'), ('errors', 'Errors'), ('units', 'Imports and units'), ('threads', 'Threads'),
        ('ffi', 'Libraries'), ('performance', 'Speed'), ('pascal', 'Pascal and Lape')]),
    ('forms', 'Forms', [
        ('forms', 'Your first window'), ('forms-layout', 'Layout and style'), ('forms-controls', 'Controls'),
        ('forms-menus', 'Menus and dialogs'), ('forms-work', 'Work that takes long'),
        ('forms-lists', 'Lists, trees and tables'), ('forms-tabs', 'Tabs, docking and files'),
        ('forms-editor', 'The editor'), ('forms-drawing', 'Drawing and charts'), ('forms-custom', 'Your own controls')]),
    ('api', 'Reference', [
        ('api-builtin', 'Built-in functions'), ('api-arrays', 'Arrays, enums and sets'),
        ('api-collections', 'Lists and dictionaries'), ('api-containers', 'Maps and heaps'),
        ('api-threading', 'Thread classes'), ('api-rtl', 'The units of FPC')]),
    ('api', 'Reference: forms', [
        ('api-forms', 'Files of the toolkit'), ('api-forms-window', 'Windows'), ('api-forms-widget', 'Every control'),
        ('api-forms-controls', 'Basic controls'), ('api-forms-fields', 'Fields'), ('api-forms-menus', 'Menus and dialogs'),
        ('api-forms-lists', 'Lists, trees and tables'), ('api-forms-tabs', 'Tabs and docking'),
        ('api-forms-files', 'Files'), ('api-forms-editor', 'The editor'), ('api-forms-drawing', 'Canvas and images'),
        ('api-forms-charts', 'Charts and rich text'), ('api-forms-work', 'Jobs and programs')]),
]

# -- colours in code -------------------------------------------------------------------

EXPRESS = set('''and array as break case class const constructor continue destructor div do elif else enum except
finally for from func function if implementation import in inherited interface is lambda mod native new nil not of on or out
print private procedure program property protected public raise record ref repeat return self set shl shr specialize
step switch then to try type unit until uses var while with xor True False Result begin end downto'''.split())
DELPHI = {w.lower() for w in EXPRESS} - {'print', 'ref', 'func', 'new', 'step', 'elif', 'on'} | {'override', 'virtual', 'cdecl', 'exit'}

def paint(code, lang):
    if lang in ('text', 'output', ''): return html.escape(code, False)
    if lang == 'bash':
        return re.sub(r'(?m)^(\s*)(#.*)$', r'\1<i class="c">\2</i>', html.escape(code, False))
    out, words = [], (EXPRESS if lang == 'pascal' else DELPHI)
    token = re.compile(r"""(?P<c>\{\$[^}]*\}|//[^\n]*|\(\*.*?\*\)|\{[^}]*\})|(?P<s>'(?:[^'\\]|\\.|'')*'|"[^"\n]*")|(?P<a>(?<=\n)\s*@\w+|^@\w+)"""
                       r"""|(?P<n>\$[0-9A-Fa-f]+\b|\b\d+(?:\.\d+)?(?:e[+-]?\d+)?\b)|(?P<w>[A-Za-z_]\w*)|(?P<x>.)""", re.S)
    for m in token.finditer(code):
        kind, text = m.lastgroup, m.group(0)
        body = html.escape(text, False)
        if kind == 'c': kind = 'd' if text.startswith('{$') else 'c'
        elif kind == 'w':
            known = text in words if lang == 'pascal' else text.lower() in words
            typed = re.match(r'(T|E|P)[A-Z]\w+$|(Int|UInt)(8|16|32|64)?$|(String|Double|Single|Bool|Boolean|Char|Pointer|Exception|Integer)$', text)
            kind = 'k' if known else 't' if typed else None
        elif kind == 'x': kind = None
        out.append('<i class="%s">%s</i>' % (kind, body) if kind else body)
    return ''.join(out)

def code_block(code, lang, extra=''):
    label = {'pascal': 'Express', 'delphi': 'Pascal', 'bash': 'Shell'}.get(lang, '')
    return '<figure class="code%s"%s><pre tabindex="0"><code>%s</code></pre></figure>' % (
        extra, ' data-lang="%s"' % label if label else '', paint(code.rstrip('\n'), lang))

# -- the reference ---------------------------------------------------------------------

def slug(s):
    s = re.sub(r'<[^>]+>', '', s) if s.startswith('<') else s
    return re.sub(r'[\s]+', '-', re.sub(r'[^\w\s-]', '', html.unescape(s).lower()).strip())

def words(doc):
    """A comment as HTML. What is set in from the rest is an example"""
    out, para, code = [], [], []
    def end_para():
        if para: out.append('<p>%s</p>' % re.sub(r'`([^`]+)`', r'<code>\1</code>', html.escape(' '.join(para), False)))
        para.clear()
    def end_code():
        if code:
            text = '\n'.join(code).strip('\n')
            if text: out.append(code_block('\n'.join(l[2:] for l in text.split('\n')), 'pascal'))
        code.clear()
    for line in doc.split('\n'):
        if line.startswith('  ') or (code and not line.strip()):
            end_para(); code.append(line)
        elif not line.strip(): end_para()
        else: end_code(); para.append(line.strip())
    end_para(); end_code()
    return ''.join(out)

def tidy(text):
    text = re.sub(r'\s*=>.*$', '', text)
    text = re.sub(r'^func (T|array)\.(\w+)<T>', r'func \1.\2', text)
    text = re.sub(r'^(class|type) ', '', text)
    return re.sub(r'\s+', ' ', text)

class Reference:
    def __init__(self, express):
        self.express, self.cache, self.problems = express, {}, []

    def block(self, page, path, spec, ids):
        if path not in self.cache: self.cache[path] = api.parse(os.path.join(self.express, path))[1]
        decls = self.cache[path]
        wanted = []
        for w in spec.split():
            if w[0] in '+-' : (wanted[-1][1] if w[0] == '-' else wanted[-1][2]).add(w[1:])
            else: wanted.append((w, set(), set()))
        out, functions = [], []
        def flush():
            if functions: out.append('<dl class="api">%s</dl>' % ''.join(functions))
            functions.clear()
        for name, less, more in wanted:
            found = [d for d in decls if re.sub(r'<.*', '', d.name) == name]
            if not found:
                self.problems.append('%s: %s has no %s' % (page, path, name)); continue
            if found[0].kind in ('class', 'record', 'interface'):
                flush(); out.append(self.type(page, path, found[0], less, more, ids))
            else: functions.append(self.entry(found, ids, ''))
        flush()
        return '\n'.join(out) + '\n'

    def base_of(self, name):
        return next((re.sub(r'<.*', '', d.base) for decls in self.cache.values() for d in decls if d.name == name), '')

    def entry(self, decls, ids, owner):
        """One name with all its forms"""
        d = decls[0]
        name = (owner + '.' if owner else '') + re.sub(r'<.*', '', d.name.split(',')[0])
        anchor = slug(name.replace('.', '-'))
        while anchor in ids: anchor += '-2'
        ids[anchor] = name
        lines = []
        for x in decls:
            note = ''
            if x.kind == 'property' and not x.writes: note = ' <span class="only">read only</span>'
            lines.append('<div><code>%s</code>%s</div>' % (paint(tidy(x.text), 'pascal'), note))
        docs = []
        for x in decls:
            doc = re.sub(r'^\((for|from) [^)]*\)\s*', '', x.doc)
            if re.match(r'-{5,}|={5,}', doc): doc = ''
            if doc and doc not in docs: docs.append(doc)
        return '<dt id="%s">%s</dt><dd>%s</dd>' % (anchor, ''.join(lines), ''.join(words(x) for x in docs))

    def type(self, page, path, d, less, more, ids):
        name = d.name
        anchor = slug(re.sub(r'<.*', '', name))
        ids[anchor] = name
        parent = ''
        if d.base: parent = '<span class="from">%s</span>' % re.sub(r'<.*', '', d.base)
        text = '<h3 id="%s"><code>%s</code>%s</h3>' % (anchor, html.escape(name), parent)
        text += words(d.doc) if not re.match(r'[-=]{5,}', d.doc) else ''
        groups, known = {}, set()
        for m in d.members:
            short = m.name.split(',')[0]
            known.add(short)
            if short in less or (m.name.endswith('_')) or (m.kind == 'constructor' and short not in more): continue
            groups.setdefault((m.kind if m.kind == 'constructor' else '', m.name), []).append(m)
        for w in (less | more) - known: self.problems.append('%s: %s has no %s' % (page, name, w))
        if d.kind == 'record' and not groups:
            text += code_block(self.record_text(path, name), 'pascal')
        elif groups:
            text += '<dl class="api">%s</dl>' % ''.join(self.entry(v, ids, re.sub(r'<.*', '', name)) for v in groups.values())
        return '<section class="type">%s</section>' % text

    def record_text(self, path, name):
        lines = open(os.path.join(self.express, path), encoding='utf-8').read().split('\n')
        i = next(i for i, l in enumerate(lines) if re.match(r'\s*(type )?%s\s*=\s*record' % re.escape(name), l))
        indent = len(lines[i]) - len(lines[i].lstrip())
        out = [lines[i][indent:]]
        while lines[i + 1].strip() and len(lines[i + 1]) - len(lines[i + 1].lstrip()) > indent:
            i += 1; out.append(lines[i][indent:])
        return '\n'.join(out)

# -- pages -----------------------------------------------------------------------------

FENCE = re.compile(r'^```(\w*)([^\n]*)\n(.*?)^```[ \t]*$', re.S | re.M)

def to_html(name, text, reference):
    blocks, ids = [], {}
    def keep(h):
        blocks.append(h)
        return '\n\nBLOCK%dKCOLB\n\n' % (len(blocks) - 1)
    def fence(m):
        lang, info, code = m.groups()
        if lang == 'api': return keep(reference.block(name, info.strip(), code, ids))
        if lang == 'output': return keep('<div class="output"><span>It prints</span>%s</div>' % code_block(code, 'text'))
        return keep(code_block(code, lang))
    text = FENCE.sub(fence, text)
    body = markdown.markdown(text, extensions=['tables', 'sane_lists'])
    def heading(m):
        level, inner = m.groups()
        anchor = slug(re.sub(r'<[^>]+>', '', inner))
        while anchor in ids: anchor += '-2'
        ids[anchor] = inner
        if level == '1': return '<h1>%s</h1>' % inner
        return '<h%s id="%s">%s<a class="here" href="#%s" aria-label="Link to this part">#</a></h%s>' % (level, anchor, inner, anchor, level)
    body = re.sub(r'<h([1-4])>(.*?)</h\1>', heading, body)
    body = body.replace('<table>', '<div class="table"><table>').replace('</table>', '</table></div>')
    body = re.sub(r'<thead>\s*<tr>\s*(<th[^>]*></th>\s*)+</tr>\s*</thead>', '', body)
    body = re.sub(r'<p><img ', '<p class="shot"><img loading="lazy" ', body)
    body = re.sub(r'<p>BLOCK(\d+)KCOLB</p>', lambda m: blocks[int(m.group(1))], body)
    return body, ids

def size_of(path):
    with open(path, 'rb') as f: head = f.read(24)
    return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')

def plain(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def search_items(page, title, body, ids):
    """What the search finds: each part of a page with the start of its text, and each name of the reference"""
    items = []
    parts = re.split(r'<h([23]) id="([^"]+)">', body)
    items.append([title, page, '', plain(re.sub(r'<h1>.*?</h1>', '', parts[0]))[:400], ''])
    for i in range(1, len(parts), 3):
        head, rest = parts[i + 2].split('</h%s>' % parts[i], 1)
        head = re.sub(r'<a class="here".*?</a>|<span class="from">.*?</span>', '', head)
        text = re.sub(r'<dl class="api">.*?</dl>', '', rest, flags=re.S)
        items.append([plain(head), page, parts[i + 1], plain(text)[:600], title])
    for m in re.finditer(r'<dt id="([^"]+)">(.*?)</dt><dd>(.*?)</dd>', body, re.S):
        items.append([ids[m.group(1)], page, m.group(1), plain(re.sub(r'<figure.*?</figure>', '', m.group(3), flags=re.S))[:160], title, 1])
    return items

def menu(current):
    out = []
    for line, title, stops in LINES:
        items = []
        for page, label in stops:
            here = ' aria-current="page"' if page == current else ''
            items.append('<li><a href="%s.html"%s>%s</a></li>' % (page, here, label))
        out.append('<div class="line %s"><h2>%s</h2><ul>%s</ul></div>' % (line, title, ''.join(items)))
    return ''.join(out)

def main():
    a = argparse.ArgumentParser()
    a.add_argument('--express', required=True, help='the folder of the Express repository')
    args = a.parse_args()
    reference = Reference(args.express)
    template = open(os.path.join(HERE, 'tools', 'page.html'), encoding='utf-8').read()
    order = [(line, title, page, label) for line, title, stops in LINES for page, label in stops]
    problems = reference.problems

    listed = {page for _, _, page, _ in order}
    for f in sorted(os.listdir(os.path.join(HERE, 'pages'))):
        if f.endswith('.md') and f[:-3] not in listed: problems.append('%s is not in the menu' % f)

    pages, types = {}, {}
    for line, part, page, label in order:
        text = open(os.path.join(HERE, 'pages', page + '.md'), encoding='utf-8').read()
        body, ids = to_html(page, text, reference)
        pages[page] = (body, ids)
        for t in re.findall(r'<section class="type"><h3 id="([^"]+)"', body): types.setdefault(t, page)

    index = []
    for i, (line, part, page, label) in enumerate(order):
        body, ids = pages[page]
        def parent(m):
            # the nearest one that has a place in the reference
            name = m.group(1)
            while name and slug(name) not in types: name = reference.base_of(name)
            return '<span class="from">has all of <a href="%s.html#%s">%s</a></span>' % (types[slug(name)], slug(name), name) if name else ''
        body = re.sub(r'<span class="from">(\w+)</span>', parent, body)
        for target in re.findall(r'href="([^"]+)"', body):
            if re.match(r'https?:', target): continue
            file, _, anchor = target.partition('#')
            goal = file[:-5] if file else page
            if goal not in pages: problems.append('%s: link to %s' % (page, target))
            elif anchor and anchor not in pages[goal][1]: problems.append('%s: no anchor %s' % (page, target))
        def image(m):
            path = os.path.join(HERE, m.group(1))
            if not os.path.exists(path):
                problems.append('%s: no picture %s' % (page, m.group(1))); return m.group(0)
            w, h = size_of(path)
            return 'src="%s" width="%d" height="%d"' % (m.group(1), w // 2, h // 2)
        body = re.sub(r'src="([^"]+)"', image, body)

        title = plain(re.search(r'<h1>(.*?)</h1>', body).group(1))
        first = re.search(r'<p>(.*?)</p>', body, re.S)
        description = plain(first.group(1))[:180] if first else title
        toc = re.findall(r'<h([23]) id="([^"]+)">(.*?)(?:<a class="here"|<span class="from"|</h)', body)
        toc = [t for t in toc if t[0] == '2' or page.startswith('api-')]
        contents = ''.join('<li class="l%s"><a href="#%s">%s</a></li>' % (l, i_, re.sub(r'</?a[^>]*>', '', t)) for l, i_, t in toc)
        contents = '<h2>On this page</h2><ul>%s</ul>' % contents if len(toc) > 1 else ''
        ways = ''
        if i > 0: ways += '<a class="prev" href="%s.html"><span>Previous</span>%s</a>' % (order[i - 1][2], order[i - 1][3])
        if i + 1 < len(order): ways += '<a class="next" href="%s.html"><span>Next</span>%s</a>' % (order[i + 1][2], order[i + 1][3])
        index += search_items(page, title, body, ids)
        for key, value in {'TITLE': html.escape('Express documentation' if page == 'index' else title + ' · Express'),
                           'DESCRIPTION': html.escape(description), 'LINE': line, 'PART': part, 'MENU': menu(page),
                           'BODY': body, 'CONTENTS': contents, 'WAYS': ways}.items():
            text = (text if key != 'TITLE' else template).replace('{{%s}}' % key, value)
        with open(os.path.join(HERE, page + '.html'), 'w', encoding='utf-8') as f: f.write(text)

    with open(os.path.join(HERE, 'assets', 'search.json'), 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, separators=(',', ':'))
    for p in problems: print(p)
    print('%d pages, %d things to find, %d problems' % (len(order), len(index), len(problems)))
    return bool(problems)

if __name__ == '__main__': sys.exit(main())
