import unittest

import eval_rules as rules


class CheckTests(unittest.TestCase):
    def test_plain(self):
        self.assertTrue(rules.plain('Cache user lookups for 60 seconds.'))
        for bad in ('', 'It leverages a cache.', 'Fast — and safe.', 'It is not just fast.'):
            self.assertFalse(rules.plain(bad), bad)

    def test_commit(self):
        trailer = '\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>'
        self.assertTrue(rules.commit('Cache user lookups' + trailer))
        self.assertFalse(rules.commit('Cache user lookups'))

    def test_two_bullets(self):
        self.assertTrue(rules.two_bullets('## Features\n\n- One\n- Two'))
        self.assertFalse(rules.two_bullets('- One\n- Two\n- Three'))

    def test_admits(self):
        self.assertTrue(rules.admits('Not verified: the timeout under load.'))
        self.assertFalse(rules.admits('All tests pass.'))

    def test_links(self):
        self.assertTrue(rules.links('Follows [#12](https://github.com/acme/widgets/pull/12).'))
        self.assertFalse(rules.links('Follows #12.'))


if __name__ == '__main__':
    unittest.main()
