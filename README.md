# One Industry, Two Standards

Local copy of the HKU CCHU9039 project site originally published at [slop-sheets.wixstudio.com/two-standards](https://slop-sheets.wixstudio.com/two-standards).

## Pages

- Home
- First Impressions (Mentimeter embed)
- Quiz
- Laws & NGOs
- Myths
- Two Standards
- Voices (anonymous Google Form)
- Sex Work Q&A
- Sources

## Run locally

```bash
python -m http.server 8765
```

Then open http://localhost:8765

## Rebuild from source embeds

Downloaded HTML embeds live in `raw/`. To regenerate pages:

```bash
python build.py
```
