import unittest

from shorten import shorten


class ShortenTest(unittest.TestCase):
    def test_short_text_stays_as_it_is(self):
        self.assertEqual(shorten("Hello", 5), "Hello")

    def test_a_cut_text_ends_with_dots(self):
        self.assertTrue(shorten("Hello, world", 8).endswith("..."))
