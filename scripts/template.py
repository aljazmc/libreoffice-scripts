from content import DOCUMENT, PROJECT
from typesetting.project_management import typeset

DESIGN = {
    "accent": "#1d4ed8",
    "font": "Liberation Sans",
    "footer": "Example project · Fictional example",
}


def template():
    return typeset(PROJECT, DOCUMENT, DESIGN, 1)
