"""Unit tests: the user guide builder, the SRS tools (diagram engine, style
gate, Last Updated, revision history) and the screenshot engine. Test case IDs
match tests/TEST-CASES.md."""
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

from helpers import SENTRITEC, Sandbox, toolkit_import


class TestUserGuideBuilder(unittest.TestCase):
    """UT-19 to UT-24: toolkit/user-guide/build_guides.py."""

    def setUp(self):
        self.sb = Sandbox().__enter__()
        self.p = self.sb.product()
        self.bg = toolkit_import('user-guide', 'build_guides')
        self.bg.configure(self.p / 'user-guide')

    def tearDown(self):
        self.sb.__exit__()

    def test_UT19_theme_tints_come_from_the_brand_colour(self):
        self.assertEqual(self.bg.tint('#000000', 0.5), '#808080')
        self.assertEqual(self.bg.tint('#0E7C66', 0), '#0e7c66')
        css = self.bg.apply_theme('--brand:#111111;--brand-soft:#222222;', {'brand': '#0E7C66'})
        self.assertIn('--brand:#0E7C66;', css)
        self.assertNotIn('#222222', css, 'the soft tint is worked out from the brand colour')

    def test_UT20_sections_come_from_the_product(self):
        self.assertEqual(self.bg.SECTIONS, ['Getting started', 'Managing people'])

    def test_UT21_markdown_bold_italic_code_and_links(self):
        out = self.bg.inline('**Save** and *Cancel*, `code`, [a link](#x)')
        self.assertIn('<b>Save</b>', out)
        self.assertIn('<em>Cancel</em>', out)
        self.assertIn('<code>code</code>', out)
        self.assertIn('href="#x"', out)

    def test_UT22_the_products_banned_word_is_caught(self):
        problems = self.bg.style_check(Path('g.md'), ['Open the gizmo.'], 1)
        self.assertEqual(len(problems), 1)
        self.assertEqual(problems[0][2].lower(), 'gizmo')

    def test_UT23_the_shared_banned_words_apply_to_every_product(self):
        problems = self.bg.style_check(Path('g.md'), ['Simply click Save.'], 1)
        self.assertTrue(problems, 'a word banned in the shared style guide is caught')

    def test_UT24_a_guide_in_an_unknown_section_is_refused(self):
        g = self.p / 'user-guide' / 'src' / 'x.md'
        g.write_text('---\ntitle: X\nportal: P\nsection: Nowhere\nsummary: S\n---\n', encoding='utf-8')
        with self.assertRaises(SystemExit):
            self.bg.read_meta(g)

    def test_UT25_a_product_without_a_theme_colour_is_refused(self):
        yml = (self.p / 'product.yml').read_text(encoding='utf-8').replace('  brand: "#0E7C66"\n', '')
        (self.p / 'product.yml').write_text(yml, encoding='utf-8')
        with self.assertRaises(SystemExit):
            self.bg.configure(self.p / 'user-guide')


class TestSrsDiagramEngine(unittest.TestCase):
    """UT-26 to UT-28: toolkit/srs/srs_engine.py."""

    def setUp(self):
        self.e = toolkit_import('srs', 'srs_engine')

    def test_UT26_text_is_escaped(self):
        self.assertEqual(self.e.esc('<a & "b">'), '&lt;a &amp; &quot;b&quot;&gt;')

    def test_UT27_long_labels_wrap_at_words(self):
        lines = self.e.wrap('The admin selects a door from the list of doors', 20)
        self.assertGreater(len(lines), 1)
        self.assertTrue(all(len(l) <= 20 for l in lines))

    def test_UT28_flow_and_decision_table_render(self):
        f = self.e.Flow(['Admin', 'System'], 2)
        f.n('a', 0, 0, ['Clicks Save'])
        f.n('b', 1, 1, ['Saved'], kind='ok')
        f.e('a', 'b')
        svg = f.render('Test flow')
        self.assertTrue(svg.startswith('<svg') and svg.rstrip().endswith('</svg>'))
        self.assertIn('Clicks Save', svg)
        t = self.e.dtable(['Input', 'Result'], [['On', 'Opens'], ['Off', 'Stays shut']])
        self.assertEqual(t.count('<tr>'), 3)


