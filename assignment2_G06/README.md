# Expression Analysis Toolkit (SECB3203 Assignment 2)

> Replace the text in this template. The README must let a stranger install, run and test the
> project with the exact commands below. All data are synthetic teaching data, not experimental data.

## Group

- Group ID: G06
- Members: Norhaslin Binti Shari (A24CS0149)>, <full name (matric)>, <full name (matric)>

## What this project does

<Three or four sentences: what the toolkit cleans, what ExpressionDataset guarantees, what the pipeline writes.>

## Set up

```
python -m venv .venv
<activate command for your system>
pip install -r requirements.txt
```

## Run

<Write the exact command. The course command is: python src/a2_expression.py data results>
<List the files that appear in results/ and say what each one contains.>

## Test and lint

```
python -m pytest
ruff check src
```

## Our parameters

Our pseudocount, min_cpm, min_samples and top_n are in data/params.json (<write the values here>).
They are read by main() and passed to the methods; they are not typed into the methods.

## Design

<Two or three sentences: why ExpressionDataset never changes its data, which methods return a new object, and
which parts use NumPy and which use pandas.>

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
| <name> | <files or methods> | <number> |

## AI use

<One sentence: see AI_USE_LOG.md. Say what AI was used for and how you checked it.>
