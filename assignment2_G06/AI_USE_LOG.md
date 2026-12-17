# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: <Assignment 2>
- Student name: <NUREEN FATINI BINTI ZULKEFLI>
- Matric no: <A24CS0169>
- Group ID: <G06>
- AI level: <2>
- Tools cited: <Anthropic (2026). Claude (Claude Sonnet 5.5). Retrieved 17 December 2026 from https://claude.ai>

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1 (Nureen)

- Date: <17 December 2026, 2:30 pm>
- Tool: <Anthropic (2026). Claude (Claude Sonnet 5.5). Retrieved 17 December 2026 from https://claude.ai>
- Purpose: <explain>
- Prompt: <here are the assignment 2 that i need to do, please guide me as i need to do some part of T1 and T2, also include why it should be like that>
- Output: <Explanation of my share of the tasks (T1 class part, T2), Git commands (clone, config, branch, commit, push), and how to avoid merge conflicts in shared files.>
- Verified by: <Ran the commands myself and checked the branch on GitHub.>
- My change: <Used my own branch name (nureen/t1-t2) and my own name and email.>
- Used in: <Git workflow>

## Entry 2 (Nureen)

- Date: <17 December 2026, 3:00 pm>
- Tool: <Anthropic (2026). Claude (Claude Sonnet 5.5). Retrieved 17 December 2026 from https://claude.ai>
- Purpose: <debug>
- Prompt: <Pasted my own ExpressionDataset code from AI framework(constructor, with_metadata, group_summary) and asked 'check this before i commit'>
- Output: <Found 3 bugs: missing .str before .strip(), checks and saving indented inside the loop, and wrong attribute names (self.table/self.scale/self.log vs self._table/self._scale/self._log). Gave a draft from_raw, properties and matrix.>
- Verified by: <Ran ruff check src>
- My change: < Wrote the constructor, with_metadata and group_summary myself and fixed the bugs found. Used the AI draft for from_raw, properties and matrix with edits (shortened __repr__, added docstrings, fixed a typo in an error message).>
- Used in: <src/a2_expression.py>

<!-- Copy the whole 'Entry' block for each extra interaction: ## Entry 2, ## Entry 3 ... -->
