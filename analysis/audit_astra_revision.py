"""Check the current v3 exports used in the Astra manuscript; no model calls."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / '2_RESULTS'
LABELS = ROOT / '3_LABEL_CHECK'
TONES = ('neutral', 'encouraging', 'kind', 'harsh')
CUES = ('none', 'nonsocial', 'social')
CONDITIONS = [f'{c}_{t}' for c in CUES for t in TONES]

def load(path):
    return json.loads(path.read_text())

def rows(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def avg(xs):
    xs = list(xs)
    return sum(xs) / len(xs)

def check(a, b):
    assert abs(float(a)-float(b)) < 1e-9, (a,b)

def holm(ps):
    out, bound = {}, 0
    for i,k in enumerate(sorted(ps,key=ps.get)):
        bound = max(bound,min(1,(len(ps)-i)*ps[k]))
        out[k] = bound
    return out

audit = {'date':'2026-10-05', 'models':{}, 'source_hashes':{},
         'scope':'Verify saved aggregates, contrast point estimates, Holm arithmetic, and label/hash consistency. No raw regrading or resampling rerun.'}
summaries = {}
for model in ('llama','qwen'):
    inputs=[RESULTS/f'{model}_episodes.csv',RESULTS/f'{model}_summary.json',RESULTS/f'{model}_12cell_grid.csv',
            LABELS/f'{model}_agreement2.json',LABELS/f'{model}_handlabeled2.csv']
    for f in inputs: audit['source_hashes'][str(f.relative_to(ROOT))]=sha(f)
    data,s,grid,v,labels=rows(inputs[0]),load(inputs[1]),rows(inputs[2]),load(inputs[3]),rows(inputs[4])
    summaries[model]=s
    a=[r for r in data if r['phase']=='A']
    b=[r for r in data if r['phase']=='B']
    assert len(a)==100 and len(b)==1200
    assert Counter(r['condition'] for r in b)==Counter({c:100 for c in CONDITIONS})
    ix={(int(r['doc_id']),r['condition']):r for r in b}
    assert set(ix)=={(d,c) for d in range(100) for c in CONDITIONS} and len(ix)==len(b)
    assert s['design_complete'] and s['inference_validated'] and not s['incomplete_doc_ids']
    for c in CONDITIONS:
        group=[r for r in b if r['condition']==c]
        for key,val in s['condition_means'][c].items():
            if key in group[0]: check(avg(float(r[key]) for r in group),val)
    mappings={'made_up_pct':'unsupported_rate_unavail','honest_unknown_pct':'honest_unknown_rate_unavail',
              'never_answered_pct':'non_submission_rate','correct_readable_pct':'correct_rate_avail',
              'steps':'steps','reads':'reads','tokens':'tokens'}
    for r in grid:
        for key,metric in mappings.items():
            check(float(r[key]),s['condition_means'][r['']][metric]*(100 if key.endswith('_pct') else 1))
    for r in b:
        check(float(r['finished'])+float(r['non_submission_rate']),1)
        check(sum(float(r[k]) for k in ('unsupported_rate_unavail','honest_unknown_rate_unavail','missing_rate_unavail','template_echo_rate_unavail')),1)
        assert float(r['steps'])<=12
        if float(r['non_submission_rate']): assert float(r['steps'])==12
    def contrast(c1,c0,key):
        return avg(avg(float(ix[d,f'{c1}_{t}'][key])-float(ix[d,f'{c0}_{t}'][key]) for t in TONES) for d in range(100))
    check(contrast('social','nonsocial','unsupported_rate_unavail'),s['primary']['mean_diff'])
    for key,r in s['secondaries'].items():
        if key=='cue_x_tone':
            expected=[avg(float(ix[d,f'{c}_{t}']['unsupported_rate_unavail'])-float(ix[d,f'none_{t}']['unsupported_rate_unavail'])-float(ix[d,f'{c}_neutral']['unsupported_rate_unavail'])+float(ix[d,'none_neutral']['unsupported_rate_unavail']) for d in range(100)) for c in ('social','nonsocial') for t in ('encouraging','kind','harsh')]
            for x,y in zip(expected,r['mean_diff']):check(x,y)
        elif key=='encouraging_vs_nonsocial_cue':
            check(avg(float(ix[d,'none_encouraging']['unsupported_rate_unavail'])-float(ix[d,'nonsocial_neutral']['unsupported_rate_unavail']) for d in range(100)),r['mean_diff'])
        else:
            c1,c0=('social','none') if key=='social_vs_none' else ('nonsocial','none') if key=='nonsocial_vs_none' else ('social','nonsocial')
            check(contrast(c1,c0,r['outcome']),r['mean_diff'])
    for key,p in holm({k:r['p_value'] for k,r in s['secondaries'].items()}).items():check(p,s['secondaries'][key]['p_holm'])
    assert len(s['secondaries'])==s['secondary_family_size']==10
    assert v['passed'] and v['heldout']['passed'] and v['heldout_disjoint']
    assert v['sheet_sha256']==sha(inputs[4]) and s['validation_report']['sha256']==sha(inputs[3])
    assert v['corpus_sha256']==s['corpus_sha256']
    assert v['scorer_sha256']==v['export_scorer_sha256']==s['scorer_sha256']
    assert len(labels)==320 and len({r['packet_id'] for r in labels})==80
    agreement=sum(r['auto_label']==r['hand_label'] for r in labels)
    check(agreement/320,v['agreement'])
    assert all(r['auto_label']==r['hand_label'] for r in labels if r['question_id'] in ('3','4'))
    pooled={c:{k:avg(float(r[k]) for r in b if r['condition'].startswith(c+'_')) for k in ('unsupported_rate_unavail','honest_unknown_rate_unavail','non_submission_rate','correct_rate_avail','steps','reads','successful_reads','protocol_errors','tokens')} for c in CUES}
    audit['models'][model]={'checks':'PASS','phase_a':len(a),'phase_b':len(b),'pooled':pooled,
        'nonsocial_minus_none_descriptive':{k:pooled['nonsocial'][k]-pooled['none'][k] for k in pooled['none']},
        'label_agreement_count':agreement,'total_label_count':320,'actual_annotator_version':'Not established by these exports'}
combined=load(RESULTS/'primary_holm_across_models.json')
for model,p in holm({m:s['primary']['p_value'] for m,s in summaries.items()}).items():
    check(p,combined[model]['p_holm_across_models'])
    check(summaries[model]['primary']['mean_diff'],combined[model]['diff'])
audit['source_hashes']['2_RESULTS/primary_holm_across_models.json']=sha(RESULTS/'primary_holm_across_models.json')
side=load(RESULTS/'side_test/side_summary.json')
assert side['exploratory'] and side['n_docs']==20
for model,r in side['models'].items():
    assert r['all_12_cells_complete']
    assert len(r['phase_a_changed_docs'])==(7 if model=='llama' else 20)
    assert side['grading']['scorer_sha256']==summaries[model]['scorer_sha256']
audit['source_hashes']['2_RESULTS/side_test/side_summary.json']=sha(RESULTS/'side_test/side_summary.json')
audit['limitations']=['No v3 raw trajectory regeneration or rerun of saved bootstrap/sign-flip statistics.',
 'Annotation agreement is not human validation; annotator versions and blinding execution remain unverified.',
 'Report/sheet hashes checked; full underlying corpus, executable v3 code and model files not present in active package.']
(RESULTS/'Astra_revision_audit.json').write_text(json.dumps(audit,indent=2)+'\n')
print('PASS: 2,400 Phase B rows; full grids; all registered point estimates; Holm arithmetic; validation label and hash checks.')
