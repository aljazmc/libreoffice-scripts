"""filter_data() of scripts/common.py types each setting of an export
filter for LibreOffice: a bool as boolean, an int as long, text as
string.

Run: python3 -m unittest discover tests/py -p test_filter_data_types_each_setting_for_libreoffice.py
"""
import json
import unittest

from load_common import common


class FilterDataTypesEachSettingForLibreofficeTest(unittest.TestCase):

    def test_filter_data_types_each_setting_for_libreoffice(self):
        data = json.loads(common.filter_data({
            "ExportNotes": False,  # a bool is also an int, so it comes first
            "SelectPdfVersion": 17,
            "PageRange": "1-2",
        }))
        self.assertEqual(data, {
            "ExportNotes": {"type": "boolean", "value": "false"},
            "SelectPdfVersion": {"type": "long", "value": "17"},
            "PageRange": {"type": "string", "value": "1-2"},
        })
