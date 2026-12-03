"""Every format of project.sh, and odf, has a check in export_checks.py, so
a new format can't go untested.

Needs soffice on the PATH and Pillow; skipped without them, as on CI.

Run: python3 -m unittest discover tests/py -p test_every_format_has_a_check.py
"""
import unittest

from export_checks import SOFFICE, Checks, formats, pillow


@unittest.skipUnless(SOFFICE and pillow(), "needs soffice and Pillow")
class EveryFormatHasACheckTest(unittest.TestCase):

    def test_every_format_has_a_check(self):
        missing = [f for f in formats() if not hasattr(Checks, "check_" + f)]
        self.assertEqual(missing, [], "formats without a check in export_checks.py")
