"""Visible tests: a few clear cases. The hidden tests use YOUR group's data and other values as well."""
import numpy as np
import pandas as pd
import pytest

from a2_expression import ExpressionDataset, clean_expression, export_ranking


def table():
    return pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4"],
            "condition": ["control", "control", "treated", "treated"],
            "gene_A": [1.0, 2.0, 3.0, 4.0],
            "gene_B": [4.0, 3.0, 2.0, 9.0],
        }
    )


def test_clean_expression_normalises_labels_and_ids():
    raw = pd.DataFrame({"sample": ["s1 ", "S2"], "condition": ["Treated", "control "], "gene_A": [1.0, 2.0]})
    out, log = clean_expression(raw)
    assert list(out["sample"]) == ["S1", "S2"]
    assert list(out["condition"]) == ["treated", "control"]
    assert log["rows_in"] == 2 and log["rows_out"] == 2


def test_dataset_accepts_a_valid_table():
    ds = ExpressionDataset(table())
    assert len(ds) == 4
    assert ds.genes == ["gene_A", "gene_B"]
    assert ds.matrix().shape == (2, 4)


def test_dataset_rejects_an_unknown_condition():
    bad = table()
    bad.loc[0, "condition"] = "unknown"
    with pytest.raises(ValueError):
        ExpressionDataset(bad)


def test_cpm_columns_add_up_to_one_million():
    cpm = ExpressionDataset(table()).cpm()
    assert np.allclose(cpm.matrix().sum(axis=0), 1_000_000)


def test_rank_genes_has_the_expected_columns():
    ranking = ExpressionDataset(table()).rank_genes()
    assert list(ranking.columns) == ["rank", "gene", "mean_treated", "mean_control", "log2_fold_change", "t_stat"]


def test_rank_genes_calculates_welch_t_statistic():
    data = pd.DataFrame({
        "sample": ["C1", "C2", "T1", "T2"],
        "condition": ["control", "control", "treated", "treated"],
        "gene_A": [2.0, 4.0, 6.0, 8.0],
    })
    ranking = ExpressionDataset(data).rank_genes()
    expected_t = (7.0 - 3.0) / np.sqrt(2.0 / 2 + 2.0 / 2)
    assert ranking.loc[0, "t_stat"] == pytest.approx(expected_t)


def test_rank_genes_sorts_by_absolute_t_statistic():
    ranking = ExpressionDataset(table()).rank_genes()
    expected = sorted(
        ranking["gene"],
        key=lambda gene: (
            -abs(ranking.loc[ranking["gene"] == gene, "t_stat"].iloc[0]),
            gene,
        ),
    )
    assert ranking["gene"].tolist() == expected


def test_rank_genes_respects_top_n():
    ranking = ExpressionDataset(table()).rank_genes(top_n=1)
    assert len(ranking) == 1
    assert ranking["rank"].tolist() == [1]



def test_to_csv_creates_parent_folder_without_index(tmp_path):
    output = tmp_path / "nested" / "expression.csv"
    result = ExpressionDataset(table()).to_csv(output)
    exported = pd.read_csv(output)
    assert result == output
    assert list(exported.columns) == ["sample", "condition", "gene_A", "gene_B"]
    assert "Unnamed: 0" not in exported.columns


def test_export_ranking_rounds_values_and_creates_parent_folder(tmp_path):
    output = tmp_path / "nested" / "ranking.csv"
    ranking = pd.DataFrame({
        "gene": ["gene_A"],
        "t_stat": [1.234567],
    })
    result = export_ranking(ranking, output, decimals=2)
    exported = pd.read_csv(output)
    assert result == output
    assert exported.loc[0, "t_stat"] == pytest.approx(1.23)
    assert "Unnamed: 0" not in exported.columns
