"""The fonts of the projects, for the test_* files about them: the DESIGN of
a project with the width table of its typesetter, and the fonts that
fontconfig knows and a PDF embeds."""
import functools
import importlib
import re
import subprocess
import sys

from pages import SCRIPTS, forget
from typesetters import job_hunting, report

README = SCRIPTS.parent / "README.md"
# the keys of a DESIGN that name a font
FONT_KEYS = ("font", "heading_font", "chart_font", "chart_heading_font")
# how the README's license section names each font, by the start of its
# family name
LICENSED = {"Lato": "Lato", "Liberation": "Liberation", "TeX Gyre": "TeX Gyre",
            "DejaVu": "DejaVu", "Quicksand": "Quicksand", "Noto": "Noto",
            "Tuffy": "Tuffy", "C059": "URW base 35", "P052": "URW base 35",
            "Nimbus": "URW base 35", "URW": "URW base 35"}


def design(folder):
    """The project's DESIGN, with the defaults its typesetter adds, and the
    width table of that typesetter."""
    length = folder.name.rsplit("-", 1)[1]
    sys.path.insert(0, str(folder))
    try:
        forget(length)
        script = importlib.import_module(length)
        family = sys.modules[script.typeset.__module__]
        fonts = job_hunting.FONTS if family.__name__.endswith(
            "job_hunting") else report.FONTS
        return script.DESIGN, fonts
    finally:
        sys.path.pop(0)
        forget(length)


@functools.cache
def postscript_names(family):
    """The PostScript family names fontconfig gives a font, e.g.
    TeXGyreHerosCondensed for TeX Gyre Heros Cn, without the style."""
    out = subprocess.run(["fc-list", f":family={family}", "postscriptname"],
                         capture_output=True, text=True, check=True).stdout
    return {line.split("=", 1)[1].split("-")[0]
            for line in out.splitlines() if "=" in line}


def embedded(pdf):
    """The PostScript family names of the fonts embedded in a PDF."""
    out = subprocess.run(["pdffonts", str(pdf)], capture_output=True,
                         text=True, check=True).stdout.splitlines()[2:]
    # a subset is named ABCDEF+Name-Style
    return {re.sub(r"^[A-Z]{6}\+", "", line.split()[0]).split("-")[0]
            for line in out if line.strip()}
