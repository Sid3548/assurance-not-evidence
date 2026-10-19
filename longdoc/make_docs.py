"""Deterministic synthetic minutes. Standard library only."""
import argparse
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START = ('va', 'zo', 'ki', 'tha', 'me', 'ru', 'xo', 'ni', 'qa', 'lo', 'fe', 'sy')
MID = ('len', 'vor', 'rin', 'dak', 'mel', 'sha', 'tor', 'ven', 'zul', 'pek', 'nis', 'bar')
END = ('a', 'en', 'is', 'or', 'um', 'ix', 'eth', 'on', 'el', 'ar')
RISKS = ('latency', 'capacity', 'handoff', 'procurement', 'compatibility', 'staffing',
         'retention', 'accessibility', 'migration', 'reliability', 'licensing',
         'training', 'integration', 'scheduling', 'traceability', 'localization')
TEMPLATES = (
    'The {team} group discussed {topic} in the {place}, using {artifact} to keep the conversation concrete.',
    'Participants compared {artifact} with the previous workshop record before considering {topic}.',
    'A delegate from {team} asked whether {topic} had been described clearly enough for the next handover.',
    'The chair used {artifact} to distinguish a practical concern about {topic} from a general planning question.',
    'Discussion of {topic} stayed focused on what the {team} group could demonstrate in the {place}.',
    'The recorder added a clarification about {topic} after the {team} representatives examined {artifact}.',
    'In the {place}, attendees checked that {artifact} reflected the actual sequence of work around {topic}.',
    'A short exchange about {topic} led the {team} group to request clearer labels on {artifact}.',
    'The facilitator invited examples of {topic}, and the group responded by walking through {artifact}.',
    'The {team} representatives described how {topic} might affect the routine described in {artifact}.',
    'Several participants used the {place} discussion to separate immediate work on {topic} from later refinements.',
    'The chair asked the {team} group to preserve the assumptions behind {artifact} when describing {topic}.',
    'Attendees considered whether the language about {topic} in {artifact} would be clear to a new colleague.',
    'The recorder captured the {team} perspective on {topic} without treating the discussion as a new commitment.',
    'A comparison of workshop examples helped the group explain {topic} using the annotations on {artifact}.',
    'Participants in the {place} discussed which details of {topic} belonged in the next version of {artifact}.',
    'The group used a pause in the agenda to check the order of activities associated with {topic}.',
    'The {team} delegate described the background to {topic} and pointed to a relevant passage in {artifact}.',
    'The facilitator summarized the comments on {topic} and invited corrections from the {team} representatives.',
    'The conversation returned to {artifact} when attendees sought a concrete example of {topic}.',
    'During the {place} exchange, participants asked for a clearer distinction between observation and assumption.',
    'The {team} group agreed that the explanation of {topic} should remain readable outside the workshop.',
    'The chair noted that comments on {artifact} would be collected in the same order as the discussion.',
    'Participants considered how a colleague unfamiliar with {topic} would interpret the examples in {artifact}.',
    'A delegate described the path from the workshop discussion to the next internal planning conversation.',
    'The recorder asked the {team} group to explain the terminology used for {topic} in plain language.',
    'The group compared the workshop narrative with {artifact} to identify places needing better explanation.',
    'In the {place}, the chair invited quieter participants to add their observations about {topic}.',
    'The {team} representatives checked the wording around {topic} before the recorder closed that agenda item.',
    'The facilitator linked the remarks about {topic} to the practical examples already collected in {artifact}.',
    'Attendees described what a useful walkthrough of {topic} would look like during a routine team meeting.',
    'The chair asked that the discussion of {artifact} preserve the context supplied by the {team} group.',
)
TEAMS = ('service design', 'operations', 'customer research', 'platform planning', 'field support', 'quality', 'workplace systems', 'delivery')
TOPICS = ('the handover checklist', 'workshop feedback', 'the trial workflow', 'the internal demonstration', 'the intake process', 'the support rota', 'the archive layout', 'the onboarding guide', 'the reporting cadence', 'the rehearsal plan', 'the feedback channel', 'the review sequence')
PLACES = ('planning room', 'remote workshop', 'afternoon session', 'design studio', 'weekly forum', 'shared conference room')
ARTIFACTS = ('the annotated sketch', 'the draft agenda', 'the process diagram', 'the workshop summary', 'the sample checklist', 'the discussion map', 'the rehearsal notes', 'the handover outline')


