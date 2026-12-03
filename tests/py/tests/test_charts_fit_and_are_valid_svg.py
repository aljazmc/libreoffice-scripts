"""Every chart of a document fits between the margins, is embedded and is
valid SVG with a size.

Read from the flat ODT, without LibreOffice, so it runs on CI too.

Run: python3 -m unittest discover tests/py -p test_charts_fit_and_are_valid_svg.py
"""
import base64
import unittest
import xml.etree.ElementTree as ET

import documents
from document_checks import SLACK
from documents import q


class ChartsFitAndAreValidSvgTest(unittest.TestCase):

    def test_charts_fit_and_are_valid_svg(self):
        for project in documents.each_project(self):
            with self.subTest(project=project):
                root = documents.parsed(project)
                width, _, left, right, _, _ = documents.page(root)
                room = width - left - right
                for frame in root.iter(q("draw:frame")):
                    name = frame.get(q("draw:name")) or "a frame"
                    frame_width = documents.points(frame.get(q("svg:width")))
                    if frame_width is not None and frame.get(q("text:anchor-type")) != "page":
                        self.assertLessEqual(frame_width, room + SLACK,
                                             f"{name} is {frame_width:.1f} pt wide, the text {room:.1f} pt")
                    for image in frame.iter(q("draw:image")):
                        data = image.find(q("office:binary-data"))
                        self.assertIsNotNone(data, f"{name} links to an image outside the document")
                        if image.get(q("draw:mime-type")) == "image/svg+xml":
                            svg = ET.fromstring(base64.b64decode(data.text))
                            self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg", name)
                            self.assertTrue(svg.get("viewBox") or svg.get("width"), f"{name} has no size")
