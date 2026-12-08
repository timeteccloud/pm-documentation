"""
Style gate for the SRS generators, shared by every product.

The writing rules are in .claude/skills/write-srs/references/writing-rules.md;
the banned words are in the product's house style (house-style/srs.md).
Knowing them has repeatedly not been enough: banned words get reintroduced
while editing the very sentence that has them. This makes the rules
mechanical, so a violation cannot reach the HTML.

The word list is read from the ```style-gate block in the house style, so a
team changes its banned words there, never in this file. The house style is
found from the generator being checked, so each product's generators use that
product's banned words.

Every generator calls check() just before it writes. A violation prints
the rule, the line and the offending text, and the generator exits
non-zero WITHOUT writing the page.

Only the DOCUMENT CONTENT block is scanned: the page shell below the
PAGE marker is code, and `#` comment lines are instructions to whoever
edits the generator, not document prose.

To allow a word deliberately, add `# srs-style: ok` at the end of its
line. Use it for a genuine different sense — "is not decided" meaning an
open question, not "X decides Y".
"""
import os
import re
import sys

ALLOW = '# srs-style: ok'


def house_style_paths(base):
    """Where the house style may be, seen from a generator's folder `base`:
    a product's srs/ folder (house-style/srs.md beside it), or, outside this
    repo, the skill zip's scripts/ folder (references/ beside it) or a folder
    the references/ were copied into."""
    return [os.path.join(base, '..', 'house-style', 'srs.md'),
            os.path.join(base, '..', 'references', 'house-style.md'),
            os.path.join(base, 'references', 'house-style.md')]


def load_rules(base):
    """(rule name, pattern, what to use instead) from the house style
    found from folder `base`."""
    paths = house_style_paths(base)
    for path in paths:
        if os.path.exists(path):
            with open(path, encoding='utf-8') as f:
                text = f.read()
            m = re.search(r'```style-gate\r?\n(.*?)```', text, re.S)
            if not m:
                sys.exit(f'No ```style-gate block in {path}')
            return [tuple(p.strip() for p in line.split(' :: '))
                    for line in m.group(1).splitlines() if line.strip()]
    sys.exit('The house style was not found; looked in: ' + ', '.join(paths))


def check(path: str, start: int, end: int) -> None:
    """Scan lines [start, end) of `path` (1-indexed) and exit on failure."""
    rules = load_rules(os.path.dirname(os.path.abspath(path)))
    with open(path, encoding='utf-8') as f:
        lines = f.read().split('\n')
    problems = []
    for n in range(start, min(end, len(lines)) + 1):
        line = lines[n - 1]
        if ALLOW in line:
            continue
        stripped = line.lstrip()
        if stripped.startswith('#'):          # a note to the generator's editor
            continue
        for name, pattern, fix in rules:
            m = re.search(pattern, line, re.I)
            if m:
                problems.append((n, name, m.group(0), fix, stripped[:96]))

    if not problems:
        return

    print(f'\nSTYLE ERRORS ({len(problems)}) — the page was NOT written.\n',
          file=sys.stderr)
    for n, name, word, fix, text in problems:
        print(f'  {n:>4}  {name}: "{word}"  ->  {fix}', file=sys.stderr)
        print(f'        {text}', file=sys.stderr)
    print('\n  The banned words are in the house style (house-style/srs.md).',
          file=sys.stderr)
    print(f'  A deliberate exception takes a trailing  {ALLOW}\n', file=sys.stderr)
    sys.exit(1)
