"""Unit tests: the product settings reader, the notification list builder and
the docs hub builder. Test case IDs match tests/TEST-CASES.md."""
import json
import tempfile
import unittest
from pathlib import Path

from helpers import Sandbox, hub_block, normal, toolkit_import


class TestProductSettings(unittest.TestCase):
    """UT-01 to UT-03: toolkit/product.py reads a product's product.yml."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / 'product.yml').write_text(
            'name: Testo Hub\n'
            'sources:\n  prototype: ../nowhere-at-all   # a comment\n'
            'theme:\n  brand: "#0E7C66"   # the colour\n', encoding='utf-8')
        self.product = toolkit_import('.', 'product')

    def test_UT01_reads_an_indented_block(self):
        lines = self.product.Product(self.tmp).block('theme')
        self.assertEqual(len(lines), 1)
        self.assertIn('#0E7C66', lines[0])

    def test_UT02_missing_block_is_empty(self):
        self.assertEqual(self.product.Product(self.tmp).block('hub'), [])

    def test_UT03_source_repo_that_does_not_exist_stops_with_a_message(self):
        with self.assertRaises(SystemExit) as e:
            self.product.Product(self.tmp).source('prototype')
        self.assertIn('does not exist', str(e.exception))


class TestNotificationIds(unittest.TestCase):
    """UT-04 to UT-09: notification IDs NT-<module code>-nn."""

    def setUp(self):
        self.bl = toolkit_import('notifications', 'build_list')
        self.path = Path(tempfile.mkdtemp()) / 'notifications.json'

    def data(self, items, modules=None):
        return {'modules': modules or {'Users': 'US', 'Alarms': 'AL'}, 'notifications': items}

    def test_UT04_new_entries_get_the_next_number_of_their_module(self):
        d = self.data([{'module': 'Users', 'id': 'NT-US-01'}, {'module': 'Users'}, {'module': 'Alarms'}])
        self.bl.assign_ids(self.path, d)
        self.assertEqual([n['id'] for n in d['notifications']], ['NT-US-01', 'NT-US-02', 'NT-AL-01'])
        saved = json.loads(self.path.read_text(encoding='utf-8'))
        self.assertEqual(saved['notifications'][1]['id'], 'NT-US-02', 'new IDs are written back to the JSON')

    def test_UT05_existing_ids_never_change(self):
        d = self.data([{'module': 'Users', 'id': 'NT-US-07'}, {'module': 'Users'}])
        self.bl.assign_ids(self.path, d)
        self.assertEqual(d['notifications'][0]['id'], 'NT-US-07')
        self.assertEqual(d['notifications'][1]['id'], 'NT-US-08')

    def test_UT06_duplicate_id_is_refused(self):
        with self.assertRaises(SystemExit):
            self.bl.assign_ids(self.path, self.data([{'module': 'Users', 'id': 'NT-US-01'},
                                                     {'module': 'Users', 'id': 'NT-US-01'}]))

    def test_UT07_id_with_another_modules_code_is_refused(self):
        with self.assertRaises(SystemExit):
            self.bl.assign_ids(self.path, self.data([{'module': 'Users', 'id': 'NT-AL-01'}]))

    def test_UT08_module_without_a_code_is_refused(self):
        with self.assertRaises(SystemExit):
            self.bl.assign_ids(self.path, self.data([{'module': 'Reports'}]))

    def test_UT09_two_modules_with_one_code_are_refused(self):
        with self.assertRaises(SystemExit):
            self.bl.assign_ids(self.path, self.data([], modules={'Users': 'US', 'Alarms': 'US'}))

    def test_UT10_page_file_name_and_text_escaping(self):
        self.assertEqual(self.bl.slug('Admins & Roles'), 'admins-roles')
        self.assertEqual(self.bl.slug('Doors / Access Levels'), 'doors-access-levels')
        row = self.bl.row({'id': 'NT-US-01', 'event': '<b>x</b>', 'recipient': 'A', 'channels': ['Email']})
        self.assertIn('&lt;b&gt;x&lt;/b&gt;', row, 'text from the JSON is escaped, never run as HTML')


class TestHubBuilder(unittest.TestCase):
    """UT-11 to UT-18: toolkit/hub/build_hub.py."""

    def setUp(self):
        self.sb = Sandbox().__enter__()
        self.hub = toolkit_import('hub', 'build_hub')
        self.hub.SHELL = self.sb.root / 'toolkit' / 'hub' / 'hub.html'

    def tearDown(self):
        self.sb.__exit__()

    def test_UT11_new_product_gets_its_name_icon_and_colour(self):
        p = self.sb.product()
        self.hub.build(p)
        html = (p / 'index.html').read_text(encoding='utf-8')
        self.assertIn('Welcome to the Testo Knowledge Hub', html)
        self.assertIn('All Testo Hub documents in one place.', html)
        self.assertIn('_assets/brand/icon.svg', html)
        self.assertIn('#0E7C66', html)
        self.assertNotIn('#616794', html, "no Sentritec purple")
        self.assertNotIn('{{', html, 'every placeholder is filled')

    def test_UT12_rebuild_keeps_the_products_own_blocks(self):
        p = self.sb.product()
        self.hub.build(p)
        html = (p / 'index.html').read_text(encoding='utf-8')
        mine = "      { folder: 'srs', file: 'srs/x.html', label: 'X' },\n"
        html = html.replace('    const TEMPLATES = [\n', '    const TEMPLATES = [\n' + mine, 1)
        html = html.replace("desc: 'Reference pages'", "desc: 'Our own reference pages'", 1)
        (p / 'index.html').write_text(html, encoding='utf-8')
        self.hub.build(p)
        again = (p / 'index.html').read_text(encoding='utf-8')
        self.assertIn(mine, again)
        self.assertIn("desc: 'Our own reference pages'", again)

    def test_UT13_rebuilding_twice_changes_nothing(self):
        p = self.sb.product()
        self.hub.build(p)
        first = (p / 'index.html').read_bytes()
        self.hub.build(p)
        self.assertEqual(first, (p / 'index.html').read_bytes())

    def test_UT14_own_style_is_never_overwritten(self):
        p = self.sb.product(hub_style='own')
        (p / 'index.html').write_text('<p>our own hub</p>', encoding='utf-8')
        self.hub.build(p)
        self.assertEqual((p / 'index.html').read_text(encoding='utf-8'), '<p>our own hub</p>')

    def test_UT15_unknown_style_is_refused(self):
        p = self.sb.product(hub_style='owm')
        with self.assertRaises(SystemExit):
            self.hub.build(p)

    def test_UT16_missing_theme_colour_is_refused(self):
        p = self.sb.product()
        yml = (p / 'product.yml').read_text(encoding='utf-8').replace('  brand: "#0E7C66"\n', '')
        (p / 'product.yml').write_text(yml, encoding='utf-8')
        with self.assertRaises(SystemExit):
            self.hub.build(p)

    def test_UT17_windows_line_endings_are_kept(self):
        p = self.sb.product()
        self.hub.build(p)
        crlf = (p / 'index.html').read_text(encoding='utf-8').replace('\n', '\r\n')
        (p / 'index.html').write_bytes(crlf.encode('utf-8'))
        self.hub.build(p)
        self.assertIn(b'\r\n', (p / 'index.html').read_bytes())

    def test_UT18_new_hub_has_the_markers_the_notification_builder_needs(self):
        p = self.sb.product()
        self.hub.build(p)
        block = hub_block((p / 'index.html').read_text(encoding='utf-8'), '    const TEMPLATES = [')
        self.assertIn('      // --- Notifications', block)
        self.assertIn('      // --- Others', block)


if __name__ == '__main__':
    unittest.main()
