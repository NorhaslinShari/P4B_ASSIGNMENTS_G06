
import numpy as np
import pandas as pd
import pytest
from pandas.testing import assert_frame_equal

from a2_expression import ExpressionDataset, clean_expression


def make_dataset():
    """Create a small valid dataset for testing."""
    table = pd.DataFrame({
        "sample": ["C1", "C2", "T1", "T2"],
        "condition": ["control", "control", "treated", "treated"],
        "gene_A": [1.0, 2.0, 5.0, 6.0],
        "gene_B": [10.0, 12.0, 8.0, 9.0],
        "gene_const": [3.0, 3.0, 3.0, 3.0],
    })
    return table


def test_constructor_rejects_non_dataframe():
    with pytest.raises(TypeError):
        ExpressionDataset([1, 2, 3])


def test_constructor_rejects_missing_required_columns():
    table = pd.DataFrame({
        "sample": ["S1"],
        "gene_A": [10.0],
    })

    with pytest.raises(ValueError):
        ExpressionDataset(table)


def test_constructor_rejects_duplicate_samples():
    table = make_dataset()
    table.loc[1, "sample"] = "C1"

    with pytest.raises(ValueError):
        ExpressionDataset(table)


def test_constructor_rejects_negative_raw_values():
    table = make_dataset()
    table.loc[0, "gene_A"] = -5.0

    with pytest.raises(ValueError):
        ExpressionDataset(table)


def test_constructor_does_not_modify_original_table():
    table = make_dataset()
    original = table.copy(deep=True)

    ExpressionDataset(table)

    assert_frame_equal(table, original)


def test_table_property_returns_a_copy():
    dataset = ExpressionDataset(make_dataset())

    returned_table = dataset.table
    returned_table.loc[0, "gene_A"] = 999.0

    assert dataset.table.loc[0, "gene_A"] == 1.0


def test_matrix_returns_a_copy_with_genes_as_rows():
    dataset = ExpressionDataset(make_dataset())

    matrix = dataset.matrix()

    assert matrix.shape == (3, 4)

    matrix[0, 0] = 999.0

    assert dataset.matrix()[0, 0] == 1.0


def test_log2_transformation_uses_pseudocount():
    dataset = ExpressionDataset(make_dataset())

    logged = dataset.log2(pseudocount=1.0)

    expected = np.log2(np.array([1.0, 2.0, 5.0, 6.0]) + 1.0)

    assert logged.scale == "log2"
    np.testing.assert_allclose(
        logged.matrix()[0],
        expected
    )

    # Original dataset must remain unchanged.
    np.testing.assert_array_equal(
        dataset.matrix()[0],
        [1.0, 2.0, 5.0, 6.0]
    )


def test_cpm_normalization_totals_one_million_per_sample():
    dataset = ExpressionDataset(make_dataset())

    normalized = dataset.cpm()

    assert normalized.scale == "cpm"
    np.testing.assert_allclose(
        normalized.matrix().sum(axis=0),
        [1_000_000.0] * 4
    )


def test_zscore_has_zero_mean_and_handles_constant_gene():
    dataset = ExpressionDataset(make_dataset())

    normalized = dataset.zscore()
    matrix = normalized.matrix()

    assert normalized.scale == "zscore"

    np.testing.assert_allclose(
        matrix.mean(axis=1),
        [0.0, 0.0, 0.0],
        atol=1e-10
    )

    np.testing.assert_allclose(
        matrix[2],
        [0.0, 0.0, 0.0, 0.0]
    )


def test_filter_genes_keeps_only_genes_meeting_threshold():
    table = pd.DataFrame({
        "sample": ["C1", "C2", "T1", "T2"],
        "condition": ["control", "control", "treated", "treated"],
        "gene_A": [90.0, 80.0, 70.0, 60.0],
        "gene_B": [10.0, 20.0, 30.0, 40.0],
    })

    dataset = ExpressionDataset(table)
    filtered = dataset.filter_genes(
        min_cpm=300_000,
        min_samples=3
    )

    assert filtered.genes == ["gene_A"]
    assert filtered.scale == "raw"

    np.testing.assert_array_equal(
        filtered.table["gene_A"],
        [90.0, 80.0, 70.0, 60.0]
    )


def test_rank_genes_matches_expected_top_gene():
    dataset = ExpressionDataset(make_dataset())

    ranking = dataset.rank_genes()

    assert ranking.iloc[0]["gene"] == "gene_A"
    assert ranking.iloc[0]["rank"] == 1

    expected_fold_change = np.log2(5.5 / 1.5)

    assert ranking.iloc[0]["log2_fold_change"] == pytest.approx(
        expected_fold_change
    )


def test_clean_expression_removes_duplicate_and_invalid_rows():
    raw = pd.DataFrame({
        "sample": ["S1", "S1", "S2", "S3"],
        "condition": ["control", "control", "treated", "unknown"],
        "gene_A": [1.0, np.nan, 5.0, 7.0],
        "gene_B": [2.0, 3.0, np.nan, 8.0],
    })

    original = raw.copy(deep=True)

    cleaned, log = clean_expression(raw)

    assert len(cleaned) == 2
    assert log["rows_in"] == 4
    assert log["rows_out"] == 2
    assert log["duplicates_removed"] == 1
    assert log["invalid_removed"] == 1
    assert log["missing_filled"] == 1

    assert cleaned.loc[0, "sample"] == "S1"
    assert cleaned.loc[1, "sample"] == "S2"
    assert cleaned.loc[1, "gene_B"] == pytest.approx(2.0)

    assert_frame_equal(raw, original)
