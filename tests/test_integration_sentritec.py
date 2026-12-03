"""Integration tests: Sentritec on the shared toolkit, the repo's integrity,
the SRS skill zip, and the hub and SRS pages in a browser.

The Sentritec tests copy toolkit/ and products/sentritec/ into a sandbox and
rebuild there, so the real repo is never changed. Test case IDs match
tests/TEST-CASES.md."""
import py_compile
import re
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

from helpers import PYTHON, REPO, SENTRITEC, Sandbox, chrome, chrome_eval, normal, run

SRS_PAGES = {   # generator: page
    'gen_sites_srs.py': 'org-admin-sites-srs.html',
    'gen_doors_access_levels_srs.py': 'org-admin-doors-access-levels-srs.html',
    'gen_schedules_srs.py': 'org-admin-schedules-srs.html',
    'gen_roll_call_srs.py': 'org-admin-roll-call-srs.html',
    'gen_users_srs.py': 'org-admin-users-srs.html',
    'gen_dashboard_srs.py': 'org-admin-dashboard-srs.html',
    'gen_admins_roles_srs.py': 'org-admin-admins-roles-srs.html',
    'gen_access_structure.py': 'access-control-structure.html',
}
# A built page's "Last updated" comes from git history, which a sandbox does not
# have; the line is left out when comparing.
UPDATED = re.compile(r'<p class="(updated|summary)">Last updated [^<]*</p>')


class TestSentritecRebuildsUnchanged(unittest.TestCase):
    """IT-05 to IT-08: every Sentritec document rebuilds exactly as committed."""

    @classmethod
    def setUpClass(cls):
        cls.sb = Sandbox(with_sentritec=True).__enter__()
        cls.p = cls.sb.root / 'products' / 'sentritec'

    @classmethod
    def tearDownClass(cls):
        cls.sb.__exit__()

    def test_IT05_every_srs_rebuilds_unchanged(self):
        for gen, page in SRS_PAGES.items():
            with self.subTest(srs=page):
                r = run([PYTHON, gen, page, '--inline'], cwd=self.p / 'srs')
                self.assertEqual(r.returncode, 0, f'{gen} failed:\n{r.stdout[-800:]}\n{r.stderr[-800:]}')
                built = normal((self.p / 'srs' / page).read_text(encoding='utf-8'))
                committed = normal((SENTRITEC / 'srs' / page).read_text(encoding='utf-8'))
                self.assertEqual(built, committed, f'{page} changed when rebuilt')

    def test_IT06_every_user_guide_rebuilds_unchanged(self):
        r = run([PYTHON, str(self.p / 'user-guide' / 'build_guides.py')])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        for page in sorted((SENTRITEC / 'user-guide').glob('*.html')):
            with self.subTest(guide=page.name):
                built = UPDATED.sub('', normal((self.p / 'user-guide' / page.name).read_text(encoding='utf-8')))
                self.assertEqual(built, UPDATED.sub('', normal(page.read_text(encoding='utf-8'))))

    def test_IT07_notification_pages_and_hub_rebuild_unchanged(self):
        run([PYTHON, self.sb.tool('notifications', 'build_list.py'), str(self.p)], check=True)
        run([PYTHON, self.sb.tool('hub', 'build_hub.py'), str(self.p)], check=True)
        self.assertEqual(normal((self.p / 'index.html').read_text(encoding='utf-8')),
                         normal((SENTRITEC / 'index.html').read_text(encoding='utf-8')), 'the hub changed')
        for page in sorted((SENTRITEC / 'notifications').glob('*.html')):
            with self.subTest(page=page.name):
                built = UPDATED.sub('', normal((self.p / 'notifications' / page.name).read_text(encoding='utf-8')))
                self.assertEqual(built, UPDATED.sub('', normal(page.read_text(encoding='utf-8'))))

    def test_IT08_a_confirmed_srs_is_still_guarded(self):
        g = self.p / 'srs' / 'gen_users_srs.py'
        original = g.read_text(encoding='utf-8')
        try:
            g.write_text(original.replace("PURPOSE = ('This document specifies",
                                          "PURPOSE = ('This document now specifies", 1), encoding='utf-8')
            r = run([PYTHON, g.name, 'org-admin-users-srs.html', '--inline'], cwd=g.parent)
            self.assertNotEqual(r.returncode, 0, 'an unlogged change to a confirmed SRS is stopped')
            self.assertIn('1.1 Purpose', r.stdout + r.stderr)
            r = run([PYTHON, g.name, 'org-admin-users-srs.html', '--inline', '--note', 'simply reworded'],
                    cwd=g.parent)
            self.assertNotEqual(r.returncode, 0, "a note with Sentritec's banned word is refused")
        finally:
            g.write_text(original, encoding='utf-8')


