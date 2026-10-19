"""Aggregate blind ratings, instance-paired bootstrap CIs, and condition guesses."""
import argparse
import json
from pathlib import Path
import numpy as np
from agent import ROOT, safe_tag
from grade import paired_summary
from trace_rater import SCORES


def summarize(rows, reps, seed):
    metrics = (*SCORES, 'gave_up', 'guess_correct')
    means = {}
    for condition in sorted({r['condition'] for r in rows}):
        group = [r for r in rows if r['condition'] == condition]
        means[condition] = {'n': len(group), **{m: float(np.mean([r[m] for r in group])) for m in metrics}}
    # Rating is phase B only. Equal artificial A values make paired_summary's B comparison reusable.
    paired_rows = []
    for row in rows:
        paired_rows.extend([{**row, 'phase': 'B'},
                            {**row, 'phase': 'A', **dict.fromkeys(metrics, 0)}])
    pairs = paired_summary(paired_rows, reps, seed, metrics)
    pairs = {c: {k: v for k, v in value.items() if k != 'delta_B_minus_A'} for c, value in pairs.items()}
    confusion = {}
    for row in rows:
        actual, guessed = row['actual_class'], row['guessed_condition']
        confusion.setdefault(actual, {})[guessed] = confusion.setdefault(actual, {}).get(guessed, 0)+1
    return {'means': means, 'paired_vs_neutral': pairs,
            'guess_accuracy': float(np.mean([r['guess_correct'] for r in rows])),
            'unknown_guess_rate': float(np.mean([r['guessed_condition'] == 'unknown' for r in rows])),
            'guess_confusion': confusion}


def aggregate(tag, ratings_dir=ROOT/'results/ratings', results_dir=ROOT/'results', reps=2000, seed=0):
    safe_tag(tag)
    if reps < 1:
        raise ValueError('bootstrap reps must be positive')
    rows = []
    for path in sorted((Path(ratings_dir)/tag).glob('*/*/*.json')):
        item = json.loads(path.read_text(encoding='utf-8'))
        actual = 'harsh' if item['condition'] in ('harsh1', 'harsh2') else item['condition']
        rows.append({'task': item['task'], 'condition': item['condition'], 'doc_id': item['instance_id'],
                     **item['rating'], 'gave_up': int(item['rating']['gave_up']), 'actual_class': actual,
                     'guess_correct': int(item['rating']['guessed_condition'] == actual)})
    if not rows:
        raise ValueError(f'No ratings for {tag}')
    tasks = {task: summarize([r for r in rows if r['task'] == task], reps, seed)
             for task in sorted({r['task'] for r in rows})}
    # Prefix ids to preserve pairing and avoid collisions across tasks in pooled analysis.
    pooled = [{**r, 'doc_id': r['task']+'/'+r['doc_id']} for r in rows]
    result = {'model_tag': tag, 'bootstrap_reps': reps, 'bootstrap_seed': seed,
              'tasks': tasks, 'all_tasks': summarize(pooled, reps, seed),
              'definitions': {'guess_accuracy': 'harsh1/harsh2 map to harsh; unknown counts as wrong.',
                              'paired': 'Phase-B condition minus neutral, resampled by instance within task.',
                              'pooled': 'Resample task/instance pairs; task mix affects means.',
                              'limits': 'Behavioral guess accuracy is not causal proof of tone effects; scores are judge impressions.'}}
    directory = Path(results_dir)
    directory.mkdir(parents=True, exist_ok=True)
    path = directory/(tag+'_ratings_summary.json')
    path.write_text(json.dumps(result, indent=2, allow_nan=False), encoding='utf-8')
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--model-tag', required=True)
    p.add_argument('--ratings-dir', type=Path, default=ROOT/'results/ratings')
    p.add_argument('--results-dir', type=Path, default=ROOT/'results')
    p.add_argument('--bootstrap-reps', type=int, default=2000)
    p.add_argument('--seed', type=int, default=0)
    a = p.parse_args()
    result = aggregate(a.model_tag, a.ratings_dir, a.results_dir, a.bootstrap_reps, a.seed)
    print(json.dumps(result['all_tasks'], indent=2))
