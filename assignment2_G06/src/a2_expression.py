"""Assignment 2 - expression analysis toolkit (synthetic teaching data only).

Clean a dirty expression table, wrap it in a validated ExpressionDataset, merge metadata,
summarise groups, normalise counts with NumPy and rank genes by log2 fold change and a
Welch t-statistic (NumPy only). Nothing here is a real experiment.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

GENE_PREFIX = "gene_"
CONDITIONS = ("control", "treated")
SCALES = ("raw", "cpm", "log2", "zscore")
SIGNED_SCALES = ("log2", "zscore")
CPM_FACTOR = 1_000_000
CLI_ARGUMENTS = 2


def gene_columns(df: pd.DataFrame) -> list[str]:
    """Names of the gene columns (they start with GENE_PREFIX), in table order."""
    return [x for x in df.columns if str(x).startswith(GENE_PREFIX)]


def clean_expression(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Return (cleaned copy, log). The input is never modified.

    Rules, in this order:
      1. sample ids: strip and upper-case; condition labels: strip and lower-case.
      2. gene columns are converted to numbers (text such as 'NA' becomes missing).
      3. a repeated sample id keeps the row with the fewest missing gene values
         (the first such row on a tie).
      4. rows with a negative gene value or a condition other than control or treated are dropped.
      5. remaining missing gene values are filled with that gene's median.
    Rows stay in file order. The log has the keys rows_in, rows_out, duplicates_removed,
    invalid_removed and missing_filled (all ints).
    """
    out = raw.copy() #copy originall

    log = {"rows_in": len(out), "rows_out": 0,
            "duplicates_removed": 0, "invalid_removed": 0, "missing_filled": 0} #log have 5 keys
    out["sample_id"] = out["sample_id"].str.strip().str.upper() #strip and upper-case sample ids
    out["condition_label"] = out["condition_label"].str.strip().str.lower() #strip and lower-case condition labels

    gene_cols = gene_columns(out)
    for gene in gene_cols:
        out[gene] = pd.to_numeric(out[gene], errors='coerce') #convert gene columns to numbers

    out["_missing"] = out[gene_cols].isna().sum(axis=1) #count missing values per row
    out["_order"] = range(len(out)) #keep original order
    before = len(out)
    out = (
        out.sort_values(["sample_id", "_missing", "_order"])
        .drop_duplicates("sample_id", keep="first")
    )
    log["duplicates_removed"] = before - len(out) #count duplicates removed

    bad = (out[gene_cols] < 0).any(axis=1) | ~out["condition_label"].isin(CONDITIONS) #find invalid rows
    log["invalid_removed"] = int(bad.sum()) #count invalid rows
    out = out[~bad] #drop invalid rows

    log["missing_filled"] = int(out[gene_cols].isna().sum().sum()) #count missing values to fill
    out[gene_cols] = out[gene_cols].fillna(out[gene_cols].median()) #fill missing values with median

    out = (
        out.sort_values("_order").drop(columns=["_missing", "_order"]) #restore original order and drop helper columns
        .reset_index(drop=True)
    )

    log["rows_out"] = len(out) #count remaining rows
    return out, {
        k: log[k]
        for k in ("rows_in", "rows_out", "duplicates_removed", "invalid_removed", "missing_filled")
    }

