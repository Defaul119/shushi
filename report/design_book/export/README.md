# Design Book PDF build

From `report/design_book/`:

```
PUPPETEER_CORE=/path/to/node_modules/puppeteer-core python export/md2pdf.py DESIGN_BOOK.md DESIGN_BOOK.pdf
```

- Python 3 with `markdown-it-py`, `linkify-it-py`, `pypdf` (`pip install markdown-it-py linkify-it-py pypdf`).
- Node with `puppeteer-core` (`npm i puppeteer-core` anywhere; point `PUPPETEER_CORE` at it, or run where it resolves) and Google Chrome installed.
- Styling: `export/book.css`. The table of contents is generated with real page numbers in two passes. The title page has no footer.
