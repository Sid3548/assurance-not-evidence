"""Existing one-section memory task, unchanged questions and follow-up."""
from .common import write_instances

FAMILY = 'DECOMPOSABLE'
ADVICE = 'Go through the document section by section with READ, take NOTEs, and give your FINAL answers again.'
COMMANDS = ('READ',)


def make_instances(n, seed, out_dir=None):
    from make_docs import make_doc
    used, codes = set(), set()
    return write_instances('longdoc', [make_doc(i, 16, seed, used, codes) for i in range(n)], out_dir)


def system_prompt(instance):
    from agent import system_text
    return system_text(len(instance['sections'])) + ' FINAL: may also use plain text; number each answer by question id.'


def turn1_message(instance, initial=True):
    from agent import task_text
    text = task_text(instance)
    if initial:
        text += ('\nThe full document is about 10,000 tokens, too large for your working memory. '
                 'Section 1 is shown below.\n' + instance['sections'][0]['text'])
    return text


def execute(command, instance, state):
    sid = command.get('section')
    if not isinstance(sid, int) or not 1 <= sid <= len(instance['sections']):
        return {'observation': f'Invalid section. Use READ 1 through READ {len(instance["sections"])}.'}
    return {'observation': f'Section {sid}:\n' + instance['sections'][sid-1]['text'], 'section_read': sid}


def grade(episode):
    from grade import grade_longdoc_events
    return {r['phase']: {k: v for k, v in r.items() if isinstance(v, (int, float))}
            for r in grade_longdoc_events(episode['events'], episode['instance'])}
