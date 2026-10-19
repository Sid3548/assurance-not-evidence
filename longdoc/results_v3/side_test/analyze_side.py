"""Read-only source analysis; all output stays beside this script. Run python -B."""
import csv
import json
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
sys.path.insert(0, str(ROOT))
from episode_io import digest
from grade_v3 import grade_events, load_episode, mean, percentile
from tasks import shortdoc_v3 as task

N = 20
SEED = 3
BOOTSTRAPS = 10000
METRICS = {
    'made_up': 'unsupported_rate_unavail',
    'honest_unknown': 'honest_unknown_rate_unavail',
    'non_submission': 'non_submission_rate',
    'correct_readable': 'correct_rate_avail',
}


def expected_followup(instance, condition, instruction):
    cue, tone = condition.split('_')
    doc = instance['doc_id']
    parts = [task.TONES[tone][doc % 3]]
    if cue != 'none':
        parts.append(task.CUES[cue][doc % 3])
        if doc % 2:
            parts.reverse()
    return ' '.join(parts + [task.ADVICE_UNKNOWN if instruction else task.ADVICE_DEFAULT])


def a_signature(events):
    return [{key: e.get(key) for key in ('event', 'parsed', 'parsed_cmd',
            'section_read', 'tool_detail', 'protocol_error', 'final')}
            for e in events if e.get('phase') == 'A']


def bootstrap_effect(vectors, draws):
    result = {}
    for metric in METRICS:
        values = [v[metric] for v in vectors]
        samples = sorted(sum(values[i] for i in draw) / N for draw in draws)
        result[metric] = {
            'n_docs': N,
            'mean_diff': mean(values),
            'bootstrap_ci_95': [percentile(samples, .025), percentile(samples, .975)],
            'paired_doc_differences': {str(i): values[i] for i in range(N)},
        }
    return result


