"""Integration tests: migrating a new product into pm-documentation.

Each test builds a whole product in a sandbox (a temporary copy of the repo
layout) with the real commands a team would run, then checks the result. The
product is "Testo", with its own name, colour (green), icon and banned words,
so anything still borrowed from Sentritec shows up. Test case IDs match
tests/TEST-CASES.md."""
import json
import re
import unittest

from helpers import PYTHON, Sandbox, hub_block, run


class TestNewProductSharedHub(unittest.TestCase):
    """IT-01: a new product, shared hub style, every document type."""

    @classmethod
    def setUpClass(cls):
        cls.sb = Sandbox().__enter__()
        p = cls.p = cls.sb.product()
        cls.sb.guide(p)
        cls.sb.srs(p)
        cls.sb.notifications(p)
        cls.hub = run([PYTHON, cls.sb.tool('hub', 'build_hub.py'), str(p)])
        cls.guide = run([PYTHON, str(p / 'user-guide' / 'build_guides.py')])
        cls.srs = run([PYTHON, 'gen_alarms_srs.py', 'alarms-srs.html'], cwd=p / 'srs')
        cls.notes = run([PYTHON, cls.sb.tool('notifications', 'build_list.py'), str(p)])

    @classmethod
    def tearDownClass(cls):
        cls.sb.__exit__()

    def test_IT01a_every_build_command_succeeds(self):
        for name, r in [('hub', self.hub), ('guide', self.guide), ('srs', self.srs), ('notifications', self.notes)]:
            self.assertEqual(r.returncode, 0, f'{name} failed:\n{r.stdout}\n{r.stderr}')

    def test_IT01b_hub_shows_the_new_product_not_sentritec(self):
        html = (self.p / 'index.html').read_text(encoding='utf-8')
        self.assertIn('Welcome to the Testo Knowledge Hub', html)
        self.assertIn('Emails Testo Hub sends', html)
        self.assertNotIn('#616794', html)
        text = re.sub(r'sentritec(Tocbar|Lightbox|ActiveFr|Rev\w*)', '', html)   # internal message names
        text = text.replace('Message names start with "sentritec"', '')
        self.assertNotIn('sentritec', text.lower(), 'no Sentritec text left in the new hub')

    def test_IT01c_user_guide_uses_the_products_colour(self):
        html = (self.p / 'user-guide' / 'try-it.html').read_text(encoding='utf-8')
        self.assertIn('0E7C66'.lower(), html.lower())
        self.assertNotIn('616794', html)

    def test_IT01d_srs_builds_with_the_products_own_glossary(self):
        html = (self.p / 'srs' / 'alarms-srs.html').read_text(encoding='utf-8')
        terms = re.findall(r'<dt>(.*?)</dt>', html)
        self.assertEqual(terms, ['[ Term ]'], "the product's glossary, not Sentritec's 69 terms")

    def test_IT01e_notification_page_id_and_hub_entry(self):
        page = (self.p / 'notifications' / 'alarms.html').read_text(encoding='utf-8')
        self.assertIn('NT-AL-01', page)
        self.assertIn('The notifications Testo Hub sends from Alarms.', page)
        data = json.loads((self.p / 'notifications' / 'notifications.json').read_text(encoding='utf-8'))
        self.assertEqual(data['notifications'][0]['id'], 'NT-AL-01', 'the new ID is saved')
        block = hub_block((self.p / 'index.html').read_text(encoding='utf-8'), '    const TEMPLATES = [')
        self.assertIn("file: 'notifications/alarms.html'", block, 'the hub lists the page')

    def test_IT01f_rebuilding_the_hub_keeps_the_notification_entries(self):
        before = (self.p / 'index.html').read_bytes()
        r = run([PYTHON, self.sb.tool('hub', 'build_hub.py'), str(self.p)])
        self.assertEqual(r.returncode, 0)
        self.assertEqual(before, (self.p / 'index.html').read_bytes())


