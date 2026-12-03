"""The Python tests, one test a file. unittest discover finds them here, as a
package, and puts tests/py first on sys.path, so they import the helpers
there: documents, pages, project_fonts, typesetters and the others.

Run all: python3 -m unittest discover tests/py
Run one: python3 -m unittest discover tests/py -p test_no_leftovers.py
"""
