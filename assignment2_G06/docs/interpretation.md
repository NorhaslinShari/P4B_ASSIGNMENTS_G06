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

The top-ranked gene, gene_13, has a large log2 fold change of 1.7951, indicating higher expression in the treated group compared with the control group. However, this result should be interpreted carefully because the counts dataset contains only four samples per group.

(a) How stable is a mean of 4 values?

A mean calculated from only four samples may not be very stable because each individual value can strongly influence the average. An unusually high or low value may change the mean and affect the calculated fold change. Therefore, the observed difference may not accurately represent the expression pattern of a larger population.

(b) What does the t-statistic add?

The t-statistic provides additional information by measuring the difference between the group means relative to the variation within the groups. A larger absolute t-statistic indicates that the difference between the means is large compared with the observed variation. However, it does not independently prove that the gene is statistically significant.

(c) Why are p-values and correction for many genes not included in this toolkit, and why does that matter?

The toolkit focuses on descriptive gene ranking using fold changes and t-statistics rather than a complete statistical significance-testing procedure. Therefore, it does not calculate p-values or perform multiple-testing correction. This matters because we cannot determine statistical significance or control the false discovery rate when testing many genes. Some genes may appear to have large fold changes due to random variation rather than genuine biological differences.

(d) What would you do next?

I would collect more biological samples to increase the reliability of the results. I would also perform appropriate statistical tests, calculate p-values, apply multiple-testing correction, investigate possible outliers and batch effects, and validate the findings using an independent dataset. These steps would provide stronger evidence before identifying gene_13 as a potential biomarker.

## 5. Two tables, two answers

The cleaned expression table has many more samples per group than the counts table. How should that change how much you trust each ranking?

The cleaned expression dataset contains 39 samples (19 control and 20 treated), while the counts dataset contains only 8 samples (4 control and 4 case). Therefore, I would generally have more confidence in the ranking from the cleaned expression dataset because it uses more samples to calculate the group means and compare gene expression levels.

With a larger sample size, the results are generally less sensitive to individual unusual values, making the ranking potentially more stable and representative. In contrast, the counts dataset has only four samples per group, so one unusually high or low value can strongly influence the mean, fold change and gene ranking. Therefore, its ranking should be interpreted more cautiously.

However, a larger sample size does not automatically guarantee more accurate results. Data quality, batch effects, sample variation and the analysis method can also affect the reliability of the rankings. Overall, I would treat the cleaned expression ranking as potentially more reliable, while considering the counts ranking as preliminary evidence that requires further validation.

## 6. Limits of this work

Name at least two limits (data, method, code) and one thing a reviewer should NOT conclude from your results.

There are several limitations in this analysis. First, the counts dataset has a small sample size, with only four samples per group. This may affect the reliability of the calculated means, fold changes and gene rankings because individual sample values can strongly influence the results.

Second, the toolkit does not calculate p-values or perform multiple-testing correction. Therefore, it cannot determine whether the observed gene expression differences are statistically significant or control the false discovery rate when multiple genes are analysed.

Third, the analysis may also be affected by batch effects and variations between samples, which could influence gene expression measurements and the final rankings.

A reviewer should not conclude that the top-ranked gene, gene_13, is a confirmed biomarker or that it directly causes a biological condition based only on these results. The findings show differences in the available data but require further statistical testing, additional samples and independent validation before stronger conclusions can be made.