"""Repeated paragraphs, headings, bullets, entries, tags and table rows are
as far apart in Writer's PDF as report.py simulates, in one design.

Needs soffice and pdftotext (poppler-utils), and the Liberation fonts;
skipped without soffice or pdftotext.

Run: python3 -m unittest discover tests/py -p test_repeats_are_as_tall_as_simulated.py
"""
import itertools
import shutil
import statistics
import unittest

from spacing import DESIGN, PROJECT, TOLERANCE, marker, positions, simulate, units
from typesetters import report


@unittest.skipUnless(shutil.which("soffice") and shutil.which("pdftotext"),
                     "needs soffice and pdftotext (poppler-utils)")
class RepeatsAreAsTallAsSimulatedTest(unittest.TestCase):

    def test_repeats_are_as_tall_as_simulated(self):
        repeats = 6
        for name, sections in units(repeats).items():
            with self.subTest(unit=name):
                document = {"title": "Calibration", "sections": sections}
                blocks, marks = simulate(document)
                found = positions(document)
                unit = name if name != "heading" else "head"
                keys = [marker(unit, r) for r in range(repeats)]
                self.assertEqual(sorted(found)[:repeats], keys)
                real = [found[b][1] - found[a][1]
                        for a, b in itertools.pairwise(keys)
                        if found[a][0] == found[b][0]]
                # the simulated height of one repeat: from its first block
                # to the next repeat's, or one table row
                header = len(report.header_blocks(PROJECT, document, DESIGN))
                body, starts = blocks[header:], marks[header:]
                if name == "row":
                    simulated = body[0].heights[1:]
                else:
                    size = len(body) // repeats
                    simulated = [starts[(r + 1) * size][1]
                                 - starts[r * size][1]
                                 for r in range(repeats - 1)
                                 if starts[(r + 1) * size][0]
                                 == starts[r * size][0]]
                self.assertTrue(real)
                self.assertAlmostEqual(statistics.median(real),
                                       statistics.median(simulated),
                                       delta=TOLERANCE)
