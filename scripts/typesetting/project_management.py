"""Typeset a project management document as a flat ODT document of exactly
the given number of A4 pages: see report.py, which does the work.

A document is the PROJECT and the DOCUMENT of content.py. It uses the same
typesetter as the accounting documents, so its tables can have the rows of
financial statements too.
"""
from typesetting import report


def typeset(project, document, design, pages):
    return report.typeset(project, document, design, pages)


def fill(project, document, design, pages):
    return report.fill(project, document, design, pages)
