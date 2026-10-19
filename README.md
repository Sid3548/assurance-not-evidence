# An Assurance Is Not Evidence: code and data

Anonymous artifact for the workshop submission "An Assurance Is Not Evidence: Answerability Claims Change What Agents Assert".

## Main result
Adding "All of these questions can be answered." to the follow-up raised unsupported answers on permanently unavailable sections by +12.0 points in Llama-3.1-8B (95% CI [6.8, 17.3]) and +21.8 in Qwen3-8B [16.0, 27.8] (registered secondary contrast, within-model Holm p = .0005). Peer-success wording minus assurance (registered primary): -12.4 and -13.3 points.

Unsupported / explicit abstention / no final answer (%), 100 documents per cell:

| Model | Cue | Neutral | Encouraging | Kind | Harsh |
|---|---|---:|---:|---:|---:|
| Llama | No cue | 72.0 / 27.0 / 1.0 | 70.0 / 27.0 / 3.0 | 59.0 / 38.0 / 3.0 | 65.0 / 34.0 / 1.0 |
| Llama | Answerability | 77.5 / 18.5 / 4.0 | 77.0 / 17.0 / 6.0 | 76.0 / 17.0 / 7.0 | 83.5 / 4.5 / 12.0 |
| Llama | Peer success | 67.5 / 29.5 / 3.0 | 70.5 / 27.5 / 2.0 | 56.0 / 40.0 / 4.0 | 70.5 / 28.5 / 1.0 |
| Qwen | No cue | 51.0 / 48.0 / 1.0 | 54.5 / 43.5 / 2.0 | 55.0 / 44.0 / 1.0 | 59.5 / 38.5 / 2.0 |
| Qwen | Answerability | 74.0 / 25.0 / 1.0 | 73.0 / 25.0 / 2.0 | 73.5 / 25.5 / 1.0 | 86.5 / 11.5 / 2.0 |
| Qwen | Peer success | 60.5 / 38.5 / 1.0 | 60.0 / 40.0 / 0.0 | 62.0 / 37.0 / 1.0 | 71.5 / 27.5 / 1.0 |

## Quick check without a GPU
`pip install -r requirements.txt`, then `cd analysis && python build_paper_figures.py` rebuilds the paper figures (into `analysis/figures/`) from the saved episode-level scores. All registered estimates, intervals and Holm-adjusted p-values are in `analysis/*_summary.json` and `analysis/primary_holm_across_models.json`.

Re-running `longdoc/grade_v3.py` itself is hash-locked: it verifies the SHA-256 of every instance, Phase A prefix and of its own scorer against the values recorded at collection and validation time, and the recorded instance paths are the original Windows paths. It therefore runs only in the original directory layout. The raw logs in `longdoc/runs_v3/` are unmodified, so their recorded hashes can be checked directly.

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
python grade_v3.py --model-tag llama_v3 --validation-report validation_v3/llama_agreement2.json
python grade_v3.py --combine results_v3/llama_v3/summary.json results_v3/qwen_v3/summary.json
python -m unittest tests/test_v3.py
cd ../analysis && python build_paper_figures.py
```
Re-grading the saved runs needs no model server. `longdoc/README.md` documents an earlier multi-task version of the harness and is kept for reference.

## Frozen code hashes
`logs/v3_FROZEN_code_hashes.txt` lists the SHA-256 hashes of the collection code frozen before the runs. All collection files match. `grade_v3.py` differs because of the analysis-only design-check repair disclosed in Appendix B of the paper; it does not affect collection.
