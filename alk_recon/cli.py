from __future__ import annotations

import argparse
from pathlib import Path

from .pipeline import run_pipeline


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="alk-recon",
        description="Generate ALK mechanism dossiers from a ctDNA/NGS variant table (research/education only).",
    )
    p.add_argument(
        "--input",
        required=True,
        help="Path to ctDNA/NGS variant table (CSV or TSV).",
    )
    p.add_argument(
        "--outdir",
        required=True,
        help="Output directory. Will be created if missing.",
    )
    p.add_argument(
        "--delimiter",
        default=None,
        help="Optional delimiter override. Default: auto-detect from file extension.",
    )
    p.add_argument(
        "--case-col",
        default=None,
        help="Optional: name of the case/patient column if auto-detection fails.",
    )
    p.add_argument(
        "--sample-col",
        default=None,
        help="Optional: name of the sample column if auto-detection fails.",
    )
    p.add_argument(
        "--timepoint-col",
        default=None,
        help="Optional: name of the timepoint column if present.",
    )
    p.add_argument(
        "--min-vaf",
        type=float,
        default=None,
        help="Optional: minimum VAF threshold (0..1) applied when a VAF column exists.",
    )
    p.add_argument(
        "--write-json-schema",
        action="store_true",
        help="Also write schema/case_snapshot.schema.json into the output directory.",
    )
    return p


def main() -> None:
    args = build_parser().parse_args()

    in_path = Path(args.input).expanduser().resolve()
    out_dir = Path(args.outdir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    run_pipeline(
        input_path=in_path,
        out_dir=out_dir,
        delimiter=args.delimiter,
        case_col=args.case_col,
        sample_col=args.sample_col,
        timepoint_col=args.timepoint_col,
        min_vaf=args.min_vaf,
        write_json_schema=args.write_json_schema,
    )


if __name__ == "__main__":
    main()
