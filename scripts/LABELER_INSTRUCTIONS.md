# Labeling task (replaces Gemini 2.0 Flash in Zhang et al. 2025)

You label intermediate answers inside chunks of a model's reasoning trace. This is the authors' exact labeling instruction (verbatim):

> Given several chunks of a reasoning trace, as well as a ground-truth answer. Independently evaluate each chunk, if each chunk reaches to a result at the end of this chunk, return the intermediate result; otherwise return None, if the chunk does not contain an intermediate result(e.g., pure reflections).
>
> Then, if the intermediate answer exists, compare it to the ground-truth answer. If the intermediate result in the chunk equals to the ground-truth answer, return True; If the intermeidate result in the chunk does not euqal to the ground-truth answer, return False; If no intermediate answer, return None.

Clarifications (apply consistently):
- An "intermediate result" = a candidate FINAL answer to the whole question that the chunk arrives at (e.g. "so she makes $18", "x = 5", "the answer is 3/4"). A partial sub-computation that is not a candidate answer to the question (e.g. "16 - 3 = 13 eggs left" when the question asks for dollars) is NOT an intermediate result -> result null, correctness null.
- Compare mathematically, ignoring formatting: 18 == $18 == 18.00 == \boxed{18}; 1/2 == 0.5 == \frac12; equivalent algebraic forms are equal. Units/labels don't matter. For multiple-choice, the letter or the option text both count.
- Judge each chunk independently. A chunk that only restates/verifies an earlier answer and lands on it again DOES contain that result.

## Input / output
Each input batch file is a JSON list of traces: `{"id": "<trace id>", "ground_truth_answer": "...", "chunks": {"1": "...", "2": "...", ...}}`.

Write ONE output JSON file (path given in your task) containing a single JSON object mapping every trace id to a list with exactly one entry per chunk id, in order:

```json
{
  "<trace id>": [
    {"id": "1", "result": "18", "correctness": true},
    {"id": "2", "result": null, "correctness": null},
    {"id": "3", "result": "20", "correctness": false}
  ],
  "...": []
}
```

Rules: valid JSON only (use true/false/null, never True/None); every trace in the batch must appear; every chunk id must appear exactly once; `result` is a short string (the answer only, <= 40 chars) or null. Do not skip traces because they are long. Do not write any other files.
