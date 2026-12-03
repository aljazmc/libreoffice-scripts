"""Every table of a document fits between the margins: a wider one runs
off the right edge of the page.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_tables_fit_between_the_margins.py
"""
import unittest

import documents
from document_checks import SLACK
from documents import q


class TablesFitBetweenTheMarginsTest(unittest.TestCase):

    def test_tables_fit_between_the_margins(self):
        # a wider table runs off the right edge of the page
        for project in documents.each_project(self):
            with self.subTest(project=project):
                root = documents.parsed(project)
                width, _, left, right, _, _ = documents.page(root)
                room = width - left - right
                known = documents.styles(root)
                for table in root.iter(q("table:table")):
                    total = 0.0
                    for column in table.iter(q("table:table-column")):
                        style = known.get(column.get(q("table:style-name")))
                        properties = style.find(q("style:table-column-properties")) if style is not None else None
                        column_width = documents.points(properties.get(q("style:column-width"))) \
                            if properties is not None else None
                        repeated = int(column.get(q("table:number-columns-repeated"), "1"))
                        total += (column_width or 0) * repeated
                    self.assertLessEqual(total, room + SLACK,
                                         f"table {table.get(q('table:name'))} is {total:.1f} pt wide, "
                                         f"the text {room:.1f} pt")