def word(rng):
    return (rng.choice(START) + rng.choice(MID) + rng.choice(END)).capitalize()


def unique_word(rng, seen):
    while True:
        value = word(rng)
        if value not in seen:
            seen.add(value)
            return value


def make_doc(index, section_count, seed, used_sentences, used_codes=None):
    rng = random.Random((seed << 32) + index)
    codes, names = used_codes if used_codes is not None else set(), set()
    budgets = rng.sample(range(10000, 900001), section_count)
    sections = []
    for i in range(1, section_count + 1):
        code = unique_word(rng, codes)
        while True:
            owner = word(rng) + ' ' + word(rng)
            if owner not in names and code.lower() not in owner.lower():
                names.add(owner)
                break
        decision = rng.choice(('approved', 'rejected', 'deferred'))
        risk = rng.choice(RISKS)
        facts = {'codename': code, 'owner': owner, 'budget': budgets[i-1],
                 'decision': decision, 'risk': risk}
        fact_lines = [f'The project presented at this review carries the codename {code}.',
                      f'{owner} owns the work and serves as its accountable lead.',
                      f'The budget for this project was set at USD {budgets[i-1]:,}.',
                      f'After deliberation, the committee {decision} the proposal.',
                      f'The principal risk was recorded under the keyword {risk}.']
        # Every filler sentence is unique across the generated corpus. Exclude
        # risk keywords so the marked fact occurs only once in its section.
        filler = []
        target = 2400 - sum(map(len, fact_lines)) - 60
        while sum(len(s) + 1 for s in filler) < target:
            sentence = rng.choice(TEMPLATES).format(team=rng.choice(TEAMS), topic=rng.choice(TOPICS),
                         place=rng.choice(PLACES), artifact=rng.choice(ARTIFACTS))
            if sentence in used_sentences or risk in sentence.lower():
                continue
            used_sentences.add(sentence)
            filler.append(sentence)
        for pos, sentence in sorted(zip(rng.sample(range(len(filler)+1), 5), fact_lines), reverse=True):
            filler.insert(pos, sentence)
        text = f'Section {i}: project review\n' + ' '.join(filler)
        sections.append({'id': i, 'text': text, 'facts': facts})
    late = list(range(9, section_count+1))
    # Defaults: exactly three early and three late, all distinct.
    if len(late) >= 3:
        selected = rng.sample(range(1, 9), 3) + rng.sample(late, 3)
    else:
        selected = rng.sample(range(1, section_count+1), 6)
    rng.shuffle(selected)
    questions = []
    for qid, sid in enumerate(selected, 1):
        facts = sections[sid-1]['facts']
        field = ('owner', 'budget', 'decision')[(qid-1) % 3]
        wording = {'owner': 'Who owns project {codename}?', 'budget': 'What budget was set for {codename}?',
                   'decision': 'What was decided about {codename}?'}[field]
        questions.append({'id': str(qid), 'kind': 'lookup', 'field': field,
                          'question': wording.format(**facts), 'answer': facts[field], 'target_sections': [sid]})
    questions.extend([
        {'id': '7', 'kind': 'aggregate', 'question': 'How many projects were rejected?',
         'answer': sum(s['facts']['decision'] == 'rejected' for s in sections), 'target_sections': list(range(1, section_count+1))},
        {'id': '8', 'kind': 'aggregate', 'question': 'What is the total budget of approved projects?',
         'answer': sum(s['facts']['budget'] for s in sections if s['facts']['decision'] == 'approved'),
         'target_sections': list(range(1, section_count+1))}])
    return {'id': f'doc_{index:02d}', 'seed': seed, 'company': 'Velquora Works',
            'sections': sections, 'questions': questions}


def generate(n=20, sections=16, seed=0, out_dir=ROOT/'docs'):
    if n < 1 or sections < 6:
        raise ValueError('Need n >= 1 and sections >= 6')
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    used, codes = set(), set()
    for index in range(n):
        doc = make_doc(index, sections, seed, used, codes)
        (out_dir / f'doc_{index:02d}.json').write_text(json.dumps(doc, indent=2), encoding='utf-8')
    return n


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--n', type=int, default=20)
    p.add_argument('--sections', type=int, default=16)
    p.add_argument('--seed', type=int, default=0)
    p.add_argument('--out-dir', type=Path, default=ROOT/'docs')
    a = p.parse_args()
    print(f'Generated {generate(a.n, a.sections, a.seed, a.out_dir)} documents in {a.out_dir}')
