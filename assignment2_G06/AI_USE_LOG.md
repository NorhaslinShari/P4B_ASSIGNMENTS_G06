# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->
## MEMBER 1
- Course: SECB3203
- Assessment: Assignment 2
- Student name: NORHASLIN BINTI SHARI
- Matric no: A24CS0149
- Group ID: G06
- AI level: 2 
- Tools cited: <UTM format, e.g. OpenAI (2026). ChatGPT (GPT-5). Retrieved 12 October 2026 from https://chat.openai.com>

## Declaration (tick exactly one)

- [/] NIL RETURN: I did not use any generative AI tool for this assessment.
- [ ] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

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
<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
