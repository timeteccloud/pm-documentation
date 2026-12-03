"""
Style gate for the SRS generators.

The writing rules are in toolkit/srs/rules/writing-rules.md; the banned words
are in references/house-style.md, under products/sentritec/srs/_template/. Knowing them has
repeatedly not been enough: banned words get reintroduced while editing
the very sentence that has them. This makes the rules mechanical, so
a violation cannot reach the HTML.

The word list is read from the ```style-gate block in house-style.md, so a
team changes its banned words there, never in this file.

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
import re
import sys

import os

_HERE = os.path.dirname(os.path.abspath(__file__))
# The repo keeps the gate in products/sentritec/srs; the skill zip keeps it in scripts/;
# a working folder may hold the gate with a references/ folder beside it.
_HOUSE_STYLE = [os.path.join(_HERE, '_template', 'references', 'house-style.md'),
                os.path.join(_HERE, '..', 'references', 'house-style.md'),
                os.path.join(_HERE, 'references', 'house-style.md')]


def _load_rules():
    """(rule name, pattern, what to use instead) from house-style.md."""
    for path in _HOUSE_STYLE:
        if os.path.exists(path):
            text = open(path, encoding='utf-8').read()
            m = re.search(r'```style-gate\r?\n(.*?)```', text, re.S)
            if not m:
                sys.exit(f'No ```style-gate block in {path}')
            return [tuple(p.strip() for p in line.split(' :: '))
                    for line in m.group(1).splitlines() if line.strip()]
    sys.exit('house-style.md not found; looked in: ' + ', '.join(_HOUSE_STYLE))


RULES = _load_rules()

ALLOW = '# srs-style: ok'


def check(path: str, start: int, end: int) -> None:
    """Scan lines [start, end) of `path` (1-indexed) and exit on failure."""
    lines = open(path, encoding='utf-8').read().split('\n')
    problems = []
    for n in range(start, min(end, len(lines)) + 1):
        line = lines[n - 1]
        if ALLOW in line:
            continue
        stripped = line.lstrip()
        if stripped.startswith('#'):          # a note to the generator's editor
            continue
        for name, pattern, fix in RULES:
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
    print('\n  The banned words are in references/house-style.md.',
          file=sys.stderr)
    print(f'  A deliberate exception takes a trailing  {ALLOW}\n', file=sys.stderr)
    sys.exit(1)
