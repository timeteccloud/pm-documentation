#!/usr/bin/env python3
"""Inject the assistant widget into the docs pages that have no generator.

The four SRS documents get the widget from their own generators (which import
ASSISTANT from assistant_widget.py). This script also refreshes existing SRS
widgets without rebuilding their content, and covers the other pages:

  - docs/index.html              the knowledge-base hub shell
  - docs/others/*.html           standalone reference pages
  - docs/pages/*.html            standalone pages

Run it from anywhere:

    python docs/assistant/inject_assistant.py

It is idempotent — an existing widget is replaced with the current one, so
re-run it after editing assistant_widget.py.

Mailers are deliberately excluded: they are email deliverables, and email
clients strip <script>, so injecting the widget would only corrupt them. They
are still reachable through the hub shell's own bubble when previewed there.
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from assistant_widget import ASSISTANT  # noqa: E402

# The widget is authored against the SRS shell's custom properties. The hub and
# the standalone pages use their own names, so define the ones it needs.
SHIM = '''
<style>
/* Variable shim — the assistant widget is authored against the SRS shell's
   custom properties; map them onto whatever this page already defines. */
:root{
  --chrome:#454B6B; --chrome-soft:#8389B5;
  --ink:#191919; --ink-soft:#3E3E3C; --muted:#6E6B66;
  --rule:#E3E0D9; --rule-strong:#CFCBC2;
  --surface:#FFFFFF; --surface-sunk:#F5F4F1;
}
/* The hub's layout is a full-viewport grid, so body margin won't move it —
   shrink the grid itself when the assistant docks to the right rail. */
body.ai-docked .layout{width:calc(100vw - var(--ai-rail,440px))}
</style>
'''

TARGETS = [
    'index.html',
    os.path.join('others', 'device_login_fallback.html'),
    os.path.join('others', 'empty-states.html'),
    os.path.join('others', 'links.html'),
    os.path.join('pages', 'password-verified.html'),
]

# Refresh only existing SRS widgets; their generators remain the content source.
for directory, _, filenames in os.walk(os.path.join(DOCS, 'srs')):
    for filename in sorted(filenames):
        if filename.endswith('.html'):
            path = os.path.join(directory, filename)
            with io.open(path, encoding='utf-8') as source:
                if '<button class="ai-fab"' in source.read():
                    TARGETS.append(os.path.relpath(path, DOCS))

MARKER = '<button class="ai-fab"'
# The greeting bubble sits just before the button, so a re-run must start the
# replacement there or it would leave the old greeting behind.
GREET = '<div class="ai-greet"'


def inject(path):
    s = io.open(path, encoding='utf-8').read()
    if '</body>' not in s:
        return 'no </body>'
    # Only the last </body> closes the document.
    end = s.rindex('</body>')
    if MARKER in s:
        # Replace the existing widget rather than stacking a second copy.
        start = s.index(MARKER)
        g = s.rfind(GREET, 0, start)
        if g != -1:
            start = g
        # Keep the shim already in place; swap only the widget body.
        s = s[:start] + ASSISTANT.lstrip('\n') + s[end:]
        verb = 'updated'
    else:
        s = s[:end] + SHIM + ASSISTANT + s[end:]
        verb = 'injected'
    io.open(path, 'w', encoding='utf-8').write(s)
    return verb


if __name__ == '__main__':
    for rel in TARGETS:
        path = os.path.join(DOCS, rel)
        if not os.path.exists(path):
            print('  skipped (missing):', rel)
            continue
        print('  %-10s %s' % (inject(path), rel))
