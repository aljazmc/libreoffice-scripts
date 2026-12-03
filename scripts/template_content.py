"""The project and everything the document could say. The typesetting keeps
what fits into the pages, the most important (lowest weight) first."""

PROJECT = {
    "name": "Example project",
    "author": "Example author",
}

DOCUMENT = {
    "title": "Example document",
    "subtitle": "A starting point for a new document",
    "sections": [
        {"heading": "Summary", "kind": "text", "weight": 0.1, "step": 0.1,
         "paragraphs": ["A paragraph, with **bold** and *italic* text."]},
        {"heading": "Costs", "kind": "table", "weight": 0.2,
         "columns": [("Item", 3), ("Cost", 1, "end")],
         "rows": [["Design", "1,200"],
                  ["Printing", "800"],
                  {"cells": ["Total", "2,000"], "style": "total"}]},
    ],
}