class TestNewProductOwnHub(unittest.TestCase):
    """IT-02: a product that keeps its own hub style."""

    def test_IT02_own_hub_is_kept_and_still_receives_notification_entries(self):
        with Sandbox() as sb:
            p = sb.product(hub_style='own')
            own = ('<html><body><h1>Our own hub</h1><script>\n    const TEMPLATES = [\n'
                   '      // --- Notifications\n\n      // --- Others\n    ];\n</script></body></html>')
            (p / 'index.html').write_text(own, encoding='utf-8')
            sb.notifications(p)
            r = run([PYTHON, sb.tool('hub', 'build_hub.py'), str(p)])
            self.assertIn('keeps its own hub style', r.stdout)
            run([PYTHON, sb.tool('notifications', 'build_list.py'), str(p)], check=True)
            html = (p / 'index.html').read_text(encoding='utf-8')
            self.assertIn('<h1>Our own hub</h1>', html, 'the own hub is not replaced')
            self.assertIn("file: 'notifications/alarms.html'", html, 'the list is still updated')


class TestStyleGatesPerProduct(unittest.TestCase):
    """IT-03: each product's own banned words, in guides and SRSs."""

    @classmethod
    def setUpClass(cls):
        cls.sb = Sandbox().__enter__()
        cls.p = cls.sb.product(banned_srs='widget', banned_guide='gizmo')

    @classmethod
    def tearDownClass(cls):
        cls.sb.__exit__()

    def test_IT03a_srs_with_the_products_banned_word_is_not_written(self):
        self.sb.srs(self.p, 'bad', question='The widget opens.')
        r = run([PYTHON, 'gen_bad_srs.py', 'bad-srs.html'], cwd=self.p / 'srs')
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('widget', r.stderr + r.stdout)
        self.assertFalse((self.p / 'srs' / 'bad-srs.html').exists())

    def test_IT03b_srs_with_a_word_only_sentritec_bans_is_written(self):
        self.sb.srs(self.p, 'ok', question='The value stays.')
        r = run([PYTHON, 'gen_ok_srs.py', 'ok-srs.html'], cwd=self.p / 'srs')
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_IT03c_guide_with_the_products_banned_word_is_not_written(self):
        self.sb.guide(self.p, 'bad-guide', body='Open the gizmo.')
        r = run([PYTHON, str(self.p / 'user-guide' / 'build_guides.py'), 'bad-guide'])
        self.assertNotEqual(r.returncode, 0)
        self.assertFalse((self.p / 'user-guide' / 'bad-guide.html').exists())


class TestRevisionHistoryFlow(unittest.TestCase):
    """IT-04: a confirmed SRS logs every change, with a note."""

    def test_IT04_baseline_change_note_and_panel(self):
        with Sandbox() as sb:
            p = sb.product()
            sb.srs(p, 'alarms')
            (p / 'index.html').write_text(
                "<script>const TEMPLATES = [\n  { folder: 'srs', file: 'srs/alarms-srs.html', "
                "version: 'v0.1', sections: [] },\n];</script>", encoding='utf-8')
            gen = ['gen_alarms_srs.py', 'alarms-srs.html']
            srs = p / 'srs'

            r = run([PYTHON, *gen], cwd=srs)
            self.assertNotEqual(r.returncode, 0, 'a confirmed SRS with no log is stopped')
            self.assertIn('--baseline', r.stdout + r.stderr)

            run([PYTHON, *gen, '--baseline'], cwd=srs, check=True)
            self.assertTrue((srs / 'changelog' / 'alarms-srs.json').exists(), 'the log is started')

            g = srs / 'gen_alarms_srs.py'
            g.write_text(g.read_text(encoding='utf-8').replace("PURPOSE = ('", "PURPOSE = ('Changed. ", 1),
                         encoding='utf-8')
            r = run([PYTHON, *gen], cwd=srs)
            self.assertNotEqual(r.returncode, 0, 'a change with no note is stopped')
            self.assertIn('1.1 Purpose', r.stdout + r.stderr)

            r = run([PYTHON, *gen, '--note', '1.1 Purpose: the widget is reworded'], cwd=srs)
            self.assertNotEqual(r.returncode, 0, "a note with the product's banned word is refused")

            run([PYTHON, *gen, '--note', '1.1 Purpose: reworded'], cwd=srs, check=True)
            log = (srs / 'changelog' / 'alarms-srs.json').read_text(encoding='utf-8')
            self.assertIn('reworded', log)
            page = (srs / 'alarms-srs.html').read_text(encoding='utf-8')
            self.assertIn('id="revPanel"', page, 'the page gets its Revision history panel')
            self.assertIn('reworded', page)


if __name__ == '__main__':
    unittest.main()
