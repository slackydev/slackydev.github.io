#!/usr/bin/env python3
"""Reads the declarations and their comments out of Express sources (.xpr).

It goes by the layout that the sources in system/ have: two spaces for each level, the
comment in // lines above a declaration or behind it. build.py makes the reference
pages with it. This prints what it finds, to see what a page should name:

    python3 tools/api.py ../../Express/system/ui/list.xpr
"""
import re, sys

SKIP_SECTIONS = ('(inside)', 'painting', 'input', 'layout', 'what the window calls', 'what twidget wants',
                 'for screen readers', 'popups', 'dragging a panel', 'numbers')
NAME = re.compile(r'\s*(func|constructor|destructor|property|var|const)\s+([\w.]+)')
TYPE = re.compile(r'(\s*)(?:type\s+)?([A-Z]\w*(?:<[^>]*>)?)\s*=\s*(.*)$')

class Decl:
    def __init__(self, kind, name, text, doc, section=''):
        self.kind, self.name, self.text, self.doc, self.section = kind, name, text, doc, section
        self.members, self.writes = [], False
        self.base = ''

def split_comment(line):
    """The code of a line, and the comment behind it"""
    quote = False
    for i, c in enumerate(line):
        if c == "'": quote = not quote
        elif not quote and line.startswith('//', i): return line[:i].rstrip(), line[i + 2:].strip()
    return line.rstrip(), ''

def prose(lines):
    return '\n'.join(lines).strip('\n')

def signature(lines, i):
    """A declaration can go on over lines until its brackets are closed"""
    code, note = split_comment(lines[i])
    while code.count('(') > code.count(')') and i + 1 < len(lines):
        i += 1
        more, note2 = split_comment(lines[i])
        code += ' ' + more.strip()
        note = note or note2
    return code.strip().rstrip(';'), note, i

def merge_property(owner, d):
    m = re.match(r'property\s+(\w+)\s*(?:\((.*)\))?\s*(?::\s*(.+))?$', d.text)
    if not m: return False
    params, result = m.group(2) or '', m.group(3)
    old = next((x for x in owner.members if x.kind == 'property' and x.name == d.name), None)
    if result is None:
        d.writes = True
        # the last parameter is the value
        parts = [p.strip() for p in params.split(';')]
        value = parts[-1].split(':')[-1].strip() if parts[-1] else ''
        index = '; '.join(parts[:-1])
        if ',' in parts[-1] and not index: index = ''
        if old:
            old.writes = True
            old.doc = old.doc or d.doc
            return True
        d.text = 'property %s%s: %s' % (d.name, '[%s]' % index if index else '', value)
    else:
        if old and old.writes and old.text.startswith('property'):
            old.doc = old.doc or d.doc
            return True
        d.text = 'property %s%s: %s' % (d.name, '[%s]' % params if params else '', result)
    owner.members.append(d)
    return True

def parse(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    head, out, comment, block = '', [], [], None
    owner, owner_indent = None, 0
    section, section_skipped = '', False
    override = False
    in_type = False
    has_interface = any(l.strip() == 'interface' for l in lines)
    inside = not has_interface
    i = 0
    while i < len(lines):
        line = lines[i]
        text = line.strip()
        if block is not None:
            if text.endswith('*)'):
                if text[:-2].strip(): block.append(line.rstrip()[:-2])
                trim = min((len(b) - len(b.lstrip()) for b in block if b.strip()), default=0)
                comment = [b[trim:].rstrip() for b in block]
                if not inside or (not head and not out): head = head or prose(comment)
                block = None
            else: block.append(line)
            i += 1; continue
        if text.startswith('(*'):
            rest = text[2:].strip()
            if rest.endswith('*)'): comment = [rest[:-2].strip()]
            else: block = [('  ' + rest)] if rest else []
            i += 1; continue
        if text == 'interface': inside = True; comment = []; i += 1; continue
        if text == 'implementation': break
        if not inside:
            if text.startswith('//') and not head: head = text[2:].strip()
            i += 1; continue
        if not text: comment = []; override = False; i += 1; continue
        indent = len(line) - len(line.lstrip())
        if text.startswith('//'):
            m = re.match(r'// -- (.*?) ?-*$', text)
            if m:
                section = m.group(1).rstrip(' -').split('. ')[0]
                section_skipped = any(section.lower().startswith(s) or s in section.lower() and s[0] == '(' for s in SKIP_SECTIONS)
                comment = []
            else: comment.append(text[2:][1:] if text[2:3] == ' ' else text[2:])
            i += 1; continue
        if text.startswith('@'):
            override = override or text.startswith('@override')
            i += 1; continue
        if owner and indent <= owner_indent: owner = None; section = ''; section_skipped = False
        if text == 'type': in_type = True; i += 1; continue
        if owner and indent == owner_indent + 2:
            m = NAME.match(line)
            hidden = 'private' in text.split()[:1] or not m
            if hidden or section_skipped:
                comment = []; override = False; i += 1; continue
            kind, name = m.groups()
            code, note, i = signature(lines, i)
            if kind in ('var', 'const'): name = code[len(kind):].split(':')[0].strip()
            doc = prose(comment or ([note] if note else []))
            if comment and note: doc += '\n' + note
            d = Decl(kind, name, code, doc, section)
            private = re.match(r'F[A-Z]|_', name)
            if not private and not (override and kind != 'constructor') and kind != 'destructor' and '(inside)' not in doc:
                if kind != 'property' or not merge_property(owner, d): owner.members.append(d)
            comment = []; override = False; i += 1; continue
        if not owner and indent <= 2:
            m = TYPE.match(line)
            if m and (in_type or text.startswith('type ')) and not text.startswith(('func', 'var', 'const')):
                code, note, i = signature(lines, i)
                what = split_comment(m.group(3))[0]
                d = Decl('type', m.group(2), re.sub(r'^type\s+', '', code), prose(comment or ([note] if note else [])))
                k = re.match(r'(class|record|interface)\b(?:\((.*)\))?', what)
                if k:
                    d.kind, d.base = k.group(1), k.group(2) or ''
                    owner, owner_indent = d, indent
                    section, section_skipped = '', False
                out.append(d); comment = []; override = False; i += 1; continue
            m = NAME.match(line)
            if m and indent == 0:
                kind, name = m.groups()
                code, note, i = signature(lines, i)
                if kind != 'func' : name = re.split(r'[:=]', code[len(kind):])[0].strip()
                if not name.startswith('_'):
                    out.append(Decl(kind, name, code, prose(comment or ([note] if note else []))))
                in_type = False
        comment = []; override = False; i += 1
    return head, out

if __name__ == '__main__':
    for path in sys.argv[1:]:
        head, decls = parse(path)
        print('==', path)
        for d in decls:
            print('%s %s%s  -- %s' % (d.kind, d.name, '(' + d.base + ')' if d.base else '', d.doc.split('\n')[0]))
            for m in d.members: print('      %-60s -- %s' % (m.text[:110], m.doc.split('\n')[0]))
