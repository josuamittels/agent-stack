import unittest
from unittest.mock import patch
from urllib.error import HTTPError

import checklib


class Response:
    status = 200

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def geturl(self):
        return 'https://example.test/final'


class ChecklibTests(unittest.TestCase):
    def test_word_and_character_counts(self):
        self.assertEqual(checklib.word_count('one  two\nthree'), 3)
        self.assertEqual(checklib.character_count('abc'), 3)

    def test_protected_tokens(self):
        self.assertTrue(checklib.protected_tokens('Open {{name}}', ['{{name}}']))
        self.assertFalse(checklib.protected_tokens('Open name', ['{{name}}']))

    def test_url_reachable_uses_head_and_accepts_redirected_target(self):
        with patch.object(checklib, 'urlopen', return_value=Response()) as open_url:
            result = checklib.url_reachable('https://example.test/start')
        self.assertEqual(result['status'], 'pass')
        self.assertEqual(result['final_url'], 'https://example.test/final')
        self.assertEqual(open_url.call_count, 1)

    def test_invalid_url_is_a_confirmed_failure(self):
        self.assertEqual(checklib.url_reachable('file:///tmp/article')['status'], 'fail')

    def test_missing_url_is_a_confirmed_failure(self):
        error = HTTPError('https://example.test/missing', 404, 'Not Found', {}, None)
        with patch.object(checklib, 'urlopen', side_effect=error):
            result = checklib.url_reachable('https://example.test/missing')
        self.assertEqual(result['status'], 'fail')

    def test_access_denied_is_unverified(self):
        error = HTTPError('https://example.test/private', 403, 'Forbidden', {}, None)
        with patch.object(checklib, 'urlopen', side_effect=error):
            result = checklib.url_reachable('https://example.test/private')
        self.assertEqual(result['status'], 'unverified')

    def test_network_failure_is_unverified(self):
        from urllib.error import URLError
        with patch.object(checklib, 'urlopen', side_effect=URLError('offline')):
            result = checklib.url_reachable('https://example.test/paper')
        self.assertEqual(result['status'], 'unverified')


if __name__ == '__main__':
    unittest.main()
