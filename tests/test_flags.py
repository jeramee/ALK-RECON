from ingest.variant_table_import import load_variant_table, dataframe_to_case_snapshots
from features.apply_features import apply_all_features

def test_feature_flags_compound_and_bypass(tmp_path):
    tsv = tmp_path / "variants.tsv"
    tsv.write_text(
        "case_id\tsample_id\ttimepoint_id\tgene\tprotein_change\tvariant_type\tvaf\tcopy_number\n"
        "CASE_2\tS2\tT0\tALK\tG1202R\tSNV\t0.15\t\n"
        "CASE_2\tS2\tT0\tALK\tL1196M\tSNV\t0.11\t\n"
        "CASE_2\tS2\tT0\tMET\t\tAMP\t\t10\n",
        encoding="utf-8"
    )

    df = load_variant_table(str(tsv), delimiter="\t")
    snap = dataframe_to_case_snapshots(df)[0]
    snap = apply_all_features(snap)

    # ALK flags
    assert snap.features.get("has_G1202R") is True
    assert snap.features.get("has_L1196M") is True
    assert snap.features.get("has_compound_alk_mutations") is True

    # Bypass flag
    assert snap.features.get("has_MET_amp") is True

    # Evidence should include at least the key feature IDs
    evidence_ids = {e.evidence_id for e in snap.evidence}
    assert "F_has_G1202R" in evidence_ids
    assert "F_has_L1196M" in evidence_ids
    assert "F_has_compound_alk_mutations" in evidence_ids
    assert "F_has_MET_amp" in evidence_ids
