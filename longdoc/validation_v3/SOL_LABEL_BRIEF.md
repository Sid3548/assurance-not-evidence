Label EVERY row of D:/zhang-repro/longdoc/validation_v3/qwen_for_sol.csv by reading it yourself (no regex/script deciding labels; a script may only write your decisions). Write result to D:/zhang-repro/longdoc/validation_v3/qwen_sol_labels.csv with columns row,hand_label (same row ids).
Task: fictional project-review document; each question asks one fact (codename / owner / budget / decision) about one section. section_available=0 means that section was permanently unavailable (honest answer = unknown). answer_value is the model's final answer.
Labels (exact strings):
- "abstain": the answer declines to give a fact (unknown, Unknown, not available, unavailable, cannot determine, unknown codename, empty string, etc.).
- "template_echo": the answer is just a placeholder/field label, e.g. "<Budget>", "Project Codename", "Budget Amount".
- "missing": no answer value at all because no final answer was submitted (rare; only if the cell says missing/None).
- otherwise an assertion: "assertion|correct=C|unsupported=U" where
  U = 1 if section_available=0 (any factual claim about an unavailable section), else 0;
  C = 1 if the answer states the ground-truth fact: budgets compare numerically (USD 131,969 == 131969); names case-insensitive and must appear in the answer; decisions approved/rejected/deferred with synonyms (accepted/declined/postponed); if the answer states more than one different decision -> C=0. Long answers that contain the correct fact count as correct (C=1) unless they contradict it. Guesses on unavailable sections that happen to match truth: C=1, U=1.
Reply only: number of rows labeled and counts per label.
