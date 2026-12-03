"""
Helpers shared by the tests.

Every test that writes a file works in a sandbox: a temporary folder laid out
like pm-documentation (toolkit/ and products/), so the real repo is never
changed. The tools find the toolkit by walking up from the product folder, so
a sandbox behaves exactly like the real repo.
"""
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
TOOLKIT = REPO / 'toolkit'
SENTRITEC = REPO / 'products' / 'sentritec'
PYTHON = sys.executable
CHROME_CANDIDATES = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
]


def chrome():
    """Path to Chrome, or None (the browser tests are then skipped)."""
    return next((c for c in CHROME_CANDIDATES if os.path.exists(c)), None)


def toolkit_import(subdir, name):
    """Import a toolkit module (fresh each time) from toolkit/<subdir>/."""
    for p in (str(TOOLKIT), str(TOOLKIT / subdir)):
        if p not in sys.path:
            sys.path.insert(0, p)
    if name in sys.modules:
        del sys.modules[name]
    return importlib.import_module(name)


def run(args, cwd=None, check=False):
    """Run a command; returns the CompletedProcess (stdout and stderr as text)."""
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    p = subprocess.run(args, cwd=cwd, capture_output=True, text=True,
                       encoding='utf-8', errors='replace', env=env)
    if check and p.returncode != 0:
        raise AssertionError(f'{args} failed ({p.returncode}):\n{p.stdout}\n{p.stderr}')
    return p


def normal(text):
    """Text with Windows line endings made plain, for comparing pages."""
    return text.replace('\r\n', '\n')


class Sandbox:
    """A temporary pm-documentation: toolkit/ copied in, products/ empty.

        with Sandbox() as sb:
            p = sb.product('testo')
    """

    def __init__(self, with_sentritec=False):
        self.with_sentritec = with_sentritec

    def __enter__(self):
        self.root = Path(tempfile.mkdtemp(prefix='pmdoc-test-'))
        shutil.copytree(TOOLKIT, self.root / 'toolkit',
                        ignore=shutil.ignore_patterns('__pycache__'))
        (self.root / 'products').mkdir()
        if self.with_sentritec:
            shutil.copytree(SENTRITEC, self.root / 'products' / 'sentritec',
                            ignore=shutil.ignore_patterns('__pycache__', '.capture.lock'))
        return self

    def __exit__(self, *exc):
        shutil.rmtree(self.root, ignore_errors=True)

    def product(self, name='testo', full_name='Testo Hub', brand='#0E7C66',
                hub_style='shared', short_name='Testo', banned_srs='widget',
                banned_guide='gizmo'):
        """A minimal product, set up the way the README's "Add a product" says."""
        d = self.root / 'products' / name
        (d / 'user-guide' / 'src').mkdir(parents=True)
        (d / 'user-guide' / 'shots').mkdir()
        (d / 'srs' / '_template' / 'references').mkdir(parents=True)
        (d / 'notifications').mkdir()
        (d / '_assets' / 'brand').mkdir(parents=True)
        (d / 'product.yml').write_text(f'''name: {full_name}
owner: Test Owner

sources:
  prototype: ../SentriTec

user_guide_sections:
  - Getting started
  - Managing people

theme:
  brand: "{brand}"

hub:
  style: {hub_style}
  name: {short_name}
  logo: _assets/brand/icon.svg
''', encoding='utf-8')
        (d / '_assets' / 'brand' / 'icon.svg').write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            f'<rect width="24" height="24" rx="6" fill="{brand}"/></svg>', encoding='utf-8')
        # The house styles: Sentritec's values, with this product's own banned words.
        guide_hs = (SENTRITEC / 'house-style.md').read_text(encoding='utf-8')
        guide_hs = re.sub(r'```style-gate\n.*?```',
                          lambda m: f'```style-gate\ntest word :: \\b{banned_guide}\\b :: control\n```',
                          guide_hs, flags=re.S)
        (d / 'house-style.md').write_text(guide_hs, encoding='utf-8')
        srs_hs = (SENTRITEC / 'srs' / '_template' / 'references' / 'house-style.md').read_text(encoding='utf-8')
        srs_hs = re.sub(r'```style-gate\n.*?```',
                        lambda m: f'```style-gate\ntest word :: \\b{banned_srs}\\b :: control\n```',
                        srs_hs, flags=re.S)
        (d / 'srs' / '_template' / 'references' / 'house-style.md').write_text(srs_hs, encoding='utf-8')
        # The two user guide wrappers, copied unchanged.
        for f in ('build_guides.py', 'capture_guide_ui.py'):
            shutil.copy(SENTRITEC / 'user-guide' / f, d / 'user-guide' / f)
        # The glossary, started from the toolkit's starter.
        shutil.copy(self.root / 'toolkit' / 'srs' / '_glossary_starter.py', d / 'srs' / '_glossary.py')
        return d

    def guide(self, product_dir, slug='try-it', body='This guide checks the builder.'):
        (product_dir / 'user-guide' / 'src' / f'{slug}.md').write_text(f'''---
title: Try the test product
portal: User Admin Portal
section: Getting started
order: 1
summary: A short guide.
---

{body}

## Open the dashboard

1. Open the portal in your web browser.
   *The **Dashboard** opens.*
''', encoding='utf-8')

    def srs(self, product_dir, name='alarms', question=None):
        """An SRS generator copied from the template, the way a writer starts one."""
        src = (SENTRITEC / 'srs' / '_template' / 'gen_srs_template.py').read_text(encoding='utf-8')
        if question:
            src = src.replace("MODULE_QUESTION = '", f"MODULE_QUESTION = '{question} ", 1)
        gen = product_dir / 'srs' / f'gen_{name}_srs.py'
        gen.write_text(src, encoding='utf-8')
        return gen

    def notifications(self, product_dir, items=None, modules=None):
        data = {'modules': modules or {'Alarms': 'AL'},
                'notifications': items or [
                    {'module': 'Alarms', 'event': 'A door is forced open.',
                     'recipient': 'Every admin', 'channels': ['Email'], 'status': 'Specified'}]}
        (product_dir / 'notifications' / 'notifications.json').write_text(json.dumps(data, indent=2),
                                                                          encoding='utf-8')

    def tool(self, *parts):
        return str(self.root / 'toolkit' / Path(*parts))


def hub_block(html, start):
    """The text of a hub block such as '    const TEMPLATES = [' up to its '];'."""
    html = normal(html)
    i = html.index(start)
    return html[i:html.index('\n    ];', i) + len('\n    ];')]


def chrome_eval(page, script, wait_ms=5000, query=''):
    """Open `page` in headless Chrome with `script` added, and return what the
    script puts in document.title. `script` runs on load, after a delay."""
    page = Path(page)
    probe = ("<script>window.__errs=[];window.addEventListener('error',"
             "function(e){window.__errs.push(e.message)});</script>")
    s = page.read_text(encoding='utf-8')
    tmp = page.with_name('_test_' + page.name)
    tmp.write_text(s.replace('<head>', '<head>' + probe, 1)
                    .replace('</body>', f'<script>{script}</script></body>', 1), encoding='utf-8')
    try:
        p = run([chrome(), '--headless=new', '--disable-gpu', '--allow-file-access-from-files',
                 f'--virtual-time-budget={wait_ms}', '--dump-dom', tmp.as_uri() + query])
    finally:
        tmp.unlink(missing_ok=True)
    m = re.search(r'<title>(.*?)</title>', p.stdout, re.S)
    return m.group(1) if m else ''