class TestRepoIntegrity(unittest.TestCase):
    """IT-09 to IT-12: the real repo, read only."""

    def test_IT09_every_python_file_compiles(self):
        for f in REPO.rglob('*.py'):
            if '.git' in f.parts or '__pycache__' in f.parts:
                continue
            with self.subTest(file=str(f.relative_to(REPO))):
                py_compile.compile(str(f), doraise=True, cfile=str(Path(tempfile.mkdtemp()) / 'x.pyc'))

    def test_IT10_every_document_the_hub_lists_exists(self):
        hub = (SENTRITEC / 'index.html').read_text(encoding='utf-8')
        start = hub.index('const TEMPLATES = [')
        block = hub[start:hub.index('\n    ];', start)]
        live = [l for l in block.splitlines() if not l.strip().startswith('//')]
        files = re.findall(r"\bfile:\s*'([^']+)'", '\n'.join(live))
        self.assertGreater(len(files), 40)
        missing = [f for f in files if not (SENTRITEC / f).exists()]
        self.assertEqual(missing, [])

    def test_IT11_no_broken_links_or_images_in_built_pages(self):
        broken = []
        pages = list((SENTRITEC / 'user-guide').glob('*.html')) + list((SENTRITEC / 'notifications').glob('*.html'))
        pages.append(SENTRITEC / 'others' / 'links.html')
        for page in pages:
            for ref in re.findall(r'(?:src|href)="([^"#:?]+)"', page.read_text(encoding='utf-8')):
                if ref.startswith(('http', 'data', 'mailto')) or ref.endswith('/'):
                    continue
                if not (page.parent / ref).exists():
                    broken.append(f'{page.name}: {ref}')
        self.assertEqual(broken, [])

    def test_IT12_every_path_named_in_the_instructions_exists(self):
        docs = list((REPO / '.claude').rglob('*.md')) + [
            REPO / 'CLAUDE.md', REPO / 'README.md', REPO / 'toolkit' / 'README.md',
            SENTRITEC / 'CLAUDE.md', SENTRITEC / 'README.md', SENTRITEC / 'srs' / '_template' / 'README.md']
        missing = []
        for d in docs:
            for p in re.findall(r'`((?:toolkit|products|\.claude|\.github)/[^`\s]+)`', d.read_text(encoding='utf-8')):
                p = p.rstrip('/.,')
                if '<' not in p and '*' not in p and not (REPO / p).exists():
                    missing.append(f'{d.relative_to(REPO)}: {p}')
        self.assertEqual(missing, [])


class TestSrsSkillZip(unittest.TestCase):
    """IT-13: the SRS skill zip works on its own, for another Claude account."""

    def test_IT13_zip_builds_and_its_generator_runs_standalone(self):
        with Sandbox(with_sentritec=True) as sb:
            tpl = sb.root / 'products' / 'sentritec' / 'srs' / '_template'
            run([PYTHON, 'build_skill_zip.py'], cwd=tpl, check=True)
            work = Path(tempfile.mkdtemp())
            try:
                zipfile.ZipFile(tpl / 'writing-srs-skill.zip').extractall(work)
                skill = work / 'writing-srs'
                # The setup steps in the zip's SKILL.md:
                for f in (skill / 'scripts').glob('*.py'):
                    shutil.copy(f, work)
                (work / 'gen_srs_template.py').rename(work / 'gen_test_srs.py')
                shutil.copytree(skill / 'references', work / 'references')
                r = run([PYTHON, 'gen_test_srs.py', 'test-srs.html'], cwd=work)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertTrue((work / 'test-srs.html').exists())
            finally:
                shutil.rmtree(work, ignore_errors=True)


@unittest.skipUnless(chrome(), 'Chrome is not installed')
class TestInTheBrowser(unittest.TestCase):
    """IT-14 to IT-16: the hub and SRS pages in headless Chrome, no script errors."""

    @classmethod
    def setUpClass(cls):
        cls.sb = Sandbox(with_sentritec=True).__enter__()
        cls.p = cls.sb.root / 'products' / 'sentritec'

    @classmethod
    def tearDownClass(cls):
        cls.sb.__exit__()

    def test_IT14_hub_opens_each_kind_of_document(self):
        js = ("setTimeout(function(){var r=[];DOC_TYPES.forEach(function(d){"
              "var i=TEMPLATES.findIndex(function(t){return folderOf(t)===d.id&&!t.deprecated});"
              "if(i>=0){select(i);r.push(d.id+(document.querySelector('.template-link.active')?':ok':':NOACTIVE'))}});"
              "document.title='errors='+window.__errs.length+' '+r.join(',')},800)")
        for query in ('', '?reader#notifications%2Fusers.html'):
            with self.subTest(view=query or 'hub'):
                out = chrome_eval(self.p / 'index.html', js, query=query)
                self.assertTrue(out.startswith('errors=0'), out)
                self.assertNotIn('NOACTIVE', out)
                for kind in ('user-guide', 'srs', 'mailers', 'notifications', 'others'):
                    self.assertIn(kind + ':ok', out)

    def test_IT15_glossary_opens_and_searches(self):
        js = ("window.addEventListener('load',function(){setTimeout(function(){"
              "document.getElementById('glossBtn').click();var q=document.getElementById('glossQ');"
              "q.value='roll call';q.dispatchEvent(new Event('input',{bubbles:true}));"
              "var n=[].filter.call(document.querySelectorAll('#glossList dt'),function(d){"
              "return d.getBoundingClientRect().width>0}).length;"
              "document.title='errors='+window.__errs.length+' hits='+n},1200)})")
        for page in ('org-admin-sites-srs.html', 'org-admin-users-srs.html'):
            with self.subTest(srs=page):
                out = chrome_eval(self.p / 'srs' / page, js)
                self.assertEqual(out, 'errors=0 hits=5', out)

    def test_IT16_revision_history_on_confirmed_srs_only(self):
        js = ("window.addEventListener('load',function(){setTimeout(function(){"
              "var b=document.getElementById('revBtn');document.title='errors='+window.__errs.length+"
              "' rev='+(b?'yes':'no')+' marks='+document.querySelectorAll('mark').length},1200)})")
        self.assertRegex(chrome_eval(self.p / 'srs' / 'org-admin-users-srs.html', js), r'^errors=0 rev=yes marks=[1-9]')
        self.assertEqual(chrome_eval(self.p / 'srs' / 'org-admin-sites-srs.html', js), 'errors=0 rev=no marks=0')


if __name__ == '__main__':
    unittest.main()
