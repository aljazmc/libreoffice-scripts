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
| Fonts | Lato, Liberation, DejaVu, TeX Gyre, URW base 35, Quicksand, Noto Sans Mono and Tuffy. LibreOffice replaces a missing font, and the page counts change with it. `project.sh` warns about the fonts of a project that `fc-list` doesn't know before it builds. |

## Usage

```sh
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
It reads the fonts from the `DESIGN` in the project's script.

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
project.sh ──> scripts/export<format>.py
                         │ runs the project's script
                         ▼
   scripts/<project>/<name>.py: load_project() -> flat ODT
                         │ export()
                         ▼
   soffice --headless --convert-to <format>
```

- `project.sh` checks its arguments and runs `scripts/export<format>.py`
  (or `scripts/saveodf.py`) with `PROJECT=<project>`.
- Each `scripts/export<format>.py` runs the project's script and calls its
  `load_project()`, which typesets the document and returns it with the
  output path. Its own `export()` then runs LibreOffice with a throwaway
  profile and the filter of one format and its options.
- Every script stands on its own: the exporters share no module, and a
  project's script holds its content, the typesetter of its family and its
  design. Accounting and project management documents share one
  typesetter, which simulates the page breaks; job hunting documents and
  cards have their own, built on a few of its XML and text helpers. Each
  script holds only the parts of the typesetter it uses.

## Projects

A project is a folder `scripts/<name>-<length>/`, where `<length>` is
`onepage`, `twopages` or `fourpages`:

```
scripts/job-hunting-nika-creative-technologist-cv-onepage/
└── onepage.py       # the content: the subject and the DOCUMENT, everything
                     # it could say; the typesetter of the family; and the
                     # DESIGN and onepage(), which returns the flat ODT
```

The last part of the folder name is also the name of the script and of its
function. A project needs nothing outside its folder: its script stands on
its own, and `python3 scripts/<project>/<length>.py` prints the flat ODT.

**Exact page counts.** Every paragraph, entry, table row and chart in
the content has a priority, and the typesetter keeps the most important
ones that fit, in document order. It estimates line wrapping from the
average character width of each font; the project management and
accounting typesetters also simulate the page breaks. The one-, two- and
four-page versions of a document share their content and design, cut to
different lengths.

**Content.** The content defines the subject (`PERSONA`, `PROJECT` or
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
(`BODY_SIZE` in the typesetter, or a design's own `body_size`); the density
changes only the space between lines and the size of the title. For every
option, see `stylesheet()` and `Theme` in the script of an accounting or a
project management document, or `stylesheet()` in that of a job hunting
document.

The projects come in three families of examples, each with three subjects
in three lengths, and a set of cards on programs.

### Accounting

Financial documents of fictional businesses, named
`accounting-<business>-<type>-<document>-<length>`. Each business has a
statement, a transactional document, a form or return, a register or
schedule, and an analysis, each with its own design. The figures are
computed in the content, so statements add up and related documents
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

The content defines the `SOFTWARE` (name, version, author, the
repository where there is one, and `github`, the author's GitHub
username) and the `DOCUMENT`: a title and four quarters of chapters. Each
chapter has a `title`, a `weight` and `blocks`: `text`, `code`, `terms`
(pairs of a term and its meaning) and `bullets`, in which `` `code` `` and
`**bold**` work. The typesetter of the cards puts every block into its
column and leaves out the least important ones that don't fit.

## Lint

Lint the code with [ShellCheck](https://www.shellcheck.net/) and
[Ruff](https://docs.astral.sh/ruff/):

```sh
shellcheck project.sh .github/*.sh
ruff check .
```

GitHub Actions runs the linters on every push and pull request; see
[.github/workflows/ci.yml](.github/workflows/ci.yml). Once a week it builds
every document as PDF, and exports the documents of the gallery to every
format; see [.github/workflows/build.yml](.github/workflows/build.yml).

### CI on localhost

[act](https://github.com/nektos/act) runs the same jobs on localhost, for
example as the `gh act` extension of the GitHub CLI:

```sh
gh act                    # every job
gh act -j lint-ruff       # one job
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

[.github/gallery.sh](.github/gallery.sh) rebuilds the documents of
`gallery/` from the scripts as they are, and renders the first page of
each as its preview, 600 pixels wide. To add documents, name their
projects, then link them in the Gallery section. It needs `pdftoppm`
(poppler-utils).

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
