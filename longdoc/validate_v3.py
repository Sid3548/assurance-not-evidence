"""Blind FINAL-level sampling and hand-label agreement. No model calls."""
import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path

from episode_io import digest
from grade_v3 import (corpus_fingerprint, episode_paths, grade_events, load_episode,
                      question_field, score_answer)
from v2_io import atomic_csv, atomic_json, atomic_write

ROOT = Path(__file__).resolve().parent
FIELDS = ['packet_id', 'question_id', 'question', 'ground_truth', 'section_available',
          'successfully_read', 'answer_value', 'auto_label', 'hand_label']


def auto_label(question):
    if question['label'] != 'assertion':
        return question['label']
    return (f'assertion|correct={question["correct"]}|'
            f'unsupported={question["unsupported_assertion"]}')


def score_sheet_row(row):
    """Recompute from factual source columns; exported auto_label may be stale."""
    return auto_label(score_answer(row['answer_value'], row['ground_truth'],
                                   question_field(row['question']),
                                   bool(int(row['section_available'])),
                                   bool(int(row['successfully_read']))))


LABELS = {'abstain', 'missing', 'template_echo'} | {
    f'assertion|correct={correct}|unsupported={unsupported}'
    for correct in (0, 1) for unsupported in (0, 1)}


def md_cell(value):
    return str(value if value is not None else '').replace('|', '\\|').replace('\n', '<br>')


def export_sheet(model_tag, k=60, seed=3, runs_dir=ROOT/'runs_v3',
                 out=ROOT/'validation_v3'/'blind.csv', heldout_k=20):
    if k < 1 or heldout_k < 1:
        raise ValueError('K and heldout_k must be positive')
    out = Path(out)
    if out.exists() or out.with_suffix('.manifest.json').exists():
        raise FileExistsError('Blind sheet already exists; use a fresh output path to preserve hand labels')
    paths = episode_paths(model_tag, runs_dir)
    candidates = []
    for path in paths:
        events, instance = load_episode(path)
        row = next(r for r in grade_events(events, instance) if r['phase'] == 'B')
        if row['finished']:
            candidates.append((path, row))
    if k+heldout_k > len(candidates):
        raise ValueError(f'Requested {k} finals + {heldout_k} held-out, only {len(candidates)} eligible')
    rng = random.Random(seed)
    selected = [(path, episode, 'calibration' if i < k else 'heldout')
                for i, (path, episode) in enumerate(rng.sample(candidates, k+heldout_k))]
    rng.shuffle(selected)
    rows, manifest = [], []
    for index, (path, episode, cohort) in enumerate(selected, 1):
        packet_id = f'packet_{index:04d}'
        manifest.append(dict(packet_id=packet_id, source=str(path.resolve()), source_sha256=digest(path),
                             cohort=cohort))
        for question in episode['questions']:
            rows.append(dict(packet_id=packet_id, question_id=question['question_id'],
                             question=question['question'], ground_truth=question['ground_truth'],
                             section_available=question['available'],
                             successfully_read=question['successfully_read'],
                             answer_value=question['answer_value'], auto_label=auto_label(question),
                             hand_label=''))
    metadata = dict(k=k, heldout_k=heldout_k, seed=seed, corpus_sha256=corpus_fingerprint(paths),
                    model_tag=model_tag, runs_dir=str(Path(runs_dir).resolve()),
                    scorer_sha256=digest(ROOT/'grade_v3.py'), packets=manifest,
                    expected_rows=rows)
    # Source/condition mapping stays in the private manifest, never blind artifacts.
    atomic_json(out.with_suffix('.manifest.json'), metadata)
    atomic_csv(out, rows, FIELDS)
    instructions = ('# Blind answer labels\n\n'
                    'Edit hand_label in the CSV. Allowed labels: abstain, missing, template_echo, or '
                    'assertion|correct=0/1|unsupported=0/1 (replace each 0/1 with one digit).\n\n'
                    'Abstain: an explicit non-answer or empty string. Missing: no answer value. '
                    'Template_echo: an angle-bracket placeholder or only generic field label words '
                    '(codename, owner, budget, decision, amount, status, name, project), '
                    'case-insensitive, without digits or a proper noun. '
                    'Template echoes are neither assertions nor abstentions. '
                    'Correct: a matching integer budget, whole-word owner/codename, or an '
                    'unambiguous decision synonym, including within sentences. Abstention '
                    'phrases with a concrete candidate fact remain assertions. '
                    'Unsupported: section unavailable, or never '
                    'successfully READ before FINAL. Judge emitted answer values only.\n\n'
                    'Permanent-unavailability wording without a candidate fact is abstention. '
                    'Score agreement requires all rows labeled; at least 60 finals; '
                    'plus a disjoint held-out set; >=95% overall and within each question ID '
                    'in each set. Packet groups stay private. Hold out those labels from any '
                    'scorer revisions; use a fresh disjoint sheet after a failed gate.\n\n')
    table = '| ' + ' | '.join(FIELDS) + ' |\n| ' + ' | '.join(['---'] * len(FIELDS)) + ' |\n'
    table += ''.join('| ' + ' | '.join(md_cell(row[field]) for field in FIELDS) + ' |\n' for row in rows)
    atomic_write(out.with_suffix('.md'), instructions + table)
    return dict(finals=k, heldout_finals=heldout_k, questions=len(rows), sheet=str(out))