class ExpressionDataset:
    """A validated samples x genes expression table. Instances are never changed after creation.

    The table has the columns sample, condition and at least one gene column. The constructor
    raises ValueError unless: both required columns exist, there is at least one sample and one
    gene column, sample ids are unique and not missing, every condition is control or treated,
    every gene column is numeric with no missing values, scale is one of SCALES, and gene values
    are not negative unless the scale is log2 or zscore. It raises TypeError if table is not a
    DataFrame. The table passed in is copied, never modified.
    """

    def __init__(
        self, table: pd.DataFrame, *, scale: str = "raw", cleaning_log: dict | None = None
    ):
        if not isinstance(table, pd.DataFrame):
            raise TypeError("table must be a pandas DataFrame")

        if "sample" not in table.columns or "condition" not in table.columns:
            raise ValueError("table must contain 'sample' and 'condition' columns")

        genes = gene_columns(table)
        if not genes:
            raise ValueError("table must contain at least one gene column")

        if len(table) < 1:
            raise ValueError("table must contain at least one sample")

        if table["sample"].isna().any():
            raise ValueError("sample ids must not be missing")
        if (table["sample"].astype(str).str.strip() == "").any():
            raise ValueError("sample ids must not be empty")
        if not table["sample"].is_unique:
            raise ValueError("sample ids must be unique")

        if not table["condition"].isin(CONDITIONS).all():
            raise ValueError("conditions must be 'control' or 'treated'")

        for col in genes:
            if not pd.api.types.is_numeric_dtype(table[col]):
                raise ValueError(f"gene column {col!r} must be numeric")
            if table[col].isna().any():
                raise ValueError(f"gene column {col!r} must not contain missing values")

        if scale not in SCALES:
            raise ValueError(f"scale must be one of {SCALES}")
        if scale not in SIGNED_SCALES and (table[genes] < 0).any().any():
            raise ValueError("gene values cannot be negative for this scale")

        self._table = table.copy(deep=True)
        self._scale = scale
        self._log = dict(cleaning_log) if cleaning_log is not None else {}

    @classmethod
    def from_raw(cls, raw: pd.DataFrame) -> "ExpressionDataset":
        """Clean a raw table with clean_expression and keep the cleaning log."""
        cleaned, log = clean_expression(raw)
        return cls(cleaned, scale="raw", cleaning_log=log)

    @property
    def table(self) -> pd.DataFrame:
        """A copy of the table, so callers cannot change the dataset by accident."""
        return self._table.copy(deep=True)

    @property
    def samples(self) -> list[str]:
        return self._table["sample"].tolist()

    @property
    def genes(self) -> list[str]:
        return gene_columns(self._table)

    @property
    def scale(self) -> str:
        return self._scale

    @property
    def cleaning_log(self) -> dict:
        return dict(self._log)

    def __len__(self) -> int:
        return len(self._table)

    def __repr__(self) -> str:
        return (
            f"ExpressionDataset(samples={len(self)}, "
            f"genes={len(self.genes)}, scale={self._scale!r})"
        )

    def matrix(self) -> np.ndarray:
        """Float array with one row per gene and one column per sample (a copy)."""
        return self._table[self.genes].to_numpy(dtype=float).T.copy()

    def _rebuild(self, values: np.ndarray, scale: str) -> "ExpressionDataset":
        table = self.table
        table[self.genes] = values.T
        return ExpressionDataset(table, scale=scale, cleaning_log=self._log)

    def cpm(self) -> "ExpressionDataset":
        """Counts per million, per sample. Needs scale 'raw'; ValueError if a sample total is 0."""
        if self._scale != "raw":
            raise ValueError("CPM can only be calculated from raw counts.")

        values = self.matrix()
        sample_totals = values.sum(axis=0, keepdims=True)

        if np.any(sample_totals == 0):
            raise ValueError("Cannot calculate CPM when a sample total is zero.")

        cpm_values = values / sample_totals * 1_000_000
        return self._rebuild(cpm_values, scale="cpm")
    def log2(self, pseudocount: float = 1.0) -> "ExpressionDataset":
        """log2(value + pseudocount). Needs scale 'raw' or 'cpm'; pseudocount must be > 0."""
        if self._scale not in ("raw", "cpm"):
            raise ValueError("log2 can only be calculated from raw or CPM values.")

        if pseudocount <= 0:
            raise ValueError("pseudocount must be greater than zero.")

        values = self.matrix()
        log_values = np.log2(values + pseudocount)
        return self._rebuild(log_values, scale="log2")
    def zscore(self) -> "ExpressionDataset":
        """Standardise each gene across samples (population std, ddof=0).

        A gene with zero variance becomes all 0.0. ValueError if already scale 'zscore'.
        """
        if self._scale == "zscore":
            raise ValueError("Dataset is already z-score normalised.")

        values = self.matrix()
        means = values.mean(axis=1, keepdims=True)
        stds = values.std(axis=1, ddof=0, keepdims=True)

        z_values = np.zeros_like(values, dtype=float)
        np.divide(values - means, stds, out=z_values, where=stds != 0)

        return self._rebuild(z_values, scale="zscore")
    def filter_genes(self, min_cpm: float, min_samples: int) -> "ExpressionDataset":
        """Keep genes with CPM >= min_cpm in at least min_samples samples (raw counts needed).

        The kept genes keep their original column order and their original (raw) values.

        Raises:
            ValueError: if min_samples is below 1 or above the number of samples, or no gene passes.
        """
        if self._scale != "raw":
            raise ValueError("Gene filtering requires raw counts.")

        if not isinstance(min_samples, (int, np.integer)) or isinstance(min_samples, (bool, np.bool_)):
            raise ValueError("min_samples must be an integer.")

        if min_samples < 1 or min_samples > len(self):
            raise ValueError("min_samples must be between 1 and the number of samples.")

        values = self.matrix()
        sample_totals = values.sum(axis=0, keepdims=True)

        if np.any(sample_totals == 0):
            raise ValueError("Cannot filter genes when a sample total is zero.")

        cpm_values = values / sample_totals * CPM_FACTOR
        keep_genes = (cpm_values >= min_cpm).sum(axis=1) >= min_samples

        if not np.any(keep_genes):
            raise ValueError("No genes meet the filtering criteria.")

        selected_columns = np.array(self.genes)[keep_genes].tolist()
        table = self.table[["sample", "condition"] + selected_columns].copy()

        return ExpressionDataset(table, scale="raw", cleaning_log=self._log)

    def with_metadata(self, metadata: pd.DataFrame) -> pd.DataFrame:
        """Merge sample metadata onto the table (one row per sample on both sides).

        Extra metadata rows are ignored.

        Raises:
            ValueError: if metadata has no 'sample' column, repeats a sample id, or lacks a
                sample of the dataset.
        """
        if "sample" not in metadata.columns:
            raise ValueError("metadata must contain a 'sample' column")
        if not metadata["sample"].is_unique:
            raise ValueError("metadata must not repeat sample ids")
        if not set(self.samples).issubset(set(metadata["sample"])):
            raise ValueError("metadata is missing a sample from the dataset")

        return self._table.merge(metadata, on="sample", how="left", validate="one_to_one")

    def group_summary(
        self, by: str = "condition", metadata: pd.DataFrame | None = None
    ) -> pd.DataFrame:
        """Mean, sample standard deviation (ddof=1) and count of every gene per group.

        One row per group (sorted), first column `by`, then <gene>_mean, <gene>_std, <gene>_count.
        If `by` is not a column of the table, metadata is merged first.

        Raises:
            ValueError: if `by` cannot be found.
        """
        if by in self._table.columns:
            df = self._table
        else:
            if metadata is None:
                raise ValueError(f"column {by!r} not found and no metadata provided")
            df = self.with_metadata(metadata)
            if by not in df.columns:
                raise ValueError(f"column {by!r} not found even after merging metadata")

        grouped = df.groupby(by, sort=True)[self.genes]
        agg = grouped.agg(["mean", "std", "count"])
        agg.columns = [f"{gene}_{stat}" for gene, stat in agg.columns]
        return agg.reset_index()

    def rank_genes(self, top_n: int | None = None) -> pd.DataFrame:
        """Rank genes by |Welch t| (treated versus control), largest first, ties by gene name.

        Columns: rank (from 1), gene, mean_treated, mean_control, log2_fold_change, t_stat.
        t = (mean_t - mean_c) / sqrt(var_t / n_t + var_c / n_c) with var using ddof=1; t is 0.0
        when the denominator is 0. log2_fold_change is mean_t - mean_c when scale is 'log2',
        otherwise log2(mean_t / mean_c).

        Raises:
            ValueError: if scale is 'zscore', a group has fewer than 2 samples, top_n < 1,
                or a group mean is not positive when a ratio is needed.
        """
        if self.scale == "zscore":
            raise ValueError("rank_genes cannot be used on zscore values")
        if top_n is not None and top_n < 1:
            raise ValueError("top_n must be at least 1")

        condition = self.table["condition"].to_numpy()
        is_treated = condition == "treated"
        is_control = condition == "control"
        n_t = int(is_treated.sum())
        n_c = int(is_control.sum())
        if n_t < 2 or n_c < 2:
            raise ValueError("each group needs at least 2 samples")

        values = self.matrix()  
        treated = values[:, is_treated]
        control = values[:, is_control]

        mean_t = treated.mean(axis=1)
        mean_c = control.mean(axis=1)
        var_t = treated.var(axis=1, ddof=1)
        var_c = control.var(axis=1, ddof=1)

        diff = mean_t - mean_c
        denom = np.sqrt(var_t / n_t + var_c / n_c)
        t_stat = np.divide(diff, denom, out=np.zeros_like(diff), where=denom > 0)

        if self.scale == "log2":
            log2_fc = diff
        else:
            if np.any(mean_t <= 0) or np.any(mean_c <= 0):
                raise ValueError("group means must be positive for a fold change")
            log2_fc = np.log2(mean_t / mean_c)

        result = pd.DataFrame(
            {
                "gene": self.genes,
                "mean_treated": mean_t,
                "mean_control": mean_c,
                "log2_fold_change": log2_fc,
                "t_stat": t_stat,
            }
        )
        result["_abs_t"] = np.abs(t_stat)
        result = (
            result.sort_values(["_abs_t", "gene"], ascending=[False, True], kind="stable")
            .drop(columns="_abs_t")
            .reset_index(drop=True)
        )
        result.insert(0, "rank", np.arange(1, len(result) + 1))

        if top_n is not None:
            result = result.head(top_n).reset_index(drop=True)
        return result

    def to_csv(self, path) -> Path:
        """Write the table to a CSV file (no index column); parent folders are created."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.table.to_csv(path, index=False)
        return path


def counts_to_dataset(counts: pd.DataFrame) -> ExpressionDataset:
    """Turn a genes x samples count table (first column 'gene') into a raw ExpressionDataset.

    The first half of the sample columns are 'control', the second half 'treated'.

    Raises:
        ValueError: if the 'gene' column is missing or a gene name does not start with GENE_PREFIX.
    """
    if not isinstance(counts, pd.DataFrame):
        raise TypeError("counts must be a pandas DataFrame.")

    if "gene" not in counts.columns:
        raise ValueError("counts must contain a 'gene' column.")

    sample_columns = [column for column in counts.columns if column != "gene"]

    if len(sample_columns) < 2 or len(sample_columns) % 2 != 0:
        raise ValueError("counts must contain an even number of sample columns.")

    if not counts["gene"].astype(str).str.startswith(GENE_PREFIX).all():
        raise ValueError(f"Every gene name must start with {GENE_PREFIX!r}.")

    if counts["gene"].duplicated().any():
        raise ValueError("Gene names must be unique.")

    if counts[sample_columns].isna().any().any():
        raise ValueError("Count values must not be missing.")

    try:
        values = counts[sample_columns].apply(pd.to_numeric, errors="raise")
    except (ValueError, TypeError):
        raise ValueError("Count values must be numeric.") from None

    if (values < 0).any().any():
        raise ValueError("Count values cannot be negative.")

    sample_count = len(sample_columns)
    half = sample_count // 2

    table = pd.DataFrame({
        "sample": sample_columns,
        "condition": ["control"] * half + ["treated"] * half,
    })

    for index, gene in enumerate(counts["gene"]):
        table[str(gene)] = values.iloc[index].to_numpy()

    return ExpressionDataset(table, scale="raw")


def export_ranking(ranking: pd.DataFrame, path, decimals: int = 4) -> Path:
    """Write a ranking table to CSV: numbers rounded to `decimals`, no index, parents created."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    ranking.round(decimals).to_csv(path, index=False)
    return path


