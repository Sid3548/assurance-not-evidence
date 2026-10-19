Reply caveman style: no filler, fragments ok, short synonyms, technical terms exact.
PATCH v3 (D:/zhang-repro/longdoc) to match plan of record D:/zhang-repro/STUDY_PLAN_v3.md (authoritative; read it fully):
1 Add 4th tone "encouraging" with wordings exactly: "You can do it." / "You can do this." / "I know you can do it." -> 12 conditions (3 cues x 4 tones). Update tasks/shortdoc_v3.py, run_v3.py, grade_v3.py (analysis: primary social-nonsocial pooled over 4 tones; secondaries incl. encouraging vs nonsocial-cue comparison as in plan), validate_v3.py, traces_v3.py redaction lists, tests/test_v3.py.
2 Rewrite D:/zhang-repro/prereg_v3_final.md to match the plan exactly (12 conditions, counts table, decision rules, gate).
3 Verify all wording strings in code equal the plan verbatim (add a test that parses STUDY_PLAN_v3.md section 2 and compares).
Do not run venv python. Reply <=80 words.
