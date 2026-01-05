import pandas as pd
from ingest.variant_table_import import load_variant_table, dataframe_to_case_snapshots

def test_load_variant_table_and_snapshots(tmp_path):
    tsv = tmp_path / "variants.tsv"
    tsv.write_text(
        "case_id\tsample_id\ttimepoint_id\tgene\tprotein_change\tvariant_type\tvaf\tcopy_number\n"
        "CASE_1\tS1\tT0\tALK\tG1202R\tSNV\t0.22\t\n"
        "CASE_1\tS1\tT0\tMET\t\tAMP\t\t8\n",
        encoding="utf-8"
    )

    df = load_variant_table(str(tsv), delimiter="\t")
    assert isinstance(df, pd.DataFrame)
    assert set(["case_id", "gene"]).issubset(df.columns)

    snaps = dataframe_to_case_snapshots(df)
    assert len(snaps) == 1
    snap = snaps[0]
    assert snap.identifiers.case_id == "CASE_1"
    assert snap.identifiers.sample_id == "S1"
    assert snap.identifiers.timepoint_id == "T0"

    # Ingest should place ALK variant under alk_variants and MET AMP under bypass_events
    assert any(v.gene == "ALK" for v in snap.genomic.alk_variants)
    assert any(e.gene == "MET" for e in snap.genomic.bypass_events)

def test_dataframe_to_case_snapshots_builds_expected_identity(tmp_path):
    tsv = tmp_path / "variants_one_case.tsv"
    tsv.write_text(
        "study_id\tcase_id\tsample_id\ttimepoint_id\tgene\tprotein_change\tvariant_type\tvaf\n"
        "luad_tcga_pan_can_atlas_2018\tCASE_0002\tSAMPLE_A\tprogression_1\tALK\tL1196M\tSNV\t0.15\n"
    )

    df = load_variant_table(str(tsv))
    snapshots = dataframe_to_case_snapshots(df)

    assert len(snapshots) == 1
    s = snapshots[0]

    assert s.case_id == "CASE_0002"
    assert s.sample_id == "SAMPLE_A"
    assert s.timepoint_id == "progression_1"
    assert s.study_id == "luad_tcga_pan_can_atlas_2018"

    # ALK variant should be captured and normalized
    assert s.genomic is not None
    assert len(s.genomic.alk_variants) == 1
    pv = s.genomic.alk_variants[0]
    # We accept either raw "L1196M" or normalized "p.L1196M" depending on your current normalizer.
    assert "L1196M" in (pv.protein_change or "")