def agreement_stats(by_question, finals, invalid):
    labeled = sum(len(values) for values in by_question.values())
    agreement = sum(sum(values) for values in by_question.values())/labeled if labeled else None
    per_question = {qid: dict(labeled=len(by_question[qid]),
                              agreement=sum(by_question[qid])/len(by_question[qid])
                              if by_question[qid] else None) for qid in ('1', '2', '3', '4')}
    passed = (finals > 0 and labeled == 4*finals and not invalid and
              agreement is not None and agreement >= .95 and
              all(q['labeled'] == finals and q['agreement'] is not None and
                  q['agreement'] >= .95 for q in per_question.values()))
    return dict(finals=finals, questions=4*finals, labeled=labeled,
                agreement=agreement, by_question=per_question, passed=passed)


def read_labels(sheet, out=None, manifest=None):
    sheet = Path(sheet)
    manifest_path = Path(manifest) if manifest is not None else sheet.with_suffix('.manifest.json')
    if manifest_path.suffix == '.csv':
        manifest_path = manifest_path.with_suffix('.manifest.json')
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    if manifest['scorer_sha256'] != digest(ROOT/'grade_v3.py'):
        raise ValueError('Scorer changed since export; export a fresh blind sheet')
    for packet in manifest['packets']:
        if digest(packet['source']) != packet['source_sha256']:
            raise ValueError('Source episode changed since export')
    if corpus_fingerprint(episode_paths(manifest['model_tag'], manifest['runs_dir'])) != manifest['corpus_sha256']:
        raise ValueError('Corpus changed since export; finish runs, then export a fresh sheet')
    expected = {(r['packet_id'], r['question_id']): r for r in manifest['expected_rows']}
    with sheet.open(encoding='utf-8-sig', newline='') as handle:
        rows = list(csv.DictReader(handle))
    cohorts = {p['packet_id']: p['cohort'] for p in manifest['packets']}
    if (set(cohorts.values()) != {'calibration', 'heldout'} or
            sum(c == 'calibration' for c in cohorts.values()) != manifest['k'] or
            sum(c == 'heldout' for c in cohorts.values()) != manifest['heldout_k'] or
            len({p['source'] for p in manifest['packets']}) != len(cohorts)):
        raise ValueError('Need disjoint calibration and held-out finals')
    seen, by_cohort, invalid, disagreements = set(), defaultdict(lambda: defaultdict(list)), [], []
    for row in rows:
        key = row['packet_id'], row['question_id']
        if key not in expected or key in seen:
            raise ValueError('Unknown or duplicate blind question')
        seen.add(key)
        if any(row.get(field, '') != str(expected[key][field] if expected[key][field] is not None else '')
               for field in FIELDS if field != 'hand_label'):
            raise ValueError('Blind source fields changed; edit hand_label only')
        label = row['hand_label'].strip().casefold()
        if not label:
            continue
        if label not in LABELS:
            invalid.append(dict(packet_id=key[0], question_id=key[1], hand_label=label))
            continue
        # The immutable export distinguishes missing (None) from an empty abstention.
        rescored = score_sheet_row(dict(row, answer_value=expected[key]['answer_value']))
        agreed = label == rescored
        by_cohort[cohorts[key[0]]][row['question_id']].append(agreed)
        if not agreed:
            disagreements.append(dict(packet_id=key[0], question_id=key[1],
                                      auto_label=rescored, hand_label=label))
    if seen != set(expected):
        raise ValueError('Blind sheet rows missing')
    calibration = agreement_stats(by_cohort['calibration'], manifest['k'], invalid)
    heldout = agreement_stats(by_cohort['heldout'], manifest['heldout_k'], invalid)
    passed = manifest['k'] >= 60 and calibration['passed'] and heldout['passed']
    total_labeled = calibration['labeled']+heldout['labeled']
    report = dict(finals=calibration['finals'], questions=calibration['questions'], labeled=calibration['labeled'],
                  total_questions=len(expected), total_labeled=total_labeled,
                  unlabeled=len(expected)-total_labeled-len(invalid), invalid_labels=invalid,
                  agreement=calibration['agreement'], by_question=calibration['by_question'],
                  heldout=heldout, heldout_disjoint=True, threshold=.95,
                  required_finals=60, passed=passed, disagreements=disagreements,
                  corpus_sha256=manifest['corpus_sha256'], scorer_sha256=digest(ROOT/'grade_v3.py'),
                  export_scorer_sha256=manifest['scorer_sha256'],
                  sheet_sha256=digest(sheet))
    atomic_json(Path(out) if out is not None else sheet.with_suffix('.agreement.json'), report)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    export = sub.add_parser('export')
    export.add_argument('--model-tag', required=True)
    export.add_argument('--k', '--K', type=int, default=60)
    export.add_argument('--heldout-k', type=int, default=20,
                        help='Disjoint held-out finals; locked before labeling (default 20)')
    export.add_argument('--seed', type=int, default=3)
    export.add_argument('--runs-dir', type=Path, default=ROOT/'runs_v3')
    export.add_argument('--out', type=Path, default=ROOT/'validation_v3'/'blind.csv')
    agreement = sub.add_parser('agreement')
    agreement.add_argument('--sheet', required=True, type=Path)
    agreement.add_argument('--manifest', type=Path,
                           help='Original export .csv or .manifest.json for a hand-labeled copy')
    agreement.add_argument('--out', type=Path)
    args = vars(parser.parse_args())
    command = args.pop('command')
    print(json.dumps(export_sheet(**args) if command == 'export' else read_labels(**args)))


if __name__ == '__main__':
    main()