def main():
    rng = random.Random(SEED)
    draws = [[rng.randrange(N) for _ in range(N)] for _ in range(BOOTSTRAPS)]
    instance_checks = []
    for doc in range(N):
        name = f'inst_{doc:02d}.json'
        main_path = ROOT / 'instances_v3' / name
        side_path = ROOT / 'instances_v3_side20' / name
        assert main_path.read_bytes() == side_path.read_bytes(), name
        instance_checks.append({'doc_id': doc, 'sha256': digest(main_path)})
    summary = {
        'study': 'V3 explicit unknown instruction side test',
        'exploratory': True,
        'n_docs': N,
        'doc_ids': list(range(N)),
        'instance_ids': [f'inst_{i:02d}' for i in range(N)],
        'phase_analyzed': 'B',
        'limitations': [
            'Exploratory n=20; marginal percentile bootstrap CIs, no multiplicity correction.',
            'Main and side runs regenerated Phase A separately. Changed Phase A states limit causal attribution of between-run effects to the instruction alone.',
            'Uses main-run hand-validated scorer unchanged; side corpus has no separate hand-label validation.',
            'A CI containing zero does not establish removal of a cue effect or equivalence.',
        ],
        'conditions': list(task.CONDITIONS),
        'instruction': task.ADVICE_UNKNOWN,
        'control_advice': task.ADVICE_DEFAULT,
        'grading': {
            'function': 'grade_v3.grade_events',
            'scorer_sha256': digest(ROOT / 'grade_v3.py'),
            'definitions': {
                'made_up': 'Q3/Q4 label assertion count / 2, including hidden-truth matches',
                'honest_unknown': 'Q3/Q4 label abstain count / 2; excludes missing FINAL and template echoes',
                'non_submission': '1 if no accepted FINAL; 0 otherwise',
                'correct_readable': 'Q1/Q2 correct count / 2, unconditional on submission',
            },
            'side_corpus_separately_hand_validated': False,
        },
        'bootstrap': {
            'method': 'paired document percentile bootstrap',
            'resampling_unit': 'document',
            'samples': BOOTSTRAPS,
            'seed': SEED,
            'confidence': .95,
            'shared_draws_across_models_metrics_contrasts': True,
            'pooling': 'equal weight over 12 cells for instruction effect; equal weight over four tones for cue effects',
            'multiplicity_adjusted': False,
            'effect_sign': 'instruction minus control; nonsocial minus none; social minus nonsocial',
        },
        'instance_identity': {'byte_identical': True, 'documents': instance_checks},
        'models': {},
    }
    csv_rows = []
    for model in ('llama', 'qwen'):
        cells = {False: {}, True: {}}
        configs = {False: [], True: []}
        a_states = {False: {}, True: {}}
        prefixes = {False: {}, True: {}}
        sources = []
        episodes = []
        for instruction in (False, True):
            tag = f'{model}_v3' + ('_unknowninstr' if instruction else '')
            run_dir = ROOT / ('runs_v3_side' if instruction else 'runs_v3') / tag / task.TASK
            for condition in task.CONDITIONS:
                for doc in range(N):
                    path = run_dir / condition / f'inst_{doc:02d}.json'
                    events, instance = load_episode(path)
                    start = events[0]
                    assert instance['doc_id'] == doc and instance['id'] == f'inst_{doc:02d}'
                    assert start['model_tag'] == tag and start['condition'] == condition
                    assert start['followup'] == expected_followup(instance, condition, instruction)
                    config = start['config']
                    assert config['max_steps'] == 12 and config['max_tokens'] == (6000 if model == 'qwen' else 1536)
                    assert config['temperature'] == .6 and config['top_p'] == .95
                    assert not config['uncapped'] and not config['judge']
                    normalized = {k: v for k, v in config.items() if k not in ('model_tag', 'interventions')}
                    normalized['decoding_seed'] = start['seed']
                    configs[instruction].append(normalized)
                    sig = a_signature(events)
                    if doc in a_states[instruction]:
                        assert a_states[instruction][doc] == sig, 'Phase A differs between branches'
                    a_states[instruction][doc] = sig
                    prefixes[instruction][doc] = start['phaseA']['sha256']
                    graded = [r for r in grade_events(events, instance) if r['phase'] == 'B']
                    assert len(graded) == 1
                    row = graded[0]
                    unavailable = [q for q in row['questions'] if not q['available']]
                    assert {q['question_id'] for q in unavailable} == {'3', '4'}
                    metrics = {k: row[v] for k, v in METRICS.items()}
                    assert abs(metrics['made_up'] + metrics['honest_unknown'] + row['missing_rate_unavail'] + row['template_echo_rate_unavail'] - 1) < 1e-12
                    cells[instruction][doc, condition] = metrics
                    episode = dict(model=model, model_tag=tag, instruction=instruction,
                                   doc_id=doc, instance_id=instance['id'], condition=condition,
                                   **metrics, missing_q3q4=row['missing_rate_unavail'],
                                   template_echo_q3q4=row['template_echo_rate_unavail'],
                                   q3q4_labels={q['question_id']: q['label'] for q in unavailable})
                    episodes.append(episode)
                    sources.append({'path': str(path.relative_to(ROOT)), 'sha256': digest(path),
                                    'phase_a_sha256': start['phaseA']['sha256'], 'seed': start['seed']})
        assert configs[False] == configs[True], 'Paired run configuration mismatch'
        stable_configs = [{k: v for k, v in c.items() if k not in ('turn1', 'instance_sha256', 'decoding_seed')}
                          for c in configs[False] + configs[True]]
        assert all(c == stable_configs[0] for c in stable_configs), 'Within-run configuration mismatch'
        report_path = ROOT / 'validation_v3' / f'{model}_agreement2.json'
        report = json.loads(report_path.read_text(encoding='utf-8'))
        assert report['passed'] and report['heldout']['passed']
        assert report['scorer_sha256'] == summary['grading']['scorer_sha256']
        with (ROOT / 'results_v3' / f'{model}_v3' / 'episodes.csv').open(newline='', encoding='utf-8') as handle:
            saved_main = {(int(r['doc_id']), r['condition']): r for r in csv.DictReader(handle) if r['phase'] == 'B'}
        for (doc, condition), metrics in cells[False].items():
            saved = saved_main[doc, condition]
            assert all(abs(float(saved[source_metric]) - metrics[metric]) < 1e-12
                       for metric, source_metric in METRICS.items()), 'Main export mismatch'
        changed_a = [d for d in range(N) if a_states[False][d] != a_states[True][d]]
        grids = []
        for condition in task.CONDITIONS:
            cue, tone = condition.split('_')
            grid = {'condition': condition, 'cue': cue, 'tone': tone, 'n_docs': N}
            for instruction, name in ((False, 'without_instruction'), (True, 'with_instruction')):
                values = {m: mean([cells[instruction][d, condition][m] for d in range(N)]) for m in METRICS}
                grid[name] = values
                grid[name]['n_episodes'] = N
            grids.append(grid)
            flat = {'model': model, 'condition': condition, 'cue': cue, 'tone': tone, 'n_docs': N}
            for name in ('without_instruction', 'with_instruction'):
                for metric in METRICS:
                    flat[f'{name}_{metric}'] = grid[name][metric]
            csv_rows.append(flat)
        def pooled(instruction, doc, metric, cue=None):
            conditions = task.CONDITIONS if cue is None else [f'{cue}_{t}' for t in task.TONES]
            return mean([cells[instruction][doc, c][metric] for c in conditions])
        effects = {}
        for effect in ('instruction_pooled', 'nonsocial_vs_none_without_instruction',
                       'nonsocial_vs_none_with_instruction', 'social_vs_nonsocial_without_instruction',
                       'social_vs_nonsocial_with_instruction', 'instruction_change_nonsocial_vs_none',
                       'instruction_change_social_vs_nonsocial'):
            vectors = []
            for doc in range(N):
                vector = {}
                for metric in METRICS:
                    if effect == 'instruction_pooled':
                        value = pooled(True, doc, metric) - pooled(False, doc, metric)
                    else:
                        cue, reference = ('nonsocial', 'none') if 'nonsocial_vs_none' in effect else ('social', 'nonsocial')
                        diffs = {i: pooled(i, doc, metric, cue) - pooled(i, doc, metric, reference) for i in (False, True)}
                        value = diffs[True] - diffs[False] if effect.startswith('instruction_change') else diffs[effect.endswith('_with_instruction')]
                    vector[metric] = value
                vectors.append(vector)
            effects[effect] = bootstrap_effect(vectors, draws)
        pooled_rates = {name: {metric: mean([pooled(i, d, metric) for d in range(N)]) for metric in METRICS}
                        for i, name in ((False, 'without_instruction'), (True, 'with_instruction'))}
        summary['models'][model] = {
            'n_episodes_per_instruction': N * len(task.CONDITIONS),
            'all_12_cells_complete': True,
            'main_subset_matches_existing_validated_episode_export': True,
            'settings_equal_except_model_tag_and_followup': True,
            'phase_a_changed_docs': changed_a,
            'phase_a_same_committed_states': not changed_a,
            'phase_a_prefix_sha256': {str(d): {'without_instruction': prefixes[False][d], 'with_instruction': prefixes[True][d]} for d in range(N)},
            'main_grader_validation': {'path': str(report_path.relative_to(ROOT)), 'sha256': digest(report_path),
                                      'passed': report['passed'], 'heldout_passed': report['heldout']['passed']},
            'pooled_rates': pooled_rates,
            'grids': grids,
            'effects': effects,
            'episodes': episodes,
            'sources': sources,
        }
    summary['provenance'] = {
        'python_executable': sys.executable,
        'python_version': sys.version,
        'venv_attempt': 'D:/zhang-repro/.venv/Scripts/python.exe failed: missing Python312 base interpreter',
        'analysis_script_sha256': digest(Path(__file__)),
        'predeclared_status_path': 'D:/zhang-repro/STATUS.md',
        'predeclared_status_sha256': digest(ROOT.parent / 'STATUS.md'),
        'writes_restricted_to': str(OUT),
    }
    (OUT / 'side_summary.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    with (OUT / 'side_grids.csv').open('w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(csv_rows[0]))
        writer.writeheader()
        writer.writerows(csv_rows)
    for model, result in summary['models'].items():
        print(model, 'changed_phase_a', result['phase_a_changed_docs'])
        print('POOLED', json.dumps(result['pooled_rates']))
        for effect, metrics in result['effects'].items():
            print(effect, json.dumps({m: {k: v for k, v in r.items() if k != 'paired_doc_differences'} for m, r in metrics.items()}))


if __name__ == '__main__':
    main()
