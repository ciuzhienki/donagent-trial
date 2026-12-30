import unittest

from shorten import shorten


class ShortenTest(unittest.TestCase):
    def test_short_text_stays_as_it_is(self):
        self.assertEqual(shorten("Hello", 5), "Hello")

    def test_a_cut_text_ends_with_dots(self):
        self.assertTrue(shorten("Hello, world", 8).endswith("..."))

    def test_the_dots_count_toward_the_width(self):
        self.assertEqual(shorten("Hello, world", 8), "Hello...")

    def test_no_room_for_the_dots(self):
        self.assertEqual(shorten("Hello", 2), "He")
