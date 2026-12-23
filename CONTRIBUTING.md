# Contributing to libreoffice-scripts

Hello, and thank you for being here! Whether a page came out wrong, you miss a
format or have a document in mind, your help is welcome.

| You want to… | Do this |
| --- | --- |
| Report a bug | Look through the [issues](https://github.com/aljazmc/libreoffice-scripts/issues) first. If it is new, open one with the command you ran, the whole output, what you expected, and your LibreOffice version (`soffice --version`). |
| Suggest an idea | Open an issue before you write the code. Tell us the problem it solves, and we will find the best way together. |
| Add a document | See [Adding a project](#adding-a-project). |
| Add a format | See [Adding a format](#adding-a-format). |
| Improve the docs | Send a pull request right away. Typos count too. |

New to pull requests? You are welcome here. Open yours even if you are unsure
about something, and say what it is: we will sort it out together.

## Making a change

1. Fork the repository and create a branch from `main`, named after the change,
   such as `feat/mobi-export`.
2. Make **one change**. Two fixes are two pull requests.
3. Try it:

   ```sh
   ./project.sh job-hunting-nika-creative-technologist-cv-onepage pdf clean
   ./project.sh job-hunting-nika-creative-technologist-cv-onepage pdf

   ./project.sh job-hunting-ines-ui-artist-cv-onepage test
   shellcheck project.sh
   ruff check .
   ```

   Existing outputs are skipped, so `clean` comes first. You need
   [ShellCheck](https://github.com/koalaman/shellcheck#installing) and
   [Ruff](https://docs.astral.sh/ruff/installation/) for the last two.

4. Commit it as described in [Commits](#commits).
5. Open a pull request against `main`. Say what you changed, why, and how you
   tried it.

## Coding standards

We are easy-going about questions and strict about code. These rules hold for
every change, whoever makes it:

### Python

- **Ruff reports nothing.** `ruff check .` uses the rules in `ruff.toml`. Don't
  add exceptions to make a change pass.
- **Every script stands on its own.** It never imports from another script of
  this repository. If you change a function that others have a copy of, change
  every copy.
- **No new dependencies.** The standard library is enough.
- **Small functions with plain names.** Write a docstring when the name doesn't
  say it all. Put numbers that mean something into constants at the top.

### Shell

- **ShellCheck reports nothing.** Fix what it finds; don't silence it. If it is
  wrong, disable that one check on that one line, with a comment that says why.
- **Quote every expansion**, `"$file"`, and declare the variables of a function
  `local`.
- **Fail loudly.** Say on stderr what went wrong and what to do about it, and
  exit with 1.
- **Indent with four spaces**, in Python too.

### Everywhere

- **Comments say why**, not what. The code already says what.
- **The README stays true.** A change that makes it wrong also corrects it, in
  the same pull request.
- **Never commit outputs.** `build/` and `odf/` are ignored by git for a reason.
  Only `gallery/` holds finished files.

## Adding a project

A document is one folder per length, each with one script named after the
length:

```
scripts/<family>-<subject>-<document>-<length>/<length>.py
```

`<length>` is `onepage`, `twopages` or `fourpages`. Start from a copy of the
document that comes closest, and change these parts of its script:

| Part | What it holds |
| --- | --- |
| `PERSONA`, `PROJECT`, `BUSINESS` or `SOFTWARE` | who or what the document is about |
| `DOCUMENT` | its title and sections, with everything it could say |
| `DESIGN` | its colours, fonts, density and margins |

The typesetter fills the pages with the most important content. You decide what
that is, in every section:

| Key | Meaning |
| --- | --- |
| `weight` | the priority of its first item; lower is more important |
| `step` | how much less important each following item is |
| `inner` | the same, for the lines inside an entry |
| `min_pages`, `max_pages` | the lengths the section appears in |

- **The page count is a promise.** Check it with `pdfinfo build/<project>.pdf`,
  in every length you add. Never shrink the text to make it fit.
- **Only invented people and businesses**, and the footer says so. The cards are
  the exception: they describe real programs.
- **Only free fonts** that may be embedded in a document. List new ones in the
  README.

## Adding a format

1. Copy the exporter that comes closest to `scripts/export<format>.py`, and
   change its last lines: the format and its options.
2. Add the format to `FORMATS` in `project.sh`.
3. Add it to the table of formats in the README, and raise the count in the
   badge and in the introduction.

## Commits

Commit messages follow [Conventional
Commits](https://www.conventionalcommits.org/en/v1.0.0/), **without exception**.
The history is our changelog, so it has to read like one. A pull request with
other messages waits until they are rewritten.

```
<type>(<optional scope>): <what the commit does>
```

| Type | For | Example |
| --- | --- | --- |
| `feat` | a new family of documents, format or option | `feat: warn about fonts that are not installed` |
| `fix` | something that was broken | `fix: keep table rows on one page` |
| `docs` | only documentation | `docs: list the fonts of the documents` |
| `refactor` | code that does the same as before | `refactor: unify the switches of the typesetters` |
| `style` | formatting only | `style: sort the imports` |
| `chore` | example documents, settings and housekeeping | `chore: add three invoices of a bakery` |

1. **Pick the type by what changes for the user**, not by the size of the
   change. `feat` and `fix` are for the tools: `project.sh`, the exporters and
   the typesetters. Example documents are a `chore`, and many of them at once
   are **one** commit, not one each.
2. **Write an order, in lower case, without a full stop**: `add`, not `added` or
   `adds`.
3. **Be specific.** Someone who reads only this line should know what changed.
4. **Keep it to one line** of at most 72 characters. The reasons go into the
   pull request.
5. **One commit, one change.** If you need an "and", you probably need two
   commits.
6. **Name a scope only if it helps**: the project or the format, as in
   `fix(epub): …`.
7. **Mark a breaking change** with `!`, as in `feat!:`, and explain in the pull
   request what people have to do.

| Instead of | Write | Because |
| --- | --- | --- |
| `update epub` | `fix(epub): keep the headings with their text` | It has a type, and says what was wrong. |
| `feat: Added MOBI export.` | `feat: add the mobi format` | An order, in lower case, without a full stop. |
| `feat: add an invoice` | `chore: add an invoice of a bakery` | Example documents don't change what the tools do. |

Got one wrong? `git commit --amend` rewords the last commit, and
`git rebase -i main` the earlier ones.

## Before you open the pull request

- [ ] It builds: I ran `./project.sh <project> <format>` and looked at the result
- [ ] `shellcheck project.sh` and `ruff check .` report nothing
- [ ] No script imports another one, and copies of a function are still the same
- [ ] The README is still true, its tables and counts included
- [ ] No outputs are committed
- [ ] Every commit is a Conventional Commit, on one line

Thank you for taking the time. It makes a difference!
