# Expression Analysis Toolkit (SECB3203 Assignment 2)

> Replace the text in this template. The README must let a stranger install, run and test the
> project with the exact commands below. All data are synthetic teaching data, not experimental data.

## Group

- Group ID: G06
- Members: NORHASLIN BINTI SHARI(A24CS0149)>, NUREEN FATINI BINTI ZULKEFLI(A24CS0169), NUR ALIA AISHAH BINTI NAZRI SAKRI(A24CS0152), HUSNA SAFIYYAH BINTI MUHAMMAD FAROUK(A24CS0083)

## What this project does

This project is about creating a toolkit to clean and analyse gene-expression data using Python, pandas and NumPy. It helps clean messy data by removing duplicate and invalid samples, fixing inconsistent labels and filling in missing values. The ExpressionDataset class makes sure the data is valid and keeps the original data unchanged. The pipeline then processes the data, calculates group summaries, ranks genes and saves six CSV files in the results/ folder.

## Set up

```
python -m venv .venv
<activate command for your system>
pip install -r requirements.txt
```

## Run

The course command is: python src/a2_expression.py data results
Files that appear in results/ :
1. cleaned_expression.csv - expression data after removing duplicates, invalid values and filling in missing values.
2. counts_zscore.csv – Contains the normalised gene-expression counts using z-score, which shows how each gene's values compare across samples.
3. group_summary_batch.csv – Contains the mean, standard deviation and count of gene-expression values grouped by batch.
4. ranking_counts.csv – Contains the ranked genes from the count data based on Welch's t-statistic and log2 fold change.
5. ranking_expression.csv – Contains the ranked genes from the cleaned expression data, comparing treated and control samples.
6. group_summary.csv – Contains the mean, standard deviation and count of gene-expression values grouped by condition (control and treated).

## Test and lint

```
python -m pytest
ruff check src
```

## Our parameters

Our pseudocount, min_cpm, min_samples and top_n are in data/params.json (1.0, 5000, 8, 7).
They are read by main() and passed to the methods; they are not typed into the methods.

## Design
ExpressionDataset follows an immutable design, meaning its original data are never modified when an operation is performed. Methods such as with_metadata(), cpm(), log2(), zscore() and filter_genes() return a new ExpressionDataset instead of changing the existing object. Pandas is used for data cleaning, validation, metadata handling and tabular operations, while NumPy is used for numerical calculations such as normalisation, gene filtering and statistical ranking.

## Results and interpretation

Our full interpretation is in [docs/interpretation.md](docs/interpretation.md). 
In the counts ranking (counts, then filter_genes, cpm and log2, then rank_genes), the top gene is TOP_GENE_NAME, with a log2 fold change of TOP_LOG2FC and a Welch t-statistic of TOP_T_STAT (positive means higher in treated). 
This is a teaching result from synthetic data, not a biological finding.


## Limitations

- **Few samples:** the count matrix has only 4 control and 4 treated samples. A mean of 4 values is unstable, so a large fold change can easily be due to chance.
- **No p-values and no multiple-testing correction:** rank_genes gives only a log2 fold change and a Welch t-statistic. We test many genes at once, so some genes will look extreme by chance, and the ranking cannot tell us which are 
- **Simple cleaning and filtering:** missing values are filled with the gene median, and genes are filtered with fixed CPM thresholds from params.json. Different choices such as the pseudocount could change the ranking.

## Who did what

| Member | Main contributions | Commits |
|---|---|---|
| NORHASLIN | gene_columns(),clean_expression(),export_ranking(), to_csv() | 24 |
| NUREEN FATINI | with_metadata(),group_summary(), ExpressionDataset class, from_raw, properties,_len_,repr_,matrix | 9 |
| NUR ALIA AISHAH | rank_genes(), zscore(), cpm(), T4,T5 test| 5 |
| HUSNA SAFIYYAH | test_a2_expression.py | 5 |

## AI use

See [AI_USE_LOG.md](AI_USE_LOG.md): we used Claude, Microsoft Copilot and ChatGPT to explain concepts and Git steps, review and debug our own code, and draft some methods and tests, and we read, edited and checked everything with ruff, pytest and our own data files before using it.
