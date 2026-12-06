# libreoffice-scripts

[![CI](https://github.com/aljazmc/libreoffice-scripts/actions/workflows/ci.yml/badge.svg)](https://github.com/aljazmc/libreoffice-scripts/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/Python-3-3776ab?logo=python&logoColor=white)](https://www.python.org/)
[![LibreOffice](https://img.shields.io/badge/LibreOffice-headless-18a303?logo=libreoffice&logoColor=white)](https://www.libreoffice.org/)
[![OpenDocument](https://img.shields.io/badge/OpenDocument-flat%20XML-0369a1)](https://docs.oasis-open.org/office/OpenDocument/v1.3/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![ShellCheck](https://img.shields.io/badge/ShellCheck-checked-4eaa25?logo=gnubash&logoColor=white)](https://www.shellcheck.net/)
[![Conventional Commits](https://img.shields.io/badge/Conventional%20Commits-1.0.0-fe5196?logo=conventionalcommits&logoColor=white)](https://www.conventionalcommits.org/)

Documents written as code. Python scripts compose invoices, dashboards,
CVs, project plans and reference cards as flat OpenDocument XML, and
LibreOffice converts them, without a window, to PDF, Word, images and
30 other formats. Every document fills exactly the number of pages its
name promises.

<p align="center">
  <a href="gallery/project-management-summer-music-festival-event-production-ticket-sales-dashboard-onepage.pdf"><img src="gallery/project-management-summer-music-festival-event-production-ticket-sales-dashboard-onepage.png" width="32%" alt="Ticket sales dashboard of a music festival"></a>
  <a href="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-capital-investment-appraisal-onepage.pdf"><img src="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-capital-investment-appraisal-onepage.png" width="32%" alt="Capital investment appraisal of a bicycle maker"></a>
  <a href="gallery/job-hunting-ines-ui-artist-cv-onepage.pdf"><img src="gallery/job-hunting-ines-ui-artist-cv-onepage.png" width="32%" alt="CV of a pixel artist"></a>
</p>

## Features

- **117 example projects** in three families (accounting, job hunting and
  project management), each with a design of its own, and **24 one-page
  cards** on running programs headless.
- **Exact page counts.** Fonts are never shrunk to fit. Content has
  priorities, and the typesetter keeps the most important part that fits
  one, two or four pages.
- **Charts as vector graphics:** gantt, waterfall, sankey, risk heat map,
  gauges, funnel and eleven more, drawn as SVG so they stay sharp in
  every format.
- **34 output formats**, from `pdf`, `docx` and `odf` to `epub`, `html`,
  `svg` and `png`.
- **Standard library only.** No Python packages: install LibreOffice and
  the fonts, nothing else.
- **Safe to run in parallel.** Every conversion uses a throwaway
  LibreOffice profile and leaves a running LibreOffice alone.

## Gallery

Twelve of the one-page documents. Click a page to open its PDF.

**Accounting**: statements, orders and returns, set like the real thing.

<p align="center">
  <a href="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-manufacturing-account-onepage.pdf"><img src="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-manufacturing-account-onepage.png" width="48%" alt="Manufacturing account of a bicycle maker"></a>
  <a href="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-sales-order-confirmation-onepage.pdf"><img src="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-sales-order-confirmation-onepage.png" width="48%" alt="Sales order confirmation of a bicycle maker"></a>
  <br><sub><b>Manufacturing account</b> · bicycle maker &nbsp;&nbsp;|&nbsp;&nbsp; <b>Sales order confirmation</b> · bicycle maker</sub>
</p>
<p align="center">
  <a href="gallery/accounting-tidewear-outdoor-apparel-ecommerce-brand-income-statement-by-channel-onepage.pdf"><img src="gallery/accounting-tidewear-outdoor-apparel-ecommerce-brand-income-statement-by-channel-onepage.png" width="48%" alt="Income statement by channel of an outdoor clothing brand"></a>
  <a href="gallery/accounting-tidewear-outdoor-apparel-ecommerce-brand-vat-return-onepage.pdf"><img src="gallery/accounting-tidewear-outdoor-apparel-ecommerce-brand-vat-return-onepage.png" width="48%" alt="VAT return of an outdoor clothing brand"></a>
  <br><sub><b>Income statement by channel</b> · outdoor clothing &nbsp;&nbsp;|&nbsp;&nbsp; <b>VAT return</b> · outdoor clothing</sub>
</p>

**Charts**: gauges, dashboards, progress bars and donuts, drawn as SVG.

<p align="center">
  <a href="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-capital-investment-appraisal-onepage.pdf"><img src="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-capital-investment-appraisal-onepage.png" width="48%" alt="Capital investment appraisal of a bicycle maker"></a>
  <a href="gallery/project-management-summer-music-festival-event-production-ticket-sales-dashboard-onepage.pdf"><img src="gallery/project-management-summer-music-festival-event-production-ticket-sales-dashboard-onepage.png" width="48%" alt="Ticket sales dashboard of a music festival"></a>
  <br><sub><b>Capital investment appraisal</b> · bicycle maker &nbsp;&nbsp;|&nbsp;&nbsp; <b>Ticket sales dashboard</b> · music festival</sub>
</p>
<p align="center">
  <a href="gallery/project-management-mobile-banking-app-relaunch-agile-software-okr-scorecard-onepage.pdf"><img src="gallery/project-management-mobile-banking-app-relaunch-agile-software-okr-scorecard-onepage.png" width="48%" alt="OKR scorecard of a banking app relaunch"></a>
  <a href="gallery/project-management-summer-music-festival-event-production-production-budget-onepage.pdf"><img src="gallery/project-management-summer-music-festival-event-production-production-budget-onepage.png" width="48%" alt="Production budget of a music festival"></a>
  <br><sub><b>OKR scorecard</b> · banking app &nbsp;&nbsp;|&nbsp;&nbsp; <b>Production budget</b> · music festival</sub>
</p>

**Creative**: CVs and portfolio pieces with a look of their own.

<p align="center">
  <a href="gallery/job-hunting-ines-ui-artist-cv-onepage.pdf"><img src="gallery/job-hunting-ines-ui-artist-cv-onepage.png" width="48%" alt="CV of a pixel artist, styled as a game title screen"></a>
  <a href="gallery/job-hunting-kai-visualisation-artist-cv-onepage.pdf"><img src="gallery/job-hunting-kai-visualisation-artist-cv-onepage.png" width="48%" alt="CV of a 3D visualisation artist, styled as a blueprint"></a>
  <br><sub><b>CV</b> · pixel artist &nbsp;&nbsp;|&nbsp;&nbsp; <b>CV</b> · 3D visualisation artist</sub>
</p>
<p align="center">
  <a href="gallery/job-hunting-nika-creative-technologist-cv-onepage.pdf"><img src="gallery/job-hunting-nika-creative-technologist-cv-onepage.png" width="48%" alt="CV of a creative technologist, styled as a terminal"></a>
  <a href="gallery/job-hunting-nika-creative-technologist-code-sketchbook-onepage.pdf"><img src="gallery/job-hunting-nika-creative-technologist-code-sketchbook-onepage.png" width="48%" alt="Code sketchbook of a creative technologist"></a>
  <br><sub><b>CV</b> · creative technologist &nbsp;&nbsp;|&nbsp;&nbsp; <b>Code sketchbook</b> · creative technologist</sub>
</p>

## Quick start

```sh
git clone https://github.com/aljazmc/libreoffice-scripts.git
cd libreoffice-scripts
./project.sh job-hunting-nika-creative-technologist-cv-onepage pdf
```

The PDF is written to `build/job-hunting-nika-creative-technologist-cv-onepage.pdf`.

## Requirements

| Requirement | Notes |
| --- | --- |
| LibreOffice | 25.2.3.2 (Debian 13) or later, with `soffice` on the `PATH`. It runs headless. CI fails on an older version; on GitHub it uses the LibreOffice of Ubuntu 26.04 (`ubuntu-26.04`), 26.2.7.3 on 28 November 2026. |
| Python 3 | The standard library only. |
| Fonts | Lato, Liberation, DejaVu, TeX Gyre, URW base 35, Quicksand, Noto Sans Mono and Tuffy. LibreOffice replaces a missing font, and the page counts change with it. `project.sh` warns about the fonts of a project that `fc-list` doesn't know before it builds, and `tests/py/tests/test_pdf_embeds_the_fonts.py` finds replaced fonts in the PDFs. |

## Usage

<!-- readme: skip -->
```sh
./project.sh new <project>             # make a project from a template
./project.sh <project> <format>        # build one format
./project.sh <project> all             # build every format
./project.sh all <format>              # build every project
./project.sh <project> <format> clean  # remove one output
./project.sh <project> clean           # remove all outputs of a project
./project.sh clean                     # remove build/ and odf/
```

`<project>` is the name of a folder in `scripts/`; the script runs from
any directory. Outputs go to `build/<project>.<format>`, with two
exceptions: `docbook` and `wordxml` go to `build/<project>.<format>.xml`,
and `odf` goes to `odf/<project>.odt`. **Existing outputs are skipped**, so
clean an output before you build it again. Without arguments,
`./project.sh` prints its usage with every format and the first ten
projects; `ls scripts` lists them all.

### Formats

| Kind | Formats |
| --- | --- |
| Documents | `pdf` `odf` `fodt` `ott` `uot` `docx` `docm` `dotx` `doc` `dot` `rtf` `wordxml` `docbook` |
| Web and e-books | `html` `xhtml` `epub` `txt` |
| Images | `png` `apng` `jpg` `gif` `bmp` `tif` `webp` |
| Drawings | `svg` `svgz` `odg` `otg` `fodg` `eps` `emf` `emz` `wmf` `wmz` |

Documents convert best to Writer formats such as `pdf`, `odf`, `docx` and
`html`. Image and drawing formats go through LibreOffice Draw, which keeps
only the shapes placed on the page, so flowing text comes out blank.

## Troubleshooting

The examples below use the creative technologist's documents,
`job-hunting-nika-creative-technologist-*`: a CV, a cover letter and a
code sketchbook, each in one, two and four pages.

**Export one document to PDF.** Give the full name of its folder in
`scripts/`:

```console
$ ./project.sh job-hunting-nika-creative-technologist-cv-onepage pdf
soffice found at: /usr/bin/soffice
python3 found at: /usr/bin/python3
$ pdfinfo build/job-hunting-nika-creative-technologist-cv-onepage.pdf | grep Pages
Pages:           1
```

A second run prints `Skipping build/job-hunting-nika-creative-technologist-cv-onepage.pdf (already exists)`,
keeps the old PDF and exits with 0. After you change a script, clean the
output first:

```sh
./project.sh job-hunting-nika-creative-technologist-cv-onepage pdf clean
```

**Export a whole set to PDF.** `project.sh` takes one project or `all`,
not a prefix: `./project.sh job-hunting-nika-creative-technologist pdf`
prints the usage and exits with 1. Loop over the folders instead:

```sh
for project in scripts/job-hunting-nika-creative-technologist-*/; do
    ./project.sh "$(basename "$project")" pdf
done
```

This writes nine PDFs to `build/` in about 8 seconds. PDFs that already
exist are skipped, so a CV built earlier shows up as `Skipping ...`. Check
that each PDF has the pages its name promises:

```console
$ for f in build/job-hunting-nika-creative-technologist-*.pdf; do echo "$f $(pdfinfo "$f" | awk '/Pages/{print $2}')"; done
build/job-hunting-nika-creative-technologist-code-sketchbook-fourpages.pdf 4
build/job-hunting-nika-creative-technologist-code-sketchbook-onepage.pdf 1
build/job-hunting-nika-creative-technologist-code-sketchbook-twopages.pdf 2
build/job-hunting-nika-creative-technologist-cover-letter-fourpages.pdf 4
build/job-hunting-nika-creative-technologist-cover-letter-onepage.pdf 1
build/job-hunting-nika-creative-technologist-cover-letter-twopages.pdf 2
build/job-hunting-nika-creative-technologist-cv-fourpages.pdf 4
build/job-hunting-nika-creative-technologist-cv-onepage.pdf 1
build/job-hunting-nika-creative-technologist-cv-twopages.pdf 2
```

A wrong count usually means a missing font: LibreOffice replaces it, and
the text wraps differently (see Requirements). `project.sh` names such
fonts before it builds, e.g. `Warning: job-hunting-ines-ui-artist-cv-onepage
names fonts that are not installed: DejaVu Sans Mono`, and builds anyway.
Install the font, clean the output and build again.
[scripts/missing_fonts.py](scripts/missing_fonts.py) reads the fonts from
the project's `DESIGN`.

**Save a whole set as ODT.** Use the same loop with `odf`. The files go to
`odf/`, not `build/`, and end in `.odt`:

```sh
for project in scripts/job-hunting-nika-creative-technologist-*/; do
    ./project.sh "$(basename "$project")" odf
done
ls odf/job-hunting-nika-creative-technologist-*.odt
```

## How it works

```
project.sh ──> scripts/export<format>.py ──> scripts/common.py
                                               │ load_project()
                                               ▼
                         scripts/<project>/<name>.py: <name>() -> flat ODT
                                               │ export()
                                               ▼
                          soffice --headless --convert-to <format>
```

- `project.sh` checks its arguments and runs `scripts/export<format>.py`
  (or `scripts/saveodf.py`) with `PROJECT=<project>`.
- `scripts/common.py` imports the project, calls its function and runs
  LibreOffice with a throwaway profile.
- Each `scripts/export<format>.py` sets the LibreOffice filter of one
  format and its options.
- `scripts/typesetting/` holds the typesetters the projects share, one per
  family: `accounting.py`, `job_hunting.py`, `project_management.py` and
  `card.py`. Accounting and project management are both built on
  `report.py`; `job_hunting.py` and `card.py` use only its XML and text
  helpers.

## Projects

A project is a folder `scripts/<name>-<length>/`, where `<length>` is
`onepage`, `twopages` or `fourpages`:

```
scripts/job-hunting-nika-creative-technologist-cv-onepage/
├── onepage.py       # DESIGN and onepage(), which returns the flat ODT
└── content.py       # the subject and the DOCUMENT: everything it could say
```

The last part of the folder name is also the name of the module and of its
function, so it must be a valid Python name. A project needs nothing
outside its folder except the typesetter of its family: `onepage.py`
starts with `from typesetting.job_hunting import typeset`.

`./project.sh new example-invoice-onepage` starts a project. It makes
`scripts/example-invoice-onepage/` with a minimal `onepage.py` and
`content.py` that build right away (a paragraph and a table, through the
project management typesetter), ready to be turned into the real thing.
The last part of the name sets the length: `twopages`, `fourpages` and
`eightpages` need more content before they fill their pages, and any other
name makes one page.

**Exact page counts.** Every paragraph, entry, table row and chart in
`content.py` has a priority, and the typesetter keeps the most important
ones that fit, in document order. It estimates line wrapping from the
average character width of each font; the project management and
accounting typesetters also simulate the page breaks. The one-, two- and
four-page versions of a document share their content and design, cut to
different lengths.

**Content.** `content.py` defines the subject (`PERSONA`, `PROJECT` or
`BUSINESS`) and the `DOCUMENT`: a title and sections. Each section has a
`kind` and priorities:

| Key | Meaning |
| --- | --- |
| `weight` | priority of its first item (lower is more important) |
| `step` | how much less important each following item is |
| `inner` | the same, for the lines inside an entry |
| `min_pages`, `max_pages` | the lengths the section appears in |

`**bold**` and `*italic*` work in all text.

**Design.** The `DESIGN` dict sets the colours, fonts, density, margins
and the style of the header and headings, and, where a document has them,
the orientation, tables and charts. Body text is 10 pt in every document
(`BODY_SIZE` in `report.py`, or a design's own `body_size`); the density
changes only the space between lines and the size of the title. For every
option, see `stylesheet()` and `Theme` in `scripts/typesetting/report.py`,
or `job_hunting.py` for job hunting.

The projects come in three families of examples, each with three subjects
in three lengths, and a set of cards on programs.

### Accounting

Financial documents of fictional businesses, named
`accounting-<business>-<type>-<document>-<length>`. Each business has a
statement, a transactional document, a form or return, a register or
schedule, and an analysis, each with its own design. The figures are
computed in `content.py`, so statements add up and related documents
agree.

<details>
<summary>3 businesses, 15 documents</summary>

| Business | Type | Documents |
| --- | --- | --- |
| copperline-bicycle-works | bicycle-manufacturing | manufacturing-account, sales-order-confirmation, year-end-close-checklist, product-cost-sheet, capital-investment-appraisal |
| lumen-analytics-saas | software-subscription | cash-flow-statement, order-form, rd-tax-credit-claim, cap-table, burn-and-runway-report |
| tidewear-outdoor-apparel | ecommerce-brand | income-statement-by-channel, credit-note, vat-return, inventory-valuation-report, unit-economics-report |

</details>

The typesetter is the project management one (see below), with additions
for financial statements:

- row styles: `section`, `indent`, `subtotal`, `total` (with a double
  rule), `highlight` and `muted`;
- `min_pages` and `max_pages` on single rows;
- `whole` tables, which are never split;
- borderless tables (`look: "plain"`) for addresses and signatures;
- two more charts: `sankey` for money flows and `gauges` for ratios.

### Job hunting

CVs, cover letters and portfolio pieces of fictional people in the digital
industries, named `job-hunting-<persona>-<job>-<document>-<length>`. Each
persona has a look of its own, from a game's title screen to a shell
prompt.

<details>
<summary>3 personas, 9 documents</summary>

| Persona | Job | Documents |
| --- | --- | --- |
| ines | ui-artist | cv, cover-letter, devlog |
| kai | visualisation-artist | cv, cover-letter, showreel-breakdown |
| nika | creative-technologist | cv, cover-letter, code-sketchbook |

</details>

Section kinds: `text`, `entries`, `bullets`, `tags` and `motto`.

### Project management

Plans, reports and registers of fictional projects, named
`project-management-<project>-<category>-<document>-<length>`. Wide
documents, such as the run of show, are in landscape.

<details>
<summary>3 projects, 15 documents</summary>

| Project | Category | Documents |
| --- | --- | --- |
| lighthouse-indie-game-launch | game-development | milestone-plan, playtest-report, bug-triage-report, launch-marketing-calendar, postmortem |
| mobile-banking-app-relaunch | agile-software | product-roadmap, sprint-review, release-plan, retrospective, okr-scorecard |
| summer-music-festival | event-production | run-of-show, production-budget, crew-roster, ticket-sales-dashboard, post-event-report |

</details>

These projects add `table`, `figure` and `callout` sections. A figure is
one or more charts side by side: `gantt`, `line`, `bars`, `donut`, `risk`,
`heatmap`, `kpis`, `timeline`, `waterfall`, `quadrant`, `progress`,
`board`, `tree`, `funnel` and `chevrons`. Table cells can be coloured with
`badges`, such as a RAG status or RACI letters. A figure's `height` can
depend on the length, e.g. `{1: 150, 2: 170, 4: 190}`.

### Cards

One-page reference cards on running a program without a window, named
`card-<program>-onepage`, for 24 programs: awk, bash, blender, csharp,
docker, ffmpeg, firefox, fluidsynth, gimp, git, godot, haxe, heaps,
inkscape, javascript, libreoffice, libvirt_qemu, node, python3, react,
sed, three, typescript and vim. They describe real programs, so they
carry no "Fictional example" notice.

- **Header:** the title, with the program and its version at the right
  end of its line. Below it, the author's GitHub username, which links to
  their profile, and the day the card was made.
- **Quarters:** the page is cut into four: running the program headless,
  pitfalls and good practices, the headless API, and either the program's
  `<program>-scripts` repository (blender, inkscape, gimp, fluidsynth and
  libreoffice) or recipes, examples tested with the program (the others).
  Each quarter has two or three columns, as the `columns` of the `DESIGN`
  say.
- **Type:** body text is 6 pt and chapter titles 8 pt bold.

`content.py` defines the `SOFTWARE` (name, version, author, the
repository where there is one, and `github`, the author's GitHub
username) and the `DOCUMENT`: a title and four quarters of chapters. Each
chapter has a `title`, a `weight` and `blocks`: `text`, `code`, `terms`
(pairs of a term and its meaning) and `bullets`, in which `` `code` `` and
`**bold**` work. `scripts/typesetting/card.py` puts every block into its
column and leaves out the least important ones that don't fit.

## Tests

```sh
for test in $(find tests/sh -name 'test_*.sh'); do bash "$test"; done   # project.sh
.github/test_per_fix.sh                                         # every fix since 4 December 2026 has a test
python3 -m unittest discover tests/py                            # all Python tests
python3 -m unittest discover tests/py -p 'test_*_the_pages.py' -k cv-onepage  # the page tests of some projects
EXPORTS='job-hunting-*-cv-onepage' python3 -m unittest discover tests/py -p test_exports_are_valid.py
```

The tests are split by language: `tests/sh/` tests `project.sh` with bash,
and `tests/py/` tests the Python scripts and the documents they typeset.
Apart from the export tests, they need only bash and Python's standard
library, and none of them writes into the repository.

### Shell tests

The tests of `project.sh` run it in a temporary sandbox, with a few fake
projects and stand-ins for `python3` and `soffice` (see `tests/sh/lib.sh`
and `tests/sh/fake/`). They typeset nothing and never touch `build/` or
`odf/`.

- `tests/sh/test_project.sh`: `project.sh` rejects bad arguments with its
  usage and exit code 1.
- `tests/sh/test_new.sh`: `project.sh new` makes a valid project from
  `scripts/template.py` and `scripts/template_content.py`, and rejects
  names that can't be a project (see `scripts/name_taken.py`).
- `tests/sh/test_formats.sh`: the formats of `project.sh`, the exporters
  in `scripts/` and this README agree. Every format has an exporter that
  writes its own file, every exporter is listed, the Formats table names
  every format, the count of formats is right, and exactly the image and
  drawing formats go through LibreOffice Draw.
- `tests/sh/test_outputs.sh`: the outputs are named as Usage describes,
  checked through the `clean` commands, including the `.xml` of `docbook`
  and `wordxml` and the `.odt` of `odf`.
- `tests/sh/test_run.sh`: `project.sh` runs the right script, with the
  project in `PROJECT` and `scripts/` first on the `PYTHONPATH`, for one
  project and for `all`, never for the shared typesetters, and from any
  directory. It skips existing outputs, reports a failed export with exit
  code 1, and stops when `soffice` or `python3` is missing.
- `tests/sh/github/test_per_fix/` checks `.github/test_per_fix.sh`, which
  CI runs: every `fix:` commit since 4 December 2026 must change a file
  under `tests/`, the test that failed before the fix. There is one test
  per file, each in a throwaway git repository
  (`tests/sh/helpers/history.sh`).

### Python tests

The Python tests run on plain Python, one test per file in
`tests/py/tests/`, so a failure names the one thing that broke. Run a
single one with e.g.
`python3 -m unittest discover tests/py -p test_no_leftovers.py`. They
build each project as `project.sh` does, in a separate Python process
(`tests/py/build_project.py`), once per run and several at a time (see
`tests/py/documents.py`), so a project that fails to build fails on its
own. The code they share lives next to them in `tests/py/`.

- **Filter settings:** `test_filter_data_types_each_setting_for_libreoffice`
  checks that `filter_data()` gives each filter setting the type
  LibreOffice expects, booleans included, which Python also counts as
  integers.
- **Pages** (`pages.py`), one test per project, so `-k` picks projects:
  - `test_estimate_fills_the_pages`: the typesetter's own estimate fills
    exactly the pages the name promises. It needs no LibreOffice and takes
    a fraction of a second.
  - `test_pdf_has_the_pages` reads the page count of `build/<project>.pdf`,
    the document Writer really produced. It is skipped when the PDF isn't
    built or is older than its scripts.
- **Page simulation** of `report.py`, calibrated against Writer
  (`spacing.py`). Without LibreOffice, the tests check its rules:
  - a paragraph or figure that starts a page has no space before it, as
    in Writer (`test_no_space_before_at_the_top_of_a_page`,
    `test_space_before_after_other_text`,
    `test_a_paragraph_moved_to_a_new_page_loses_its_space_before`);
  - lines have their exact height (`test_lines_have_their_exact_height`);
  - text keeps one line of every page free in case it guesses its line
    breaks wrong, and a figure may use that line
    (`test_text_leaves_the_wrap_reserve_free`,
    `test_a_figure_may_use_the_wrap_reserve`).

  With LibreOffice and pdftotext, `test_repeats_are_as_tall_as_simulated`
  typesets repeated paragraphs, headings, bullets, entries, tags and table
  rows and checks that their distances in the PDF are the simulated ones,
  and `test_headings_that_start_a_page_have_no_space_before` checks that a
  heading at the top of a page has no space above it. CI runs these two in
  the `test-pdf-pages` job.
- **Fonts** (`project_fonts.py`):
  - the typesetters' width tables agree (`test_font_tables_agree`,
    `test_font_widths_are_plausible`, `test_monospaced_fonts`,
    `test_capitals_name_known_fonts`);
  - this README names the license of every font
    (`test_readme_names_every_font_license`);
  - every font a project's `DESIGN` names has widths in its typesetter
    (`test_design_fonts_have_widths`, one test per project);
  - every font is installed (`test_every_font_is_installed`);
  - every built PDF embeds the body and heading fonts of its design, not a
    replacement LibreOffice picked for a missing font
    (`test_pdf_embeds_the_fonts`, one test per project).

  The last two use `fc-list` and `pdffonts` (poppler-utils), and are
  skipped where those, the PDF or, on CI, the fonts are missing.
- **Fiction notices:** `test_examples_say_they_are_fictional` checks that
  the footer of every example project, printed on every page, ends with
  "Fictional example", and `test_real_documents_are_not_marked_fictional`
  that the projects of a real person (`aljazmc-*`) and the cards
  (`card-*`) don't.
- **Documents** (`document_checks.py`), each read from its flat ODT,
  without LibreOffice:
  - it is a text document with a title (the PDF's title) and a language
    (for hyphenation and screen readers)
    (`test_is_a_text_document_with_a_title_and_a_language`);
  - every style, page layout and font it names is defined, since
    LibreOffice quietly replaces a missing one
    (`test_names_only_defined_styles_and_fonts`);
  - its page is A4 or Letter, either way up, with margins that leave room
    for the text (`test_page_is_a4_or_letter_with_room_for_text`);
  - its tables and charts are no wider than the text, and its charts are
    valid SVG inside the document (`test_tables_fit_between_the_margins`,
    `test_charts_fit_and_are_valid_svg`);
  - every build gives the same document
    (`test_builds_the_same_document_every_time`).
- **Readability** (`readability.py`) follows every piece of text to its
  colour, size and what it is printed on (the table cell, the paragraph or
  the page):
  - `test_text_stands_out_from_its_background` asks for a contrast of at
    least 2:1, which catches text that can't be read at all. WCAG AA asks
    for 4.5:1 for body text, which a third of the designs don't reach yet.
  - `test_text_is_big_enough` asks for at least 6 pt.
  - `test_no_leftovers` checks that no paragraph holds an unfilled
    `{placeholder}`, an unformatted `None` or `nan`, a `TODO` or lorem
    ipsum. Code, such as the code on the cards, is left out.
- **Exports** (`export_checks.py`): `test_exports_are_valid` runs every
  export script on a temporary copy of `scripts/` and checks each file by
  what is inside it. The PDF has the pages its name promises, the Writer
  formats (`odf`, `docx`, `doc`, `rtf`, `html`, `epub`, `txt`...) keep the
  document's words and their document type, the images come out at the
  size their script asks for, and the drawings carry the signature of
  their format. It exports the projects shown in `gallery/`, or those that
  `EXPORTS` names (a pattern, or `all`), in about 15 seconds each, and
  needs `soffice` and Pillow. CI runs it on one document in its
  `test-exports` job, and on the gallery once a week. `apng` is skipped
  for its size: LibreOffice's APNG filter ignores the size it is asked
  for. `test_every_format_has_a_check` makes sure no new format goes
  untested.
- **Project names:** `tests/py/tests/new/` checks the names that
  `scripts/name_taken.py` refuses.

### Linting

Lint the code with [ShellCheck](https://www.shellcheck.net/) and
[Ruff](https://docs.astral.sh/ruff/):

```sh
shellcheck project.sh tests/sh/fake/* .github/*.sh
find tests/sh -name '*.sh' -print0 | xargs -0 shellcheck -x
ruff check .
```

### Page counts of built PDFs

`tests/sh/pdf_pages.sh <commit>` builds the PDFs of the documents changed
since that commit and checks with `pdfinfo` that each has the pages its
name promises; without a commit, it checks every project. A change to a
shared typesetter counts as a change to every project that uses it. It
runs LibreOffice and writes to `build/`, so it is not one of the
`test_*.sh` tests.

### Continuous integration

GitHub Actions runs the linters and the tests on every push and pull
request; see [.github/workflows/ci.yml](.github/workflows/ci.yml).

- `test-python` runs the Python tests under
  [coverage.py](https://coverage.readthedocs.io/) (`.github/coverage.sh`),
  in the build processes too, and writes the coverage of the typesetters
  and the shared modules of `scripts/` into its job summary. The content
  of the projects, the exporters and `saveodf.py` are not counted (see
  `.coveragerc`).
- `test-pdf-pages` installs LibreOffice and the fonts, runs `pdf_pages.sh`
  on the documents the push or pull request changed, and checks that their
  PDFs embed the fonts of their designs.
- `test-readme` runs the commands of this README with
  `tests/py/readme_commands.py`: every `sh` block must succeed, and every
  `console` block must print what it shows. A block after
  `<!-- readme: skip -->`, like the one under Usage, is not run, and the
  quick start clones the commit under test instead of GitHub.

### CI on localhost

[act](https://github.com/nektos/act) runs the same jobs on localhost, for
example as the `gh act` extension of the GitHub CLI:

<!-- readme: skip -->
```sh
gh act                    # every job
gh act -j test-python     # one job
```

The jobs that need LibreOffice run in `aljazmc/libreoffice-debian`, the
others in `aljazmc/actions-debian`. Both are pinned by tag and digest in
`.actrc` (`aljazmc/libreoffice-debian:25.2.3.2-20261130` and
`aljazmc/actions-debian:13.8-20261130`); update them there by hand, to a
tag and digest on Docker Hub. On GitHub every job runs on `ubuntu-26.04`,
and the actions are pinned by commit.

## Releases

Every release is a tag `v<major>.<minor>.<patch>`, and CI makes the tags.
Once CI passes on a push to `main`,
[.github/workflows/tag.yml](.github/workflows/tag.yml) asks
[.github/next_version.sh](.github/next_version.sh) for the next version,
based on the [Conventional Commits](https://www.conventionalcommits.org/)
since the last tag:

| Commits since the last tag | Next version |
| --- | --- |
| none, there is no tag yet | `v0.1.0` |
| a `BREAKING CHANGE:` footer or a `type!:` | next major, or next minor before `v1.0.0` |
| a `feat:` | next minor |
| a `fix:` or `perf:` | next patch |
| only `chore:`, `docs:`, `ci:`, `refactor:`, `test:`... | no release |

It then tags the commit and runs
[.github/workflows/release.yml](.github/workflows/release.yml), which:

1. builds the documents of `gallery/` from the tagged commit, in
   [aljazmc/libreoffice-debian](https://hub.docker.com/r/aljazmc/libreoffice-debian),
   pinned by tag and digest, with the LibreOffice 25.2.3.2 of Debian 13
   that the documents are calibrated against;
2. checks that each PDF has the pages its name promises;
3. publishes a GitHub release with those PDFs attached, and with
   `gallery-<tag>.zip` holding them and their previews.

A PDF from a release therefore tells you which version of the typesetters
and of LibreOffice made it. The release notes list the commits since the
last tag by kind (breaking changes, features, fixes and other changes),
and name that LibreOffice
([.github/release_notes.sh](.github/release_notes.sh)). A tag pushed by
hand, such as `v1.0.0` once the typesetters are stable, is released the
same way.

`tests/sh/test_next_version.sh` checks the rules of the table, and
`tests/sh/test_release_notes.sh` the notes, both in a throwaway git
repository.

[.github/gallery.sh](.github/gallery.sh) rebuilds the documents of
`gallery/` from the scripts as they are, and renders the first page of
each as its preview, 600 pixels wide. To add documents, name their
projects, then link them in the Gallery section. It needs `pdftoppm`
(poppler-utils), and `tests/sh/test_gallery.sh` checks it with stand-ins.

[.github/workflows/pages.yml](.github/workflows/pages.yml) publishes the
Gallery section of this README on GitHub Pages, with the PDFs of
`gallery/`, on every push to `main`
([.github/gallery_page.py](.github/gallery_page.py)). It is skipped until
Pages is turned on in the settings of the repository (Settings > Pages >
Source: GitHub Actions).

## License

The scripts are licensed under the [MIT License](LICENSE). The files in
`gallery/` were made with them and are under the same license. The
businesses, people and projects in the example documents are fictional,
and the footer of every page says so.

The scripts drive software and use fonts that are not part of this
repository and have licenses of their own:

- [LibreOffice](https://www.libreoffice.org/about-us/licenses/) is free
  software under the Mozilla Public License, version 2.0, with parts also
  available under the GNU LGPL, version 3 or later. The scripts only run it
  as a separate program. Documents you convert with LibreOffice are yours,
  and its license does not apply to them.
- The fonts are free fonts: the SIL Open Font License (Lato, Liberation,
  Quicksand, Noto Sans Mono), the GUST Font License (TeX Gyre), the
  Bitstream Vera license (DejaVu), the GNU AGPL with a font exception (URW
  base 35: C059, P052, Nimbus Sans, URW Gothic and URW Bookman) and the
  public domain (Tuffy). All of them allow embedding subsets in PDFs and
  other documents, as LibreOffice does.
