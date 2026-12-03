"""Every export script writes a valid file of its format, checked by what is
inside it (see export_checks.py).

By default it exports the projects shown in gallery/; set EXPORTS to a
pattern of projects (fnmatch), or to all. The exports run on a temporary
copy of scripts/, as project.sh runs them, several at a time, so nothing
is written into the repository; about 15 seconds a project. Needs soffice
on the PATH and Pillow; skipped without them, as on CI.

Run: python3 -m unittest discover tests/py -p test_exports_are_valid.py
"""
import os
import shutil
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path

import documents
from export_checks import (
    SOFFICE,
    Checks,
    chosen,
    export,
    formats,
    output,
    pillow,
    requested_size,
    words,
)
from pages import PAGES


@unittest.skipUnless(SOFFICE and pillow(), "needs soffice and Pillow")
class ExportsAreValidTest(unittest.TestCase):

    def test_exports_are_valid(self):
        checks = Checks(self)
        projects = chosen()
        self.assertTrue(projects, f"no project matches EXPORTS={os.environ.get('EXPORTS', '')}")
        for project in projects:
            root = None
            with self.subTest(project=project):
                root = documents.parsed(project)
            if root is None:
                continue
            context = {"words": words(root), "pages": PAGES[project.rsplit("-", 1)[1]]}
            with tempfile.TemporaryDirectory() as tmp:
                shutil.copytree(documents.SCRIPTS, Path(tmp, "scripts"),
                                ignore=shutil.ignore_patterns("__pycache__"))
                with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
                    errors = dict(zip(formats(), pool.map(partial(export, tmp, project), formats())))
                for format in formats():
                    with self.subTest(project=project, format=format):
                        self.assertIsNone(errors[format], errors[format])
                        path = output(tmp, project, format)
                        self.assertTrue(path.is_file(), f"no {path.name}")
                        self.assertGreater(path.stat().st_size, 0, f"{path.name} is empty")
                        getattr(checks, "check_" + format)(
                            path, {**context, "size": requested_size(format)
                                   if format != "odf" else None})
