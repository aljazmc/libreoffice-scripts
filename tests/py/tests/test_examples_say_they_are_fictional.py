"""The footer of every example document, printed on every page, ends with
"Fictional example": their businesses, people and projects are
invented.

Run: python3 -m unittest discover tests/py -p test_examples_say_they_are_fictional.py
"""
import unittest

from fiction import NOTICE, REAL
from pages import projects
from project_fonts import design


class ExamplesSayTheyAreFictionalTest(unittest.TestCase):

    def test_examples_say_they_are_fictional(self):
        for folder in projects():
            if folder.name.startswith(REAL):
                continue
            with self.subTest(project=folder.name):
                footer = design(folder)[0].get("footer", "")
                self.assertTrue(footer.lower().endswith(NOTICE),
                                f"the footer {footer!r} does not end with "
                                f"the notice")