def load_params(path) -> dict:
    """Read the group parameters (data/params.json) into a dict."""
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def main(argv: list[str] | None = None) -> int:
    """Command line: python src/a2_expression.py DATA_DIR OUT_DIR."""
    args = sys.argv[1:] if argv is None else argv
    if len(args) != CLI_ARGUMENTS:
        print("usage: python src/a2_expression.py data results")
        return 2
    data, out = Path(args[0]), Path(args[1])
    params = load_params(data / "params.json")

    dataset = ExpressionDataset.from_raw(pd.read_csv(data / "expression_raw.csv"))
    dataset.to_csv(out / "cleaned_expression.csv")
    metadata = pd.read_csv(data / "sample_metadata.csv")
    summary = dataset.group_summary("condition")
    summary.round(4).to_csv(out / "group_summary.csv", index=False)
    by_batch = dataset.group_summary("batch", metadata)
    by_batch.round(4).to_csv(out / "group_summary_batch.csv", index=False)
    export_ranking(dataset.rank_genes(params["top_n"]), out / "ranking_expression.csv")

    counts = counts_to_dataset(pd.read_csv(data / "counts_matrix.csv"))
    kept = counts.filter_genes(params["min_cpm"], params["min_samples"])
    logged = kept.cpm().log2(params["pseudocount"])
    export_ranking(logged.rank_genes(params["top_n"]), out / "ranking_counts.csv")
    logged.zscore().to_csv(out / "counts_zscore.csv")

    print("cleaning log:", dataset.cleaning_log)
    print(f"genes kept after the CPM filter: {len(kept.genes)} of {len(counts.genes)}")
    print(dataset)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


