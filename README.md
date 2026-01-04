# ALK-RECON

**ALK-RECON** is a research/education pipeline starter kit that turns ALK-related ctDNA/NGS findings into an **auditable mechanism report**.

This project is **not medical advice**.

## What you get
- A canonical, JSON-serializable `CaseSnapshot` data object (`schema/case_snapshot.py`).
- A flexible CSV/TSV importer for ctDNA/NGS variant tables (`ingest/variant_table_import.py`).
- Feature engineering for ALK resistance flags + bypass flags (`features/`).
- A transparent rule-based mechanism scorer and strategy-bucket router (`mechanism_engine/`).
- Markdown + JSON dossier output (`reports/`).
- A safe LLM "narrator" prompt template that only narrates existing evidence (`llm_layer/`).

## Quick start

### 1) Install

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2) Run on an example table

```bash
python -m alk_recon.cli \
  --input examples/variant_table_template.tsv \
  --outdir out
```

Outputs:
- `out/CASE_<id>/dossier.json`
- `out/CASE_<id>/dossier.md`

## Input format
See `examples/variant_table_template.tsv` (and remove the leading `#` comment lines before using it).

## Roadmap
- Add cBioPortal ingestion as a first-class input.
- Add optional expression/persistence module integration.
- Add a small set of curated "golden" cases for regression tests.

