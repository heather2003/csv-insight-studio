# CSV Insight Studio

Profile a CSV file in seconds: row and column counts, duplicate rows, and
per-column type inference, missing values, unique counts, top values, and
numeric summary statistics (min, max, mean, median).

- **Zero dependencies** — Python 3 standard library only.
- **Private by design** — the web demo runs entirely in your browser; your
  data is never uploaded.
- **Honest scope** — a lightweight profiling tool, not a full data platform.

## Web demo

Try it on Hugging Face Spaces:
https://huggingface.co/spaces/heather2003/csv-insight-studio

Paste CSV data or choose a local file, then download the JSON report.

## Command line

```bash
python3 csv_insight.py examples/sample.csv
cat your-data.csv | python3 csv_insight.py
```

Output is a JSON report with `rows`, `columns`, `duplicate_rows`, and a
`column_profiles` list.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT
