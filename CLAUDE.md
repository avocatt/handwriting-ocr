# Handwriting OCR

Turns photos of a handwritten daily sales notebook into CSV: a cloud OCR service extracts the text (`src/utils/vision_api.py`), regexes parse it into records (`src/utils/data_processor.py`). README.md has setup and usage.

## Things the code does not show

- Every image processed is a paid OCR API call; do not run `src/main.py` on a folder without an explicit request.
- Credentials come from a service-account JSON file whose path is set in `.env` (see `.env.example`). Never read, print or commit that file or `.env`; this repo is public.
- Notebook images and the CSVs they produce contain real sales data. Keep them out of the repo and out of test fixtures; use made-up text when changing the parser.
- There are no tests. To check a parser change, feed `parse_sales_record()` a sample string in a Python shell.