class TestSrsStyleGate(unittest.TestCase):
    """UT-29 to UT-33: toolkit/srs/srs_style.py."""

    def setUp(self):
        self.g = toolkit_import('srs', 'srs_style')
        self.srs = Path(tempfile.mkdtemp()) / 'srs'
        (self.srs / '_template' / 'references').mkdir(parents=True)
        (self.srs / '_template' / 'references' / 'house-style.md').write_text(
            '# House style\n\n```style-gate\ntest word :: \\bwidget\\b :: control\n```\n', encoding='utf-8')

    def gen(self, *content):
        path = self.srs / 'gen_x_srs.py'
        path.write_text('\n'.join(['# DOCUMENT CONTENT', *content, '# Page shell']), encoding='utf-8')
        return str(path), 1, len(content) + 2

    def test_UT29_banned_word_stops_the_page(self):
        with self.assertRaises(SystemExit):
            self.g.check(*self.gen("PURPOSE = 'The widget opens.'"))

    def test_UT30_clean_content_passes(self):
        self.g.check(*self.gen("PURPOSE = 'The control opens.'"))

    def test_UT31_comment_lines_are_not_checked(self):
        self.g.check(*self.gen("# a widget, in a note to the editor"))

    def test_UT32_a_deliberate_exception_is_allowed(self):
        self.g.check(*self.gen("PURPOSE = 'The widget opens.'  # srs-style: ok"))

    def test_UT33_house_style_is_found_from_the_template_and_skill_folders(self):
        here = self.g.house_style_paths(str(self.srs))[0]
        self.assertTrue(os.path.exists(here), 'from a product srs/ folder')
        tpl = self.g.house_style_paths(str(self.srs / '_template'))
        self.assertTrue(any(os.path.exists(p) for p in tpl), 'from the template folder')


class TestLastUpdated(unittest.TestCase):
    """UT-34 to UT-36: toolkit/srs/last_updated.py."""

    def setUp(self):
        self.lu = toolkit_import('srs', 'last_updated')
        self.out = Path(tempfile.mkdtemp()) / 'page.html'

    def page(self, body, css='a{}'):
        return f'<style>{css}</style><p>Last Updated {self.lu.TOKEN}</p><p>{body}</p>'

    def test_UT34_a_new_page_gets_the_current_date(self):
        html = self.lu.stamp(self.page('one'), str(self.out))
        self.assertRegex(html, r'Last Updated \d{2}/\d{2}/\d{4}, \d{1,2}:\d{2} [AP]M')

    def test_UT35_an_unchanged_page_keeps_its_date(self):
        old = self.page('one').replace(self.lu.TOKEN, '01/01/2026, 9:00 AM')
        self.out.write_text(old, encoding='utf-8')
        self.assertIn('01/01/2026, 9:00 AM', self.lu.stamp(self.page('one', css='b{}'), str(self.out)),
                      'a style-only change is not a content change')

    def test_UT36_a_changed_page_gets_a_new_date(self):
        self.out.write_text(self.page('one').replace(self.lu.TOKEN, '01/01/2026, 9:00 AM'), encoding='utf-8')
        self.assertNotIn('01/01/2026', self.lu.stamp(self.page('two'), str(self.out)))


class TestRevisionHistory(unittest.TestCase):
    """UT-37 to UT-39: toolkit/srs/changelog.py decides draft or confirmed from the hub."""

    def setUp(self):
        self.cl = toolkit_import('srs', 'changelog')
        self.prod = Path(tempfile.mkdtemp())
        (self.prod / 'srs').mkdir()
        (self.prod / 'index.html').write_text(
            "const TEMPLATES = [\n"
            "  { folder: 'srs', file: 'srs/draft.html', draft: true, sections: [] },\n"
            "  { folder: 'srs', file: 'srs/final.html', version: 'v0.3', sections: [] },\n];", encoding='utf-8')
        self.argv = sys.argv[:]
        sys.argv = ['gen.py']

    def tearDown(self):
        sys.argv = self.argv

    def test_UT37_a_draft_logs_nothing(self):
        html = '<section id="s1"><p>x</p></section>'
        self.assertEqual(self.cl.apply(html, str(self.prod / 'srs' / 'draft.html')), html)
        self.assertFalse((self.prod / 'srs' / 'changelog').exists())

    def test_UT38_a_confirmed_page_is_read_with_its_version(self):
        self.cl.apply('<p>x</p>', str(self.prod / 'srs' / 'draft.html'))   # sets the hub path
        self.assertEqual(self.cl._doc_status('final.html'), (False, 'v0.3'))
        self.assertEqual(self.cl._doc_status('draft.html'), (True, 'v0.1'))
        self.assertEqual(self.cl._doc_status('new.html'), (True, None), 'an unlisted SRS is a draft')

    def test_UT39_a_confirmed_page_without_a_log_is_not_written(self):
        with self.assertRaises(SystemExit):
            self.cl.apply('<section id="s1"><p>x</p></section>', str(self.prod / 'srs' / 'final.html'))


class TestScreenshotEngine(unittest.TestCase):
    """UT-40 to UT-41: toolkit/screenshots/capture.py (no browser needed)."""

    def setUp(self):
        self.c = toolkit_import('screenshots', 'capture')

    def test_UT40_click_helpers_build_browser_steps(self):
        self.assertIn('Save', self.c.CLICK_TEXT('Save'))
        self.assertIn('#ok', self.c.CLICK('#ok'))

    def test_UT41_an_unknown_shot_key_is_refused_before_any_capture(self):
        try:
            self.c.run(SENTRITEC, {'users': []}, tempfile.mkdtemp(), ['nosuchkey'])
        except SystemExit as e:
            if 'No shots' not in str(e):
                self.skipTest(f'the prototype build is not on this machine: {e}')
            return
        self.fail('an unknown key must stop the run')


if __name__ == '__main__':
    unittest.main()
