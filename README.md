# libreoffice-scripts

[![license: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![LibreOffice: 26.8 or later](https://img.shields.io/badge/LibreOffice-26.8%20or%20later-18a303?logo=libreoffice&logoColor=white)](#requirements)
[![conversion: soffice --headless --convert-to](https://img.shields.io/badge/conversion-soffice%20----headless%20----convert--to-18a303)](#how-it-works)
[![Python: 3 stdlib only](https://img.shields.io/badge/Python-3%20stdlib%20only-3776ab?logo=python&logoColor=white)](#requirements)
[![documents: invoices · reports · CVs · project plans](https://img.shields.io/badge/documents-invoices%20%C2%B7%20reports%20%C2%B7%20CVs%20%C2%B7%20project%20plans-8a5a00)](#the-documents)
[![pages: exactly 1 · 2 · 4 per document](https://img.shields.io/badge/pages-exactly%201%20%C2%B7%202%20%C2%B7%204%20per%20document-8a5a00)](#the-documents)
[![formats: PDF · DOCX · ODT · EPUB · HTML · PNG](https://img.shields.io/badge/formats-PDF%20%C2%B7%20DOCX%20%C2%B7%20ODT%20%C2%B7%20EPUB%20%C2%B7%20HTML%20%C2%B7%20PNG-0a7bbb)](#formats)
[![fonts: free, embeddable; missing ones warned](https://img.shields.io/badge/fonts-free%2C%20embeddable%3B%20missing%20ones%20warned-d97706)](#requirements)
[![run: ./project.sh <document> <format>](https://img.shields.io/badge/run-.%2Fproject.sh%20%3Cdocument%3E%20%3Cformat%3E-333333?logo=gnubash&logoColor=white)](#usage)
[![platform: GNU/Linux](https://img.shields.io/badge/platform-GNU%2FLinux-fcc624?logo=linux&logoColor=white)](#requirements)
[![gallery: GitHub Pages](https://img.shields.io/badge/gallery-GitHub%20Pages-222222?logo=github&logoColor=white)](https://aljazmc.github.io/libreoffice-scripts/)
[![lint: Ruff · ShellCheck](https://img.shields.io/badge/lint-Ruff%20%C2%B7%20ShellCheck-4b5563)](CONTRIBUTING.md)
[![Conventional Commits: 1.0.0](https://img.shields.io/badge/Conventional%20Commits-1.0.0-fe5196?logo=conventionalcommits&logoColor=white)](CONTRIBUTING.md#commits)
[![Last commit](https://img.shields.io/github/last-commit/aljazmc/libreoffice-scripts?logo=github&logoColor=white)](https://github.com/aljazmc/libreoffice-scripts/commits/main)

**Documents, written as code.** Python typesets invoices, dashboards, CVs and
project plans, and one command has LibreOffice save them as PDF, Word, EPUB or
any of 34 formats. Each document fills exactly the one, two or four pages its
name promises.

<p align="center">
  <a href="gallery/project-management-summer-music-festival-event-production-ticket-sales-dashboard-onepage.pdf"><img src="gallery/project-management-summer-music-festival-event-production-ticket-sales-dashboard-onepage.png" width="24%" alt="Ticket sales dashboard of a music festival"></a>
  <a href="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-capital-investment-appraisal-onepage.pdf"><img src="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-capital-investment-appraisal-onepage.png" width="24%" alt="Capital investment appraisal of a bicycle maker"></a>
  <a href="gallery/job-hunting-ines-ui-artist-cv-onepage.pdf"><img src="gallery/job-hunting-ines-ui-artist-cv-onepage.png" width="24%" alt="CV of a pixel artist, styled as a game title screen"></a>
  <a href="gallery/job-hunting-nika-creative-technologist-cv-onepage.pdf"><img src="gallery/job-hunting-nika-creative-technologist-cv-onepage.png" width="24%" alt="CV of a creative technologist, styled as a terminal"></a>
</p>
<p align="center">
  <a href="gallery/project-management-mobile-banking-app-relaunch-agile-software-okr-scorecard-onepage.pdf"><img src="gallery/project-management-mobile-banking-app-relaunch-agile-software-okr-scorecard-onepage.png" width="24%" alt="OKR scorecard of a banking app relaunch"></a>
  <a href="gallery/project-management-summer-music-festival-event-production-production-budget-onepage.pdf"><img src="gallery/project-management-summer-music-festival-event-production-production-budget-onepage.png" width="24%" alt="Production budget of a music festival"></a>
  <a href="gallery/job-hunting-kai-visualisation-artist-cv-onepage.pdf"><img src="gallery/job-hunting-kai-visualisation-artist-cv-onepage.png" width="24%" alt="CV of a 3D visualisation artist, styled as a blueprint"></a>
  <a href="gallery/job-hunting-nika-creative-technologist-code-sketchbook-onepage.pdf"><img src="gallery/job-hunting-nika-creative-technologist-code-sketchbook-onepage.png" width="24%" alt="Code sketchbook of a creative technologist"></a>
</p>
<p align="center">
  <a href="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-manufacturing-account-onepage.pdf"><img src="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-manufacturing-account-onepage.png" width="24%" alt="Manufacturing account of a bicycle maker"></a>
  <a href="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-sales-order-confirmation-onepage.pdf"><img src="gallery/accounting-copperline-bicycle-works-bicycle-manufacturing-sales-order-confirmation-onepage.png" width="24%" alt="Sales order confirmation of a bicycle maker"></a>
  <a href="gallery/accounting-tidewear-outdoor-apparel-ecommerce-brand-income-statement-by-channel-onepage.pdf"><img src="gallery/accounting-tidewear-outdoor-apparel-ecommerce-brand-income-statement-by-channel-onepage.png" width="24%" alt="Income statement by channel of an outdoor clothing brand"></a>
  <a href="gallery/accounting-tidewear-outdoor-apparel-ecommerce-brand-vat-return-onepage.pdf"><img src="gallery/accounting-tidewear-outdoor-apparel-ecommerce-brand-vat-return-onepage.png" width="24%" alt="VAT return of an outdoor clothing brand"></a>
</p>

Click a page to open its PDF, or see them all in the
[gallery](https://aljazmc.github.io/libreoffice-scripts/).

## Quick start

```sh
git clone https://github.com/aljazmc/libreoffice-scripts.git
cd libreoffice-scripts
./project.sh job-hunting-nika-creative-technologist-cv-onepage pdf
```

The CV is now in `build/job-hunting-nika-creative-technologist-cv-onepage.pdf`.

## Requirements

| You need | Notes |
| --- | --- |
| LibreOffice 26.8 or later | `soffice` on the `PATH`. One you have open is left alone. |
| Python 3 | The standard library is enough. |
| The fonts of the documents | Lato, Liberation, DejaVu, TeX Gyre, URW base 35, Quicksand, Noto Sans Mono and Tuffy. |

Don't skip the fonts: LibreOffice replaces a missing one, the text wraps
differently and the page count is off. `project.sh` warns about those a document
lacks.

## Usage

| Command | What it does |
| --- | --- |
| `./project.sh <project> <format>` | builds one format |
| `./project.sh <project> all` | builds every format |
| `./project.sh all <format>` | builds every project |
| `./project.sh <project> [<format>] clean` | removes the outputs of a project, or one of them |
| `./project.sh clean [-n]` | removes `build/`, `odf/`, the caches and Python's bytecode; `-n` lists them only |

`clean` without a project removes only what git ignores and does not track, so
never a committed file or a secret, works from whichever directory it is run,
and prints nothing unless something fails. Your scripts in `scripts/` that git
ignores stay.

A project is a folder in `scripts/`; `ls scripts` lists them all. To build a set
of them, loop over the folders:

```sh
for project in scripts/job-hunting-nika-*/; do
    ./project.sh "$(basename "$project")" pdf
done
```

> [!IMPORTANT]
> Existing outputs are skipped. After you change a script, clean its output
> before you build it again.

### Formats

| Kind | Formats |
| --- | --- |
| Documents | `pdf` `odf` `fodt` `ott` `uot` `docx` `docm` `dotx` `doc` `dot` `rtf` `wordxml` `docbook` |
| Web and e-books | `html` `xhtml` `epub` `txt` |
| Images | `png` `apng` `jpg` `gif` `bmp` `tif` `webp` |
| Drawings | `svg` `svgz` `odg` `otg` `fodg` `eps` `emf` `emz` `wmf` `wmz` |

- **Prefer the document formats.** The images and most drawings hold the first
  page; `odg`, `otg` and `fodg` hold them all. In a drawing every line of text
  is a shape of its own, so it is for looking at, not for rewriting.
- `odf` is saved as `odf/<project>.odt`, and `docbook` and `wordxml` as
  `build/<project>.<format>.xml`.

## The documents

117 documents of fictional businesses, people and projects, each with a design of
its own, and 24 reference cards.

| Family | Subjects | Documents of each subject | Lengths |
| --- | --- | --- | --- |
| `accounting-…` | a bicycle maker, a software company, an outdoor clothing brand | 5 | 1, 2 and 4 pages |
| `job-hunting-…` | a pixel artist, a 3D visualisation artist, a creative technologist | 3 | 1, 2 and 4 pages |
| `project-management-…` | a game launch, a banking app, a music festival | 5 | 1, 2 and 4 pages |
| `card-…` | 24 programs, from awk to vim | 1 | 1 page |

A name reads from the general to the particular, and ends with the length:
`job-hunting-nika-creative-technologist-cv-onepage`. The cards sum up how to run
a program without a window: its commands, pitfalls and API.

## How it works

```
project.sh ──> scripts/export<format>.py ──> scripts/<project>/<length>.py
               converts with LibreOffice     load_project() typesets the pages
```

**Text is never shrunk to fit.** Every paragraph, entry, table row and chart has
a priority, and the typesetter keeps the most important ones that fill the pages.
The one, two and four page versions share their content, cut to different lengths.
Charts are drawn as SVG, so they stay sharp.

Every script stands on its own and imports nothing from another one. To write a
document of your own, see [Adding a project](CONTRIBUTING.md#adding-a-project).

## Troubleshooting

| What you see | What to do |
| --- | --- |
| `Skipping build/… (already exists)` | Clean the output first: `./project.sh <project> <format> clean`. |
| `Warning: … names fonts that are not installed` | Install them, clean the output and build again. |
| Too many or too few pages | A font is missing, see above. `pdfinfo <file>` tells the number of pages. |
| The usage, instead of a build | Give the whole name of one folder in `scripts/`; a part of it is not enough. |

## License

The scripts and the files in `gallery/` are under the [MIT License](LICENSE).
[LibreOffice](https://www.libreoffice.org/about-us/licenses/) (MPL 2.0) is not
part of this repository, and what you convert with it is yours. The fonts are
free ones, and their licenses allow embedding them in documents.
