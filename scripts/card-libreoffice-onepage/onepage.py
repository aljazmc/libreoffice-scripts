"""Headless card of LibreOffice, one page."""
from content import DOCUMENT, SOFTWARE
from typesetting.card import typeset

DESIGN = {"accent": "#1b6b25",
          "font": "Lato",
          "code_font": "DejaVu Sans Mono",
          # the columns of the quarters: running, practices, API, repository
          "columns": (2, 2, 2, 2)}


def onepage():
    return typeset(SOFTWARE, DOCUMENT, DESIGN, 1)
