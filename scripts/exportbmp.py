import base64
import json
import os
import pathlib
import runpy
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

OFFICE = "urn:oasis:names:tc:opendocument:xmlns:office:1.0"

GRAPHICS = "application/vnd.oasis.opendocument.graphics"
STYLE = "urn:oasis:names:tc:opendocument:xmlns:style:1.0"
FO = "urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0"
DRAW = "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0"
SVG = "urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0"

PIXELS_PER_INCH = 150
POINTS_PER_INCH = 72


def project_script():
    """The script of the project named by the PROJECT environment variable:
    scripts/<project>/<variant>.py, where the variant is the part of the
    folder name after its last hyphen, e.g. onepage."""
    project = os.environ.get("PROJECT")
    if not project:
        sys.exit("usage: PROJECT=<project> python3 <script>")
    project_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), project)
    script = os.path.join(project_dir, project.rsplit("-", 1)[-1] + ".py")
    if not os.path.isfile(script):
        sys.exit(f"project not found: {project_dir}")
    return script


def page_pixels(document):
    """The width and height of the page in pixels, so that the picture has
    its proportions, upright or landscape. The documents give them in pt."""
    page = ET.fromstring(document).find(f".//{{{STYLE}}}page-layout-properties")
    return [round(float(page.get(f"{{{FO}}}page-{side}").removesuffix("pt"))
                  * PIXELS_PER_INCH / POINTS_PER_INCH)
            for side in ("width", "height")]


def filter_data(settings):
    """Encode filter settings as the JSON that --convert-to accepts."""
    data = {}
    for key, value in settings.items():
        if isinstance(value, bool):
            data[key] = {"type": "boolean", "value": str(value).lower()}
        elif isinstance(value, int):
            data[key] = {"type": "long", "value": str(value)}
        else:
            data[key] = {"type": "string", "value": str(value)}
    return json.dumps(data, separators=(",", ":"))


def export(document, filepath, filter_name, options=None, **settings):
    """Run a LibreOffice conversion non-interactively.

    The document is a flat ODT, which Writer converts, or a flat ODG made
    by drawing(), which Draw converts, so filter_name must be an export
    filter of that application, e.g. "writer_pdf_Export" or
    "draw_svg_Export". options is the filter's option string, e.g. "UTF8"
    for "Text (encoded)". Keyword arguments are filter settings, e.g.
    PixelWidth=1920, and replace options.
    """
    if ET.fromstring(document).get(f"{{{OFFICE}}}mimetype") == GRAPHICS:
        suffix, infilter = ".fodg", "OpenDocument Drawing Flat XML"
    else:
        suffix, infilter = ".fodt", "OpenDocument Text Flat XML"
    if settings:
        options = filter_data(settings)

    # the output gets the source name and the last extension of the target
    extension = os.path.splitext(filepath)[1][1:]
    target = f"{extension}:{filter_name}" + (f":{options}" if options else "")

    if os.path.exists(filepath):
        os.remove(filepath)

    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "document" + suffix)
        outdir = os.path.join(tmp, "out")
        with open(source, "w", encoding="utf-8") as file:
            file.write(document)

        # a profile of its own keeps a running LibreOffice out of it, and
        # the input filter keeps the type detection from opening flat ODG
        # documents in Writer
        profile = pathlib.Path(tmp, "profile").as_uri()
        args = ["soffice", f"-env:UserInstallation={profile}", "--headless",
                "--norestore", f"--infilter={infilter}", "--convert-to",
                target, "--outdir", outdir, source]

        # soffice exits with 0 even when a conversion fails, so check the file
        result = subprocess.run(args, capture_output=True, check=False)
        converted = os.path.join(outdir, "document." + extension)
        if result.returncode != 0 or not os.path.isfile(converted):
            sys.exit(f"libreoffice export failed for {filepath}:\n"
                     + result.stdout.decode(errors="replace")
                     + result.stderr.decode(errors="replace"))
        shutil.move(converted, filepath)


def picture(document, width, height):
    """A flat ODG document with the first page of the document as a picture
    that fills it. Writer has no filter for this format and Draw leaves out
    flowing text, so Writer makes the picture and Draw converts it."""
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, "page.png")
        export(document, png, "writer_png_Export",
               PixelWidth=width, PixelHeight=height)
        data = base64.b64encode(pathlib.Path(png).read_bytes()).decode()

    size = [f"{pixels / PIXELS_PER_INCH}in" for pixels in (width, height)]
    # without office:styles, even empty, Draw ignores the size of the page
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<office:document xmlns:office="{OFFICE}" xmlns:style="{STYLE}"
    xmlns:fo="{FO}" xmlns:draw="{DRAW}" xmlns:svg="{SVG}"
    office:version="1.3" office:mimetype="{GRAPHICS}">
  <office:styles/>
  <office:automatic-styles>
    <style:page-layout style:name="page">
      <style:page-layout-properties fo:margin="0in"
          fo:page-width="{size[0]}" fo:page-height="{size[1]}"/>
    </style:page-layout>
  </office:automatic-styles>
  <office:master-styles>
    <style:master-page style:name="Standard" style:page-layout-name="page"/>
  </office:master-styles>
  <office:body><office:drawing>
    <draw:page draw:master-page-name="Standard">
      <draw:frame svg:x="0in" svg:y="0in"
          svg:width="{size[0]}" svg:height="{size[1]}">
        <draw:image><office:binary-data>{data}</office:binary-data></draw:image>
      </draw:frame>
    </draw:page>
  </office:drawing></office:body>
</office:document>"""


document, output = runpy.run_path(project_script())["load_project"]("build")

width, height = page_pixels(document)
export(picture(document, width, height), output + ".bmp", "draw_bmp_Export",
       PixelWidth=width,
       PixelHeight=height)
