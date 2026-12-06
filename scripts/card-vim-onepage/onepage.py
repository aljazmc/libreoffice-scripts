"""Headless card of Vim, one page."""
from content import DOCUMENT, SOFTWARE
from typesetting.card import typeset

DESIGN = {"accent": "#0e6b5c",
          "font": "Lato",
          "code_font": "DejaVu Sans Mono",
          # the columns of the quarters: running, practices, API, recipes
          "columns": (2, 2, 2, 2)}


def onepage():
    return typeset(SOFTWARE, DOCUMENT, DESIGN, 1)
