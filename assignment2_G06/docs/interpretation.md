# Interpretation - Expression Analysis Toolkit

Run the pipeline on YOUR data first (python src/a2_expression.py data results) and answer from YOUR numbers.
Write in your own words. Short, precise answers (3 to 6 sentences each) are better than long ones.
This file is marked by the lecturer. Group ID: <your group id>

## 1. What the cleaning did

cleaning log: {'rows_in': 41, 'rows_out': 39, 'duplicates_removed': 1, 'invalid_removed': 1, 'missing_filled': 3}
genes kept after the CPM filter: 20 of 20
ExpressionDataset(samples=39, genes=4, scale='raw')

The cleaning decision that could change the results most is how missing values are filled. In this dataset, three missing values were filled, and the replacement values can affect gene expression means and rankings between the treated and control groups. Different methods of filling missing values may produce different results, especially when the dataset has a limited number of samples. Therefore, the imputation method should be selected carefully to avoid introducing bias.

## 2. The cleaned expression table

The gene that differs most between the treated and control groups is gene_B.

The difference is calculated as:

|4.8550-7.7632|=2.9082

Gene	Control mean	Treated mean	Absolute difference
gene_A	6.5947	        7.5100	        0.9153
gene_B	7.7632	        4.8550	        2.9082
gene_C	7.7947	        8.4450	        0.6503
gene_D	5.3368	        7.0200	        1.6832

Based on your earlier group_summary_batch.csv, the sample counts were:
- B1: 14 samples
- B2: 7 samples
- B3: 18 samples
Therefore, the batches are not fully balanced because they contain different numbers of samples.
The next step would be to check the number of control and treated samples in each batch to determine whether batch effects may influence the gene expression results.

## 3. The counts pipeline

The CPM filtering parameters used were min_cpm = 5000 and min_samples = 8.

The pipeline output showed that 20 out of 20 genes were kept after CPM filtering. Therefore, there were 20 genes before filtering and 20 genes after filtering, with no genes removed.

Low-count genes are filtered before ranking because their expression measurements may be unreliable due to noise and sampling variation. Removing these genes reduces unnecessary noise and allows the analysis to focus on genes with sufficient expression for more meaningful comparisons between treated and control groups.

top three genes from results/ranking_counts.csv with log2_fold_change and t_stat:
rank             : 1
gene             : gene_13
mean_treated     : 16.5714
mean_control     : 14.7763
log2_fold_change : 1.7951
t_stat           : 14.488

rank             : 2
gene             : gene_19
mean_treated     : 16.1128
mean_control     : 16.2318
log2_fold_change : -0.1189
t_stat           : -4.0448

rank             : 3
gene             : gene_09
mean_treated     : 16.4714
mean_control     : 16.6159
log2_fold_change : -0.1445
t_stat           : -3.565

In this result, gene_13 has both the largest absolute t-statistic (14.4880) and the largest absolute fold change (1.7951). However, these values can differ because fold change measures the difference between group means, while the t-statistic also considers variation within the groups. Therefore, a gene with a large fold change does not necessarily have the largest t-statistic.

## 4. A large fold change with few samples

Your counts data have only 4 samples per group. Your top gene has a large log2 fold change.
What does that tell you, and what does it NOT tell you? Mention (a) how stable a mean of 4 values is, (b) what the t-statistic adds,
(c) why a p-value and a correction for many genes are not in this toolkit and why that matters, and (d) what you would do next.

## 5. Two tables, two answers

The cleaned expression table has many more samples per group than the counts table. How should that change how much you trust each ranking?

## 6. Limits of this work

Name at least two limits (data, method, code) and one thing a reviewer should NOT conclude from your results.
