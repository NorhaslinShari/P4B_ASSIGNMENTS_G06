# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->
## MEMBER 1
- Course: SECB3203
- Assessment: Assignment 2
- Student name: NORHASLIN BINTI SHARI
- Matric no: A24CS0149
- Group ID: G06
- AI level: 2 
- Tools cited: Microsoft (2026). Microsoft Copilot (GPT-6 reasoning model). Retrieved 18 DECEMBER 2026 from https://copilot.microsoft.com/

## Declaration (tick exactly one)

- [] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1 (Haslin)

- Date: 18 DECEMBER 2026 ( 9:25 PM )
- Tool: Microsoft (2026). Microsoft Copilot (GPT-6 reasoning model). Retrieved 18 DECEMBER 2026 from https://copilot.microsoft.com/
- Purpose: explain
- Prompt: can you explain the data cleaning rules, including sample ID formatting, condition labels, missing values, and duplicate sample IDs?
- Output: AI explained how to use Python and pandas to standardize sample IDs, convert gene expression values into numeric data, and handle missing values.
- Verified by: use pytest, ask friend to review and use lecturer slides as reference 
- My change: accept what ai give hint
- Used in: a2-expression.py

## MEMBER 2
- Student name: NUREEN FATINI BINTI ZULKEFLI
- Matric no: A24CS0169
- Group ID: G06
- AI level: 2
- Tools cited: Anthropic (2026). Claude (Claude Sonnet 5.5). Retrieved 17 December 2026 from https://claude.ai

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1 (Nureen)

- Date: 17 December 2026, 2:30 pm
- Tool: Anthropic (2026). Claude (Claude Sonnet 5.5). Retrieved 17 December 2026 from https://claude.ai
- Purpose: explain
- Prompt: here are the assignment 2 that i need to do, please guide me as i need to do some part of T1 and T2, also include why it should be like that
- Output: Explanation of my share of the tasks (T1 class part, T2), Git commands (clone, config, branch, commit, push), and how to avoid merge conflicts in shared files.
- Verified by: Ran the commands myself and checked the branch on GitHub.
- My change: Used my own branch name (nureen/t1-t2) and my own name and email.
- Used in: Git workflow

## Entry 2 (Nureen)

- Date: 17 December 2026, 3:00 pm
- Tool: Anthropic (2026). Claude (Claude Sonnet 5.5). Retrieved 17 December 2026 from https://claude.ai
- Purpose: debug
- Prompt: Pasted my own ExpressionDataset code from AI framework(constructor, with_metadata, group_summary) and asked 'check this before i commit'
- Output: Found 3 bugs: missing .str before .strip(), checks and saving indented inside the loop, and wrong attribute names (self.table/self.scale/self.log vs self._table/self._scale/self._log). Gave a draft from_raw, properties and matrix.
- Verified by: Ran ruff check src
- My change: Wrote the constructor, with_metadata and group_summary myself and fixed the bugs found. Used the AI draft for from_raw, properties and matrix with edits (shortened __repr__, added docstrings, fixed a typo in an error message).
- Used in: src/a2_expression.py


## MEMBER 3
- Student name: NUR ALIA AISHAH BINTI NAZRI SAKRI
- Matric no: A24CS0152
- Group ID: G06
- AI level: 2
- Tools cited: OpenAI (2026). ChatGPT (GPT-6). Retrieved 18 December 2026 from https://chatgpt.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1 (NUR ALIA AISHAH)

- Date: 18 December 2026, 1:30 am
- Tool: OpenAI (2026). ChatGPT (GPT-6). Retrieved 18 December 2026 from https://chatgpt.com
- Purpose: explain, implement and debug
- Prompt: guide me through my assigned T4 gene-ranking and T5 CSV-export tasks, explain the implementation, help write relevant tests, and guide me through the PowerShell and Git workflow.
- Output: Guidance on implementing Welch t-statistic gene ranking, sorting genes by absolute t-statistic, supporting top_n, testing CSV export functionality, and checking staged Git changes.
- Verified by: Ran the targeted pytest tests. The rank_genes tests passed (4 passed), and the CSV export tests passed (2 passed).
- My change: Implemented the rank_genes functionality and added tests for gene ranking and CSV export. Reviewed the suggested code and ran the tests myself.
- Used in: assignment2_G06/src/a2_expression.py and assignment2_G06/tests/test_visible.py

## MEMBER 4
- Student name: HUSNA SAFIYYAH BINTI MUHAMMAD FAROUK
- Matric no: A24CS0083
- Group ID: G06
- AI level: 2
- Tools cited: OpenAI (2026). ChatGPT (GPT-6). Retrieved 18 December 2026 from https://chatgpt.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1 (Husna Safiyyah)

- Date: 19 December 2026
- Tool: OpenAI (2026). ChatGPT (GPT-6). Retrieved 20 December 2026 from https://chatgpt.com
- Purpose:Understanding data interpretation concepts
- Prompt: Explain what "4 samples per group" means in Question 4. Also asked about the difference between genes and samples because I initially thought the four samples referred to gene_A, gene_B, gene_C and gene_D.
- Output: Explained the difference between genes, samples and groups using examples from my own dataset. Clarified that the counts dataset contains 8 samples, with 4 case samples and 4 control samples.
- Verified by: Checked counts_matrix.csv and sample_metadata.csv to confirm the sample IDs and group assignments.
- My change: Used the explanation to understand the dataset structure and correctly interpret the sample size when discussing the reliability of gene expression results.
- Used in: `docs/interpretation.md`

## Entry 2 (Husna Safiyyah)

- Date: 19 December 2026
- Tool: OpenAI (2026). ChatGPT (GPT-6). Retrieved 20 December 2026 from https://chatgpt.com
- Purpose: Understanding statistical concepts and assignment requirements
- Prompt: Explain the meaning of a large fold change with a small sample size, what a t-statistic represents, why p-values and multiple-testing correction are important, and how sample size affects the reliability of gene rankings. Also asked for clarification on the differences between the cleaned expression dataset and counts dataset.
- Output:Explained the concepts in simple terms with examples related to my project results. Clarified that a large fold change does not automatically prove statistical significance and that a ranking based on fewer samples may be more sensitive to individual observations.
- Verified by: Compared the explanations with ranking_counts.csv, ranking_expression.csv and the sample information in sample_metadata.csv.
- My change:Used the explanations to develop my own understanding and write the interpretation in my own words. Organised the discussion according to the assignment questions and included relevant limitations.
- Used in: docs/interpretation.md

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
