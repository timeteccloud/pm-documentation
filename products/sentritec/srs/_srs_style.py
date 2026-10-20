"""
Style gate for the SRS generators.

The writing rules live in three places a human reads — CLAUDE.md, the
template README, and the WRITING FOR READABILITY block. Knowing them has
repeatedly not been enough: banned words get reintroduced while editing
the very sentence that carries them. This makes the rules mechanical, so
a violation cannot reach the HTML.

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

# (rule name, pattern, what to use instead)
RULES = [
    ('banned UI verb', r'\b(picks?|picker|ticks?|chooses?|choosing|reads)\b',
     'clicks / selects / checks / toggles'),
    ('banned word', r'\b(badges?|stamped|withdraw|withdrawn)\b',
     'revoke; name the literal action'),
    ('"set up"', r'\bset up\b', 'sign in'),
    ('decides', r'\bdecid(e|es)\b', 'determines'),
    ('stays', r'\bstays?\b', 'remains'),
    ('metaphor', r'\b(carr(y|ies|ying)|lives? on|sits?|follows?|leads?|leading)\b',
     'the literal action (has, contains, belongs to, shows, applies to)'),
    ('Latinate', r'\b(confers?|immutable|utilis\w+|commence\w*|ascertain\w*)\b',
     'the short common word (grants, cannot be changed, use, start, check)'),
    ('forward reference', r'\bas (described|shown) below\b', 'a link to the FR or BR'),
    ('filler', r'\b(actually|simply|basically|just)\b', 'delete it'),
]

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
    print('\n  The rules are in docs/srs/_template/README.md ("Writing style")',
          file=sys.stderr)
    print('  and the WRITING FOR READABILITY block in gen_srs_template.py.',
          file=sys.stderr)
    print(f'  A deliberate exception takes a trailing  {ALLOW}\n', file=sys.stderr)
    sys.exit(1)
