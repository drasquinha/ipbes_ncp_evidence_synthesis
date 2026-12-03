# NCP literature screening (browser tool)
Static site: host on GitHub Pages (Settings > Pages > deploy from branch) or run locally with `python -m http.server` and open http://localhost:8000.
- Rubrics live in `rubrics/` (list them in `rubrics/rubrics.json`). Edit criteria/exclusions there; each change gets a new version code.
- Keys are pasted in the page and sent only to Anthropic/OpenAI from the browser. Do not commit keys.
- Input: CSV with title + abstract (OpenAlex export, or Web of Science saved as CSV).

## Second screening (extraction)
Section 6 of the page extracts status/trend data for records included in stage 1 into a CSV whose columns are the keys of the curated sheet (plus full paper title, authors, journal).
- `rubrics/extraction_ncp4_climate.json`: field list, definitions and instructions.
- `rubrics/training_examples.json`: few-shot examples built from the curated sheet.
- `rubrics/training_data.csv`: the full curated sheet (45 rows) for reference.
- `make_training.py`: rebuilds the examples from an updated sheet. Add an `abstract` value to the examples for better results.
