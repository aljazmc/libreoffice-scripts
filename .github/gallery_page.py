"""Write the gallery of GitHub Pages into a folder: the Gallery section of
README.md as a page, with the PDFs and previews of gallery/ beside it, so the
page shows what the README shows. Run from the root of the repository:

    python3 .github/gallery_page.py site
"""
import html
import re
import shutil
import sys
from pathlib import Path

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>libreoffice-scripts: gallery</title>
<style>
  body {{ margin: 0 auto; max-width: 60rem; padding: 1rem; background: #f4f4f2; color: #222;
         font-family: system-ui, sans-serif; }}
  a {{ color: #0b5cad; }}
  p[align="center"] {{ text-align: center; }}
  img {{ max-width: 100%; box-shadow: 0 1px 6px rgba(0, 0, 0, 0.25); margin: 0.5%; }}
</style>
</head>
<body>
<h1>libreoffice-scripts</h1>
<p>Documents typeset from Python and exported by LibreOffice, by
<a href="https://github.com/aljazmc/libreoffice-scripts">libreoffice-scripts</a>.
{body}
</body>
</html>
"""


def gallery_section(readme):
    """The text of the Gallery section of the README, without its heading."""
    match = re.search(r"^## Gallery\n(.*?)^## ", readme, re.DOTALL | re.MULTILINE)
    if not match:
        sys.exit("README.md has no Gallery section")
    return match.group(1)


def to_html(section):
    """The section as HTML: its HTML blocks as they are, its paragraphs in
    <p>, and **Group**: lines as headings with their description."""
    parts = []
    for block in re.split(r"\n\s*\n", section.strip()):
        if block.lstrip().startswith("<"):
            parts.append(block)
            continue
        text = html.escape(block)
        group = re.match(r"\*\*(.+?)\*\*:\s*(.*)", text, re.DOTALL)
        if group:
            parts.append(f"<h2>{group.group(1)}</h2>\n<p>{group.group(2)}</p>")
        else:
            parts.append(f"<p>{text}</p>")
    return "\n".join(parts)


def main(target):
    site = Path(target)
    site.mkdir(parents=True, exist_ok=True)
    section = gallery_section(Path("README.md").read_text(encoding="utf-8"))
    for name in sorted(set(re.findall(r'"gallery/([^"]+)"', section))):
        source = Path("gallery", name)
        if not source.is_file():
            sys.exit(f"README.md shows gallery/{name}, which is not there")
        (site / "gallery").mkdir(exist_ok=True)
        shutil.copy(source, site / "gallery")
    (site / "index.html").write_text(PAGE.format(body=to_html(section)),
                                     encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: gallery_page.py <folder>")
    main(sys.argv[1])
