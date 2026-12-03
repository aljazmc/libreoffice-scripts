"""Print the fonts that the DESIGN of a project names and fontconfig does
not know, one a line; for project.sh, which warns about them before it
builds the project. LibreOffice substitutes another font for a missing one,
so the document would not keep the pages its name promises. Prints nothing
without fc-list.

    python3 -I scripts/missing_fonts.py <project>
"""
import importlib
import os
import shutil
import subprocess
import sys

# the keys of a DESIGN that name a font
FONT_KEYS = ("font", "heading_font", "chart_font", "chart_heading_font")

scripts_dir = os.path.dirname(os.path.abspath(__file__))


def fonts(project):
    """The fonts the DESIGN of the project names, if it has one."""
    folder = os.path.join(scripts_dir, project)
    sys.path[:0] = [folder, scripts_dir]
    module = importlib.import_module(project.rsplit("-", 1)[-1])
    design = getattr(module, "DESIGN", {})
    return sorted({design[key] for key in FONT_KEYS
                   if isinstance(design.get(key), str)})


def installed(family):
    """Whether fontconfig knows a font of this family."""
    return bool(subprocess.run(["fc-list", f":family={family}", "family"],
                               capture_output=True, text=True,
                               check=False).stdout.strip())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: missing_fonts.py <project>")
    if shutil.which("fc-list"):
        for font in fonts(sys.argv[1]):
            if not installed(font):
                print(font)
