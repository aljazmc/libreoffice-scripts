"""LibreOffice without a window: soffice on the command line, what to
watch out for, the PyUNO API and the libreoffice-scripts repository, from
the LibreOffice 25.2.3.2 documentation in ~/Projects/zzz/docs/libreoffice
and the README of github.com/aljazmc/libreoffice-scripts. The typesetting
keeps what fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "LibreOffice",
    "version": "25.2.3.2",
    "author": "Aljaž Mlinarič",
    "repository": "https://github.com/aljazmc/libreoffice-scripts",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}

RUNNING = {"title": "Running LibreOffice headless", "chapters": [
    {"title": "Convert documents", "weight": 0, "blocks": [
        ("text", "`--convert-to` implies `--headless`. It takes the "
                 "extension of the output, and optionally its filter and "
                 "the filter's options, separated by `:`."),
        ("code", "soffice --convert-to pdf a.odt\n"
                 "soffice --convert-to docx \\\n"
                 "  --outdir out *.odt\n"
                 "soffice --convert-to \\\n"
                 "  pdf:writer_pdf_Export a.docx\n"
                 "soffice --convert-to \\\n"
                 "  'txt:Text (encoded):UTF8' a.doc"),
        ("text", "The output keeps the name of the input with the new "
                 "extension, in `--outdir` or the current directory."),
    ]},
    {"title": "A profile of its own", "weight": 0.1, "blocks": [
        ("text", "A second soffice with the same user profile hands its "
                 "work to the running one and exits at once, with 0 and "
                 "without a word. Give every batch run a profile of its "
                 "own, which also makes runs safe in parallel:"),
        ("code", "soffice \\\n"
                 "  -env:UserInstallation=\\\n"
                 "file:///tmp/lo-profile \\\n"
                 "  --headless --norestore \\\n"
                 "  --convert-to pdf a.odt"),
    ]},
    {"title": "Exit codes lie", "weight": 0.15, "blocks": [
        ("text", "soffice exits with 0 even when a conversion fails: "
                 "check that the output file exists."),
    ]},
    {"title": "Filter options", "weight": 0.2, "blocks": [
        ("text", "A filter's settings can follow as JSON, each with its "
                 "UNO type:"),
        ("code", "soffice --convert-to \\\n"
                 "  'pdf:writer_pdf_Export:{\"SelectPdfVersion\":"
                 "{\"type\":\"long\",\"value\":\"17\"}}' \\\n"
                 "  a.odt"),
        ("text", "CSV: `csv:\"Text - txt - csv (StarCalc)\":44,34,76,1`, "
                 "the separator, quote, UTF-8, first line. "
                 "`--infilter=NAME` picks the input filter."),
    ]},
    {"title": "Options", "weight": 0.3, "blocks": [
        ("terms", [
            ("--headless", "no user interface at all"),
            ("--invisible", "no window or logo, documents can open"),
            ("--norestore", "no crash recovery dialog"),
            ("--nologo --nodefault", "no splash, no start centre"),
            ("--outdir DIR", "where conversions go"),
            ("--cat FILE", "print the text of a document"),
            ("--print-to-file", "print to files, with "
                                "`--printer-name P`"),
            ("--accept=…", "listen for UNO clients, see 3"),
            ("--pidfile=F", "write the pid of `soffice.bin`"),
        ]),
    ]},
    {"title": "Run a macro", "weight": 0.4, "blocks": [
        ("code", "soffice --headless \\\n"
                 "  'macro:///Standard.Module1.Main'"),
        ("text", "Python macros live in "
                 "`~/.config/libreoffice/4/user/Scripts/python/`; their "
                 "functions in `g_exportedScripts` can be called through "
                 "a script provider, e.g. "
                 "`vnd.sun.star.script:my.py$main?language=Python&"
                 "location=user`."),
    ]},
    {"title": "The process", "weight": 0.5, "blocks": [
        ("text", "`soffice` is a shell script: the process to wait for or "
                 "kill is `soffice.bin`. Close documents you open, or it "
                 "keeps growing and files stay locked."),
    ]},
    {"title": "In Docker", "weight": 0.6, "blocks": [
        ("code", "docker run --rm \\\n"
                 "  --user \"$(id -u):$(id -g)\" \\\n"
                 "  -v \"$PWD:/repo\" -w /repo \\\n"
                 "  aljazmc/libreoffice-debian \\\n"
                 "  soffice --convert-to pdf a.odt"),
    ]},
    {"title": "Does it run?", "weight": 0.7, "blocks": [
        ("text", "`soffice --terminate_after_init` starts and exits."),
    ]},
]}

PRACTICES = {"title": "Headless pitfalls and good practices", "chapters": [
    {"title": "URLs, not paths", "weight": 0, "blocks": [
        ("text", "The API takes URLs: a path fails with `Unsupported URL` "
                 "or `type detection failed`."),
        ("code", "url = uno.systemPathToFileUrl(\n"
                 "    os.path.abspath('a.odt'))\n"
                 "uno.fileUrlToSystemPath(url)"),
    ]},
    {"title": "Properties are PropertyValues", "weight": 0.1, "blocks": [
        ("text", "Load and store arguments are a tuple of `PropertyValue`, "
                 "not a dict: `Couldn't convert … to a UNO type`."),
        ("code", "from com.sun.star.beans import \\\n"
                 "    PropertyValue\n"
                 "def props(**kw):\n"
                 "    out = []\n"
                 "    for k, v in kw.items():\n"
                 "        p = PropertyValue()\n"
                 "        p.Name, p.Value = k, v\n"
                 "        out.append(p)\n"
                 "    return tuple(out)"),
    ]},
    {"title": "Name the filter", "weight": 0.2, "blocks": [
        ("text", "The extension does not choose the format: without "
                 "`FilterName` a `.docx` is ODF inside, which Word cannot "
                 "open. And `storeAsURL` moves the document to the new URL "
                 "and format; `storeToURL` writes a copy:"),
        ("code", "doc.storeToURL(url, props(\n"
                 "  FilterName='MS Word 2007 XML'))"),
    ]},
    {"title": "Paragraphs", "weight": 0.4, "blocks": [
        ("text", "`\\n` in `insertString` is a line break in the same "
                 "paragraph. Start a new one with "
                 "`insertControlCharacter(cursor, PARAGRAPH_BREAK, False)`."),
    ]},
    {"title": "Calc cells", "weight": 0.3, "blocks": [
        ("bullets", [
            "`setString` makes text that `SUM` ignores: numbers with "
            "`setValue` or `.Value`.",
            "`getCellByPosition(column, row)`, both from 0.",
            "Formulas want English names and `;`, or `#NAME?` and "
            "`Err:509`.",
            "A date is a number with a date format.",
            "Sheet, style and error names follow the UI language; style "
            "names in the API are English.",
        ]),
    ]},
    {"title": "Close what you open", "weight": 0.25, "blocks": [
        ("code", "doc = desktop\\\n"
                 "  .loadComponentFromURL(url,\n"
                 "  '_blank', 0, props(Hidden=True))\n"
                 "try:\n"
                 "    ...\n"
                 "finally:\n"
                 "    doc.close(True)"),
    ]},
    {"title": "Speed", "weight": 0.35, "blocks": [
        ("text", "Every call from an outside script is a round trip "
                 "through a socket: fill Calc with "
                 "`setDataArray()` and read with `getDataArray()`, about "
                 "700× faster than cell by cell; find the used area with "
                 "`cursor.gotoEndOfUsedArea()`. A macro runs inside the "
                 "office, much faster still."),
    ]},
    {"title": "Hidden documents", "weight": 0.6, "blocks": [
        ("text", "`Hidden=True` is faster and opens no window, but such a "
                 "document never becomes the current one: macros that call "
                 "`XSCRIPTCONTEXT.getDocument()` get None."),
    ]},
    {"title": "Out parameters", "weight": 0.65, "blocks": [
        ("text", "A method's `[out]` parameters come back as a tuple: "
                 "`result, value = obj.method(arg, None)`. A typed "
                 "sequence needs `uno.Any('[]…', seq)` and "
                 "`uno.invoke()`."),
    ]},
    {"title": "Look inside objects", "weight": 0.7, "blocks": [
        ("text", "Tools > Development Tools shows the properties and "
                 "methods of what is selected; api.libreoffice.org has the "
                 "IDL reference with descriptions."),
    ]},
    {"title": "Measures and colours", "weight": 0.5, "blocks": [
        ("text", "Lengths are 1/100 mm, colours ints `0xRRGGBB`, font "
                 "weights floats: `BOLD` is 150.0, normal 100.0."),
    ]},
    {"title": "Shapes", "weight": 0.8, "blocks": [
        ("text", "Add a shape to its page, then set its text."),
    ]},
]}

API = {"title": "Headless API: PyUNO", "chapters": [
    {"title": "Connect", "weight": 0, "blocks": [
        ("code", "soffice --headless --invisible \\\n"
                 "  --nologo --norestore \\\n"
                 "  --accept=\"socket,host=\\\n"
                 "localhost,port=2002;urp;\\\n"
                 "StarOffice.ComponentContext\" &"),
        ("code", "import uno\n"
                 "local = uno.getComponentContext()\n"
                 "resolver = local.ServiceManager\\\n"
                 "  .createInstanceWithContext(\n"
                 "  'com.sun.star.bridge.'\n"
                 "  'UnoUrlResolver', local)\n"
                 "ctx = resolver.resolve(\n"
                 "  'uno:socket,host=localhost,'\n"
                 "  'port=2002;urp;'\n"
                 "  'StarOffice.ComponentContext')\n"
                 "desktop = ctx.ServiceManager\\\n"
                 "  .createInstanceWithContext(\n"
                 "  'com.sun.star.frame.Desktop',\n"
                 "  ctx)"),
        ("text", "Run it with the `python3` that has `uno` "
                 "(`python3-uno`). Retry `resolve()` until soffice is "
                 "up: it raises `NoConnectException` meanwhile."),
    ]},
    {"title": "Concepts", "weight": 0.1, "blocks": [
        ("terms", [
            ("services", "objects: `com.sun.star.text.TextTable` …"),
            ("interfaces", "methods: call them directly on the object"),
            ("properties", "`obj.Name`, or `getPropertyValue()`"),
            ("structs", "`uno.createUnoStruct('…Size')`"),
            ("enums", "`uno.Enum('com.sun.star.style."
                      "ParagraphAdjust', 'CENTER')`"),
        ]),
        ("text", "See what an object offers: `obj.SupportedServiceNames`, "
                 "`dir(obj)`, `[p.Name for p in "
                 "obj.PropertySetInfo.Properties]`."),
    ]},
    {"title": "Impress", "weight": 0.7, "blocks": [
        ("code", "page = pres.DrawPages\\\n"
                 "    .getByIndex(0)\n"
                 "page.add(shape)"),
    ]},
    {"title": "Writer", "weight": 0.2, "blocks": [
        ("code", "doc = desktop\\\n"
                 "  .loadComponentFromURL(\n"
                 "  'private:factory/swriter',\n"
                 "  '_blank', 0, props(Hidden=True))\n"
                 "text = doc.Text\n"
                 "cur = text.createTextCursor()\n"
                 "cur.ParaStyleName = 'Heading 1'\n"
                 "text.insertString(cur, 'Report',\n"
                 "                  False)\n"
                 "text.insertControlCharacter(cur,\n"
                 "    PARAGRAPH_BREAK, False)"),
    ]},
    {"title": "Calc", "weight": 0.3, "blocks": [
        ("code", "calc = desktop\\\n"
                 "  .loadComponentFromURL(\n"
                 "  'private:factory/scalc',\n"
                 "  '_blank', 0, props(Hidden=True))\n"
                 "sheet = calc.Sheets.getByIndex(0)\n"
                 "sheet.getCellRangeByName('A1:B2')\\\n"
                 "  .setDataArray((('a', 1),\n"
                 "                 ('b', 2)))\n"
                 "cell = sheet.getCellRangeByName(\n"
                 "    'B3')\n"
                 "cell.Formula = '=SUM(B1:B2)'"),
    ]},
    {"title": "Store", "weight": 0.2, "blocks": [
        ("code", "doc.storeToURL(url('a.pdf'),\n"
                 "  props(FilterName=\n"
                 "        'writer_pdf_Export'))\n"
                 "doc.close(True)"),
        ("terms", [
            ("Writer", "`writer8`, `MS Word 2007 XML`, `Rich Text "
                       "Format`, `writer_pdf_Export`, `EPUB`"),
            ("Calc", "`calc8`, `Calc MS Excel 2007 XML`, `Text - txt - "
                     "csv (StarCalc)`, `calc_pdf_Export`"),
            ("Impress", "`impress8`, `Impress MS PowerPoint 2007 XML`, "
                        "`impress_pdf_Export`"),
        ]),
    ]},
    {"title": "Search and replace", "weight": 0.6, "blocks": [
        ("code", "rd = doc.createReplaceDescriptor()\n"
                 "rd.SearchString = 'quick'\n"
                 "rd.ReplaceString = 'slow'\n"
                 "doc.replaceAll(rd)"),
    ]},
]}

REPOSITORY = {"title": "The libreoffice-scripts repository", "chapters": [
    {"title": "What it is", "weight": 0, "blocks": [
        ("text", "Documents written as code: Python scripts compose "
                 "invoices, dashboards, CVs, plans and this card as flat "
                 "OpenDocument XML, and LibreOffice converts them without "
                 "a window to 34 formats. Every document fills exactly the "
                 "pages its name promises: one, two or four. "
                 "github.com/aljazmc/libreoffice-scripts"),
    ]},
    {"title": "Quick start", "weight": 0.1, "blocks": [
        ("code", "git clone https://github.com/\\\n"
                 "  aljazmc/libreoffice-scripts.git\n"
                 "cd libreoffice-scripts\n"
                 "./project.sh job-hunting-nika-\\\n"
                 "creative-technologist-cv-onepage \\\n"
                 "  pdf"),
        ("text", "The PDF is written to `build/<project>.pdf`."),
    ]},
    {"title": "Requirements", "weight": 0.3, "blocks": [
        ("bullets", [
            "LibreOffice 25.2.3.2 or later, `soffice` on the `PATH`.",
            "Python 3, the standard library only.",
            "The fonts the designs name: Lato, Liberation, DejaVu, TeX "
            "Gyre, URW base 35, Quicksand, Noto Sans Mono, Tuffy. "
            "`project.sh` warns about missing ones, which change the "
            "page count.",
        ]),
    ]},
    {"title": "Usage", "weight": 0.2, "blocks": [
        ("terms", [
            ("new P", "make a project from the template"),
            ("P FMT", "build one format of a project"),
            ("P all", "build every format"),
            ("all FMT", "build every project"),
            ("P FMT clean", "remove one output"),
            ("P clean", "remove all outputs of a project"),
            ("clean", "remove `build/` and `odf/`"),
        ]),
        ("text", "Each is an argument list of `./project.sh`, which runs "
                 "from any directory. Outputs go to `build/P.FMT`, "
                 "`docbook` and `wordxml` to `build/P.FMT.xml`, `odf` to "
                 "`odf/P.odt`. Existing outputs are skipped: clean them to "
                 "rebuild."),
    ]},
    {"title": "Formats", "weight": 0.4, "blocks": [
        ("terms", [
            ("Documents", "`pdf` `odf` `fodt` `ott` `uot` `docx` `docm` "
                          "`dotx` `doc` `dot` `rtf` `wordxml` `docbook`"),
            ("Web, e-books", "`html` `xhtml` `epub` `txt`"),
            ("Images", "`png` `apng` `jpg` `gif` `bmp` `tif` `webp`"),
            ("Drawings", "`svg` `svgz` `odg` `otg` `fodg` `eps` `emf` "
                         "`emz` `wmf` `wmz`"),
        ]),
        ("text", "Images and drawings go through Draw, which keeps only "
                 "shapes placed on the page: flowing text comes out "
                 "blank."),
    ]},
    {"title": "How it works", "weight": 0.3, "blocks": [
        ("code", "project.sh\n"
                 " └ scripts/exportFMT.py\n"
                 "    └ common.py load_project()\n"
                 "       └ P/length.py: length()\n"
                 "          -> flat ODT\n"
                 "    └ soffice --headless\n"
                 "      -env:UserInstallation=…\n"
                 "      --convert-to FMT"),
        ("text", "Every conversion has a throwaway profile, so it never "
                 "touches a running LibreOffice."),
    ]},
    {"title": "A project", "weight": 0.5, "blocks": [
        ("text", "A folder `scripts/<name>-<length>/` with `<length>.py`, "
                 "the `DESIGN` and the function, and `content.py`, the "
                 "subject and the `DOCUMENT`. Every paragraph, row and "
                 "chart has a priority, and a typesetter of "
                 "`scripts/typesetting/` keeps the most important that "
                 "fit; fonts are never shrunk."),
    ]},
    {"title": "Families", "weight": 0.6, "blocks": [
        ("terms", [
            ("accounting", "statements, orders and returns"),
            ("job-hunting", "CVs, cover letters, portfolio pieces"),
            ("project-management", "plans, reports, registers, with "
                                   "charts drawn as SVG"),
            ("reference", "one-page cards like this one"),
        ]),
    ]},
    {"title": "Gallery", "weight": 0.9, "blocks": [
        ("text", "`gallery/` holds twelve one-page documents with their "
                 "previews; `.github/gallery.sh` builds them again."),
    ]},
]}

DOCUMENT = {
    "title": "LibreOffice headless reference",
    "quarters": [RUNNING, PRACTICES, API, REPOSITORY],
}
