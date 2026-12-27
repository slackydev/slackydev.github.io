#!/usr/bin/env python3
"""Runs the examples of pages/*.md with a built Express, and compares what they print.

    python3 tools/check.py --express ../../Express/main64            checks
    python3 tools/check.py --express ../../Express/main64 --update   writes what they print, and the pictures
    ... page-name another-name                                       only these pages

The first line of a code block says what to do with it:

    ```pascal run             runs it. A ```output block behind it is what it has to print
    ```pascal run fails       the same, for one that is meant to end with an error
    ```pascal file=name.xpr   writes it to a file, for the later blocks of the page
    ```pascal shot=name       runs it with its window painted into img/name.png instead of opened
    ```pascal                 is not run
"""
import argparse, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOCK = re.compile(r'^```(\w+)([^\n]*)\n(.*?)^```[ \t]*\n(?:\n?```output\n(.*?)^```[ \t]*\n)?', re.S | re.M)

def run(exe, code, folder, name):
    path = os.path.join(folder, name)
    with open(path, 'w') as f: f.write(code)
    try:
        r = subprocess.run([exe, '-q', name], cwd=folder, capture_output=True, text=True, timeout=60)
        # hints and warnings come on stderr
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return 1, 'timeout\n', ''

def check(page, exe, update):
    path = os.path.join(HERE, 'pages', page)
    text = open(path).read()
    problems, count = [], 0
    with tempfile.TemporaryDirectory() as folder:
        def one(m):
            nonlocal count
            lang, info, code, want = m.groups()
            words = info.split()
            line = text.count('\n', 0, m.start()) + 1
            for w in words:
                if w.startswith('file='):
                    with open(os.path.join(folder, w[5:]), 'w') as f: f.write(code)
                    return m.group(0)
            shot = next((w[5:] for w in words if w.startswith('shot=')), None)
            if lang != 'pascal' or not (shot or 'run' in words): return m.group(0)
            count += 1
            if shot:
                image = os.path.join(folder, shot + '.png')
                code2, n = re.subn(r'^(\w+)\.Run\(\)', lambda k: "%s.Render(2).Save('%s')" % (k.group(1), image), code, flags=re.M)
                if n != 1: problems.append('%s:%d: a shot needs one win.Run()' % (page, line))
                status, out, err = run(exe, code2, folder, 'example.xpr')
                if status or not os.path.exists(image):
                    problems.append('%s:%d: no picture\n%s%s' % (page, line, out, err))
                elif update:
                    os.replace(image, os.path.join(HERE, 'img', shot + '.png'))
                return m.group(0)
            status, out, err = run(exe, code, folder, 'example.xpr')
            if bool(status) != ('fails' in words):
                problems.append('%s:%d: ended with %d\n%s%s' % (page, line, status, out, err))
            if out.strip() == (want or '').strip(): return m.group(0)
            if update:
                return '```%s%s\n%s```\n\n```output\n%s\n```\n' % (lang, info, code, out.strip('\n'))
            problems.append('%s:%d: prints something else\n%s' % (page, line, out))
            return m.group(0)
        new = BLOCK.sub(one, text)
    if update and new != text: open(path, 'w').write(new)
    return page, count, problems

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--express', required=True)
    p.add_argument('--update', action='store_true')
    p.add_argument('pages', nargs='*')
    a = p.parse_args()
    exe = os.path.abspath(a.express)
    pages = [x + '.md' for x in a.pages] or sorted(x for x in os.listdir(os.path.join(HERE, 'pages')) if x.endswith('.md'))
    total = bad = 0
    with ThreadPoolExecutor(4) as pool:
        for page, count, problems in pool.map(lambda x: check(x, exe, a.update), pages):
            total += count; bad += len(problems)
            for x in problems: print(x + '\n')
    print('%d examples, %d problems' % (total, bad))
    sys.exit(bad > 0)

main()
