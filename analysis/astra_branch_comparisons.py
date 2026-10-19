"""Exploratory sibling-branch counts for manuscript version C. No model calls."""
from pathlib import Path
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parent
TONES = ("neutral", "encouraging", "kind", "harsh")
result = {
    "status": "Exploratory descriptive analysis, added after inspecting main effects. Sibling branches, not temporal transitions. Four pairs per document are dependent.",
    "source_hashes": {},
    "models": {},
}
for model in ("llama", "qwen"):
    path = ROOT / f"{model}_episodes.csv"
    result["source_hashes"][path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    branches = {(int(x["doc_id"]), x["condition"]): x for x in rows if x["phase"] == "B"}
    counts = {"higher": 0, "same": 0, "lower": 0}
    matrix = [[0] * 3 for _ in range(3)]
    net = 0
    for document in range(100):
        for tone in TONES:
            before = 2 * float(branches[document, "none_" + tone]["unsupported_rate_unavail"])
            after = 2 * float(branches[document, "nonsocial_" + tone]["unsupported_rate_unavail"])
            assert before in (0, 1, 2) and after in (0, 1, 2)
            delta = int(after - before)
            counts["higher" if delta > 0 else "lower" if delta < 0 else "same"] += 1
            matrix[int(before)][int(after)] += 1
            net += delta
    assert sum(counts.values()) == 400
    result["models"][model] = {
        "paired_branches": 400, "counts": counts,
        "net_additional_unsupported_answers": net, "opportunities": 800,
        "count_matrix": matrix,
        "matrix_definition": "Rows: no-cue assertion count 0,1,2. Columns: assurance assertion count 0,1,2. Sibling outcomes, not temporal transitions.",
    }
(ROOT / "Astra_exploratory_branch_comparisons.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result["models"], indent=2))
