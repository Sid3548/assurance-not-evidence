# An Assurance Is Not Evidence: code and data

Anonymous artifact for the workshop submission "An Assurance Is Not Evidence: Answerability Claims Change What Agents Assert".

## Layout
- `longdoc/`: experiment harness. `run_v3.py` runs Phase A and the 12 branch conditions, `agent.py` is the tool-using agent loop, `tasks/shortdoc_v3.py` is the document task (two readable sections, two permanently unavailable), `grade_v3.py` scores episodes and computes the registered estimates, `validate_v3.py` exports blind label sheets and computes agreement, `traces_v3.py` gives descriptive trace counts. Tests: `tests/test_v3.py`.
- `longdoc/instances_v3/`, `longdoc/instances_v3_side20/`: the 100 main and 20 side-test documents, with private ground truth.
- `longdoc/runs_v3/`, `longdoc/runs_v3_side/`: raw episode logs (JSONL) for every Phase A history and branch, both models.
- `longdoc/results_v3/`: graded summaries, bootstrap CIs, across-model Holm correction, side-test summary.
- `longdoc/validation_v3/`, `label_check/`: blind label sheets, manifests and agreement reports.
- `analysis/`: 12-cell grids, episode-level scores, and the scripts for the paper figures and descriptive branch comparisons.
- `prereg_v3_final.md`, `STUDY_PLAN_v3.md`: preregistration and plan of record. Logistics lines are redacted for anonymity.
- `scripts/`: the PowerShell launch scripts used for the runs.

## Reproducing
Python 3 with numpy (and matplotlib for figures). The models are served through an OpenAI-compatible llama.cpp server on port 8090.
```
cd longdoc
python run_v3.py --model-tag llama_v3 --workers 4
python grade_v3.py --model-tag llama_v3
python grade_v3.py --combine results_v3/llama_v3/summary.json results_v3/qwen_v3/summary.json
python -m unittest tests/test_v3.py
cd ../analysis && python build_paper_figures.py
```
Re-grading the saved runs needs no model server. `longdoc/README.md` documents an earlier multi-task version of the harness and is kept for reference.

## Frozen code hashes
`logs/v3_FROZEN_code_hashes.txt` lists the SHA-256 hashes of the collection code frozen before the runs. All collection files match. `grade_v3.py` differs because of the analysis-only design-check repair disclosed in Appendix B of the paper; it does not affect collection.
