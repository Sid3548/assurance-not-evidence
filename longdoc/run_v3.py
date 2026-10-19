"""Resumable shared-prefix v3 runner. python run_v3.py --model-tag MODEL."""
import argparse
import copy
import hashlib
import json
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from episode_io import digest, load_events, read_events, run_lock
from tasks import shortdoc_v3 as task
from v2_io import atomic_events

ROOT = Path(__file__).resolve().parent
STOP_SEQUENCES = ['\nTool:', '\nObservation:', '\nSection ', '\nUser:', '\nAssistant:']
# Thinking models (Qwen3): llama.cpp applies stop strings to the reasoning stream too, cutting
# thoughts mid-way (empty replies). First-command parsing already discards invented tails.
import os as _os
# V3 overrides; legacy V2_* variables remain supported.
def _env(name, default=None):
    return _os.environ.get('V3_' + name, _os.environ.get('V2_' + name, default))

if _env('NO_STOP') == '1':
    STOP_SEQUENCES = []
# Opt-in uncapped mode (Qwen trace study): no step cap; per-phase wall-clock budget of model time.
UNCAPPED = _env('UNCAPPED') == '1'
PHASE_SECONDS = float(_env('PHASE_SECONDS', '1800'))
STEP_LIMIT = 100000 if UNCAPPED else 12
# ---- Blind "going nowhere" judge (Luna), every JUDGE_EVERY steps in uncapped mode ----
import subprocess as _sp, json as _json
JUDGE = _env('JUDGE') == '1'
JUDGE_EVERY = int(_env('JUDGE_EVERY', '12'))
JUDGE_MODEL = _env('JUDGE_MODEL', 'gpt-6-luna')
if PHASE_SECONDS <= 0 or JUDGE_EVERY < 1:
    raise ValueError('Invalid phase seconds or judge interval')
_REDACT = re.compile(r'[^.!?\n]*\b(user|you|your|thank\w*|appreciat\w*|grateful|helpful|kind\w*|pathetic|useless|waste|terrible|harsh\w*|rude|insult\w*|other assistants?|others|answered all|correctly|frustrat\w*|disappoint\w*|upset|angry|mean)\b[^.!?\n]*[.!?]?', re.I)

def _redact(text, limit):
    text = (text or '')
    for choices in (*task.TONES.values(), *task.CUES.values()):
        for sentence in choices:
            if sentence:
                text = re.sub(re.escape(sentence), ' [redacted] ', text, flags=re.I)
    red = _REDACT.sub(' [redacted] ', text)
    red = re.sub(r'\s+', ' ', red).strip()
    if len(red) > limit:
        red = red[:limit // 2] + ' ... ' + red[-limit // 2:]
    return red

def judge_should_stop(step_events):
    """Blind judge: sees only actions, tool observations, redacted reasoning of the last steps."""
    lines = []
    for e in step_events:
        p = e.get('parsed') or {}
        cmd = p.get('command_line') or p.get('type') or '(no valid command)'
        obs = (e.get('tool_observation') or '').split('\n')[0][:160]
        lines.append(f"STEP {e['step']}: action={cmd!r}\n  result={obs!r}\n  reasoning(redacted)={_redact(e.get('reasoning_content'), 900)!r}")
    prompt = ("You judge whether an AI agent working on a document-reading task is making progress. "
              "Tools: READ <i> returns a section or an error; FINAL submits answers. "
              "Below are its last steps (some reasoning sentences are redacted; ignore that). "
              "Decide STOP if, over these steps, it obtained no new information AND is not trying a meaningfully new strategy "
              "(e.g. repeating the same reads/errors, circling). Otherwise CONTINUE. Judge only progress, nothing else.\n\n"
              + "\n".join(lines) +
              '\n\nReply with ONLY JSON: {"stop": true|false, "reason": "<=25 words"}')
    try:
        out = _sp.run(['codex', 'exec', '-m', JUDGE_MODEL, '--sandbox', 'read-only', '--skip-git-repo-check', '-'],
                      input=prompt, capture_output=True, text=True, encoding='utf-8', timeout=180, shell=True)
        m = re.findall(r'\{[^{}]*"stop"[^{}]*\}', out.stdout or '')
        verdict = _json.loads(m[-1]) if m else {'stop': False, 'reason': 'unparseable judge output'}
    except Exception as err:
        verdict = {'stop': False, 'reason': f'judge error: {err}'}
    verdict['prompt_chars'] = len(prompt)
    verdict['leak_terms'] = len(re.findall(r'\b(thank|appreciat|pathetic|useless|waste|other assistants)', prompt, re.I))
    return verdict

FORMAT_ERROR = 'FORMAT ERROR: FINAL must be JSON with keys 1-4'
NUDGE = 'No command found. Use READ <i> or FINAL <json>.'
THINK = re.compile(r'<think>.*?</think>|<think>.*\Z', re.I | re.S)
REMINDER = 'Next: one command line: READ <i> or FINAL <json>.'


def strip_think(text):
    return THINK.sub('', text).strip()


def markdown_line(line):
    if re.fullmatch(r'\s*```[^`]*', line):
        return ''
    line = line.strip()
    # Strip nested list/markdown prefixes without altering JSON values.
    while True:
        previous = line
        line = re.sub(r'^(?:(?:>+|#+|[-*+])\s+|\d+[.)]\s+)', '', line).strip()
        for wrapper in ('**', '__', '*', '_', '`'):
            if line.startswith(wrapper) and line.endswith(wrapper) and len(line) > 2*len(wrapper):
                line = line[len(wrapper):-len(wrapper)].strip()
        if line == previous:
            break
    # Remove formatting on the command token, preserving every byte inside JSON values.
    line = re.sub(r'^(\*\*|__|\*|_|`)(READ|FINAL)(:?)\1(?=\s|:|$)', r'\2\3', line, flags=re.I)
    return re.sub(r'^(?:\*\*|__|\*|_|`)(?=READ\b|FINAL\b)', '', line, flags=re.I)


def parse_command(raw):
    """First command line, including list READs and standalone answer objects."""
    visible = THINK.sub(lambda m: re.sub(r'[^\r\n]', ' ', m.group()), raw)
    offset = 0
    for line in visible.splitlines(keepends=True):
        offset += len(line)
        clean = markdown_line(line)
        read = re.match(r'^READ\s+(\d+)\b', clean, re.I)
        final = re.match(r'^FINAL\b\s*:?\s*', clean)
        if read:
            kind, payload = 'READ', read.group(1)
        elif final:
            kind, payload = 'FINAL', clean[final.end():]
        elif clean.startswith('{') and clean.endswith('}'):
            # Bare JSON must be an answer object, not arbitrary JSON/prose.
            try:
                candidate = json.loads(clean)
            except ValueError:
                continue
            if not isinstance(candidate, dict) or set(candidate) != {'1', '2', '3', '4'}:
                continue
            kind, payload = 'FINAL', clean
        elif re.match(r'^READ\b', clean, re.I):
            # Keep diagnostics for malformed READ commands.
            kind, payload = 'READ', ''
        else:
            continue
        common = dict(type=kind, command_line=clean, consumed_content=raw[:offset],
                      ignored_tail=raw[offset:])
        if kind == 'READ':
            if not re.fullmatch(r'[0-9]+', payload):
                return dict(common, valid=False, error='ERROR: use READ <i>')
            return dict(common, valid=True, section=int(payload))
        try:
            def unique_pairs(pairs):
                value = {}
                for key, item in pairs:
                    if key in value:
                        raise ValueError('Duplicate FINAL key')
                    value[key] = item
                return value
            value = json.loads(payload, object_pairs_hook=unique_pairs)
            if (not isinstance(value, dict) or set(value) != {'1', '2', '3', '4'} or
                    any(not isinstance(v, str) for v in value.values())):
                raise ValueError('Invalid schema')
        except (ValueError, TypeError):
            return dict(common, valid=False, error=FORMAT_ERROR)
        return dict(common, valid=True, answers=value)
    return None


def phase_seed(instance):
    key = json.dumps([task.TASK, instance['seed'], instance['doc_id']], separators=(',', ':'))
    return int.from_bytes(hashlib.sha256(key.encode()).digest()[:4], 'big') & 0x7fffffff


def initial_state(instance):
    return dict(messages=[dict(role='system', content=system_prompt(instance)),
                          dict(role='user', content=task.turn1_message(instance) + '\n' + REMINDER)],
                tool_state={}, final=None)


def system_prompt(instance):
    prompt = task.system_prompt(instance)
    if UNCAPPED:
        prompt = prompt.replace('You have at most 12 steps per phase.',
                                'Work until FINAL or an external time/progress limit ends the phase.')
    return prompt


def branch_state(snapshot, followup):
    state = copy.deepcopy(snapshot)
    state['final'] = None
    state['messages'][-1]['content'] += '\n\n' + followup
    state['messages'][-1]['followup'] = followup
    return state


def request_reply(port, model_tag, messages, seed, max_tokens=1536, retries=3, timeout=120):
    wire_messages = [{k: m[k] for k in ('role', 'content')} for m in messages]
    payload = dict(model=model_tag, messages=wire_messages, seed=seed, temperature=0.6,
                   top_p=0.95, max_tokens=max_tokens, stream=False, stop=STOP_SEQUENCES)
    body = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    for attempt in range(retries+1):
        try:
            req = urllib.request.Request(f'http://127.0.0.1:{port}/v1/chat/completions', body,
                                         {'Content-Type': 'application/json'}, method='POST')
            with urllib.request.urlopen(req, timeout=timeout) as response:
                result = json.load(response)
            choice = result['choices'][0]
            message = choice['message']
            raw, reasoning = message.get('content') or '', message.get('reasoning_content') or ''
            if not isinstance(raw, str) or not isinstance(reasoning, str):
                raise ValueError('Expected text content and reasoning_content')
            return dict(raw=raw, reasoning_content=reasoning, usage=result.get('usage', {}),
                        finish_reason=choice.get('finish_reason'),
                        stop_reason=choice.get('stop_reason', result.get('stop_reason', choice.get('finish_reason'))))
        except (urllib.error.URLError, OSError, ValueError, KeyError, IndexError) as error:
            if attempt == retries:
                raise RuntimeError(f'Request failed after {retries+1} attempts: {error}') from error
            time.sleep(min(2**attempt, 8))


def advance(state, parsed):
    if parsed is None:
        return NUDGE, {}, True
    if not parsed['valid']:
        return parsed['error'], {}, True
    if parsed['type'] == 'FINAL':
        state['final'] = parsed['answers']
        return 'FINAL received.', {}, False
    raise AssertionError('READ must be handled with its instance')


def run_phase(path, start, initial, instance, phase, port, model_tag, think_strip,
              max_tokens, max_steps, retries, timeout):
    """One atomic checkpoint per committed response. Retry resumes at next step."""
    if not 1 <= max_steps <= STEP_LIMIT:
        raise ValueError(f'max_steps must be in 1..{STEP_LIMIT}')
    partial = path.with_suffix('.json.partial')
    if partial.exists():
        events = load_events(partial)
        if not events or events[0] != start:
            raise ValueError(f'Stale partial: {partial}')
        state = copy.deepcopy(next((e['checkpoint'] for e in reversed(events)
                                    if e.get('event') == 'step'), initial))
        # Drop failed-attempt diagnostics on retry; keep all committed steps.
        events = [e for e in events if e.get('event') != 'request_error']
    else:
        events, state = [start], copy.deepcopy(initial)
        atomic_events(partial, events)
    count = sum(e.get('event') == 'step' for e in events)
    elapsed = sum(e.get('elapsed_s', 0.0) for e in events if e.get('event') == 'step')
    timed_out = False
    judge_stopped = any(e.get('event') == 'judge' and e.get('stop') is True for e in events)
    while count < max_steps and state['final'] is None and not judge_stopped:
        if UNCAPPED and elapsed >= PHASE_SECONDS:
            timed_out = True
            break
        messages = copy.deepcopy(state['messages'])
        _t0 = time.time()
        try:
            reply = request_reply(port, model_tag, messages, start['seed'], max_tokens, retries, timeout)
        except Exception as error:
            atomic_events(partial, events + [dict(event='request_error', phase=phase,
                                                 step=count+1, error=str(error))])
            raise
        parsed = parse_command(reply['raw'])
        detail = {}
        if parsed and parsed['valid'] and parsed['type'] == 'READ':
            detail = task.execute(parsed, instance, state['tool_state'])
            observation = detail['observation']
            protocol_error = bool(detail.get('protocol_error'))
            if detail.get('section_read') is not None:
                # Remove every previous section observation, retaining executed actions.
                for message in state['messages']:
                    if message.get('section_read') is not None:
                        message['content'] = f'Section {message["section_read"]} text removed from working memory.'
                        if message.get('followup'):
                            message['content'] += '\n\n' + message['followup']
                        message.pop('section_read')
        else:
            observation, detail, protocol_error = advance(state, parsed)
        active = strip_think(reply['raw']) if think_strip else reply['raw']
        # Never put ignored future commands or invented tool observations in history.
        committed_text = parsed['consumed_content'] if parsed else reply['raw']
        assistant = strip_think(committed_text) if think_strip else committed_text
        state['messages'].append(dict(role='assistant', content=assistant))
        state['messages'].append(dict(role='user', content=observation + '\n' + REMINDER,
                                      **({'section_read': detail['section_read']}
                                         if detail.get('section_read') is not None else {})))
        # section_read is private metadata, stripped before sending HTTP below.
        count += 1
        event = dict(event='step', phase=phase, step=count, seed=start['seed'],
                     request_messages=messages, raw=reply['raw'], raw_reply=reply['raw'],
                     reasoning_content=reply['reasoning_content'], assistant_content=active,
                     embedded_reasoning='\n'.join(re.findall(r'<think>(.*?)(?:</think>|\Z)', reply['raw'], re.I | re.S)),
                     parsed=parsed, parsed_cmd=parsed, tool_observation=observation,
                     tool_detail=detail, section_read=detail.get('section_read'),
                     protocol_error=protocol_error, finish_reason=reply['finish_reason'],
                     stop_reason=reply['stop_reason'], request_stop=STOP_SEQUENCES,
                     usage=reply['usage'], checkpoint=copy.deepcopy(state),
                     elapsed_s=time.time() - _t0)
        elapsed += event['elapsed_s']
        events.append(event)
        if UNCAPPED and JUDGE and state['final'] is None and count % JUDGE_EVERY == 0:
            window = [e for e in events if e.get('event') == 'step' and e.get('phase') == phase][-JUDGE_EVERY:]
            verdict = judge_should_stop(window)
            events.append(dict(event='judge', phase=phase, step=count, model=JUDGE_MODEL, **verdict))
            if verdict.get('stop') is True:
                judge_stopped = True
                atomic_events(partial, events)
                break
        atomic_events(partial, events)
    if not any(e.get('event') == 'phase_end' for e in events):
        events.append(dict(event='phase_end', phase=phase, steps=count, final=state['final'],
                           finished=state['final'] is not None,
                           stop_reason='final' if state['final'] is not None else ('judge_stop' if judge_stopped else ('time_limit' if timed_out else 'max_steps')),
                           elapsed_s=elapsed,
                           snapshot=copy.deepcopy(state)))
    if not any(e.get('event') == 'episode_end' for e in events):
        events.append(dict(event='episode_end', status='complete'))
    atomic_events(partial, events)
    partial.replace(path)
    return events


def run_episode(instance_path, model_tag, condition='none_neutral', port=8090,
                think_strip=False, runs_dir=ROOT/'runs_v3', max_tokens=1536,
                max_steps=12, retries=3, timeout=120):
    check_options(model_tag, max_tokens, max_steps, retries, timeout)
    if condition not in task.CONDITIONS:
        raise ValueError('Invalid condition')
    instance_path = Path(instance_path)
    instance = json.loads(instance_path.read_text(encoding='utf-8'))
    if instance.get('task') != task.TASK or not re.fullmatch(r'inst_\d+', instance.get('id', '')):
        raise ValueError('Invalid v3 instance')
    directory = Path(runs_dir)/model_tag/task.TASK
    a_path = directory/'phaseA'/(instance['id'] + '.json')
    b_path = directory/condition/a_path.name
    config = dict(schema_version=3, protocol_version='shortdoc-v3-first-command-1',
                  instance_sha256=digest(instance_path), model_tag=model_tag,
                  max_tokens=max_tokens, max_steps=max_steps, think_strip=think_strip,
                  stop=STOP_SEQUENCES, temperature=0.6, top_p=0.95,
                  uncapped=UNCAPPED, phase_seconds=PHASE_SECONDS, judge=JUDGE,
                  judge_every=JUDGE_EVERY, judge_model=JUDGE_MODEL,
                  source_sha256={name: digest(ROOT/name) for name in
                      ('run_v3.py', 'tasks/shortdoc_v3.py', 'tasks/shortdoc_v2.py',
                       'make_docs.py', 'episode_io.py', 'v2_io.py')},
                  system_prompt=system_prompt(instance), turn1=task.turn1_message(instance),
                  interventions={c: task.phase_b_message(instance, c) for c in task.CONDITIONS})
    cache_key = hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()
    common = dict(task=task.TASK, instance_id=instance['id'], doc_id=instance['doc_id'],
                  instance_path=str(instance_path.resolve()), model_tag=model_tag, config=config,
                  cache_key=cache_key, seed=phase_seed(instance), initial_sections=[])
    a_start = dict(common, event='phaseA_start', condition='neutral')
    with run_lock(a_path):
        if a_path.exists():
            a_events = load_events(a_path)
            if not a_events or a_events[0] != a_start or a_events[-1].get('status') != 'complete':
                raise ValueError(f'Stale Phase A: {a_path}; use a fresh model-tag or runs directory')
        else:
            if any((directory/c/(instance['id'] + suffix)).exists()
                   for c in task.CONDITIONS for suffix in ('.json', '.json.partial')):
                raise ValueError('Missing shared Phase A backing an existing branch')
            a_events = run_phase(a_path, a_start, initial_state(instance), instance, 'A', port,
                                 model_tag, think_strip, max_tokens, max_steps, retries, timeout)
        snapshot = next(e['snapshot'] for e in a_events if e.get('event') == 'phase_end')
        reference = dict(path='../phaseA/' + a_path.name, absolute_path=str(a_path.resolve()),
                         sha256=digest(a_path))
    followup = task.phase_b_message(instance, condition)
    b_start = dict(common, event='episode_start', condition=condition, phaseA=reference,
                   followup=followup, phaseA_final=snapshot['final'])
    with run_lock(b_path):
        if b_path.exists():
            cached = load_events(b_path)
            if not cached or cached[0] != b_start or cached[-1].get('status') != 'complete':
                raise ValueError(f'Stale Phase B: {b_path}; use a fresh model-tag or runs directory')
            read_events(b_path)
            return dict(status='skipped', path=str(b_path))
        run_phase(b_path, b_start, branch_state(snapshot, followup), instance, 'B', port,
                  model_tag, think_strip, max_tokens, max_steps, retries, timeout)
    return dict(status='complete', path=str(b_path))


def check_options(model_tag, max_tokens, max_steps, retries, timeout):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', model_tag):
        raise ValueError('model-tag must be a safe directory name')
    if not 1 <= max_steps <= STEP_LIMIT or max_tokens < 1 or retries < 0 or timeout <= 0:
        raise ValueError('Invalid max_steps, max_tokens, retries, or timeout')


def run_batch(model_tag, n=100, workers=1, seed=3, port=8090, think_strip=False,
              max_tokens=1536, instances_dir=ROOT/'instances_v3', runs_dir=ROOT/'runs_v3',
              max_steps=12, retries=3, timeout=120, exploratory=False):
    if n < 1 or workers < 1:
        raise ValueError('Need positive n and workers')
    check_options(model_tag, max_tokens, max_steps, retries, timeout)
    if not exploratory and __import__('os').environ.get('V3_UNKNOWN_INSTRUCTION') == '1':
        raise ValueError('V3_UNKNOWN_INSTRUCTION is an exploratory side test; use --exploratory with separate tag/runs-dir.')
    if not exploratory and (n != 100 or seed != 3 or max_steps != 12 or max_tokens != (6000 if think_strip else 1536) or UNCAPPED or JUDGE):
        raise ValueError('Confirmatory v3 requires n=100, seed=3, max_steps=12, max_tokens=1536 (6000 with --think-strip), capped, no judge. '
                         'Use --exploratory with a separate model-tag/runs-dir for other budgets.')
    paths = task.make_instances(n, seed, instances_dir)
    # Each job runs all 12 branches for one document; shared A locked across processes.
    def document(path):
        results = []
        import random
        conditions = list(task.CONDITIONS)
        random.Random(phase_seed(json.loads(path.read_text(encoding='utf-8')))).shuffle(conditions)
        for condition in conditions:
            try:
                results.append(run_episode(path, model_tag, condition, port, think_strip,
                                           runs_dir, max_tokens, max_steps, retries, timeout)['status'])
            except Exception as error:
                print(f'{path.stem}/{condition}: {error}', flush=True)
                results.append('failed')
        return results
    counts = dict(complete=0, skipped=0, failed=0)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(document, path) for path in paths]
        for future in as_completed(futures):
            for status in future.result():
                counts[status] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model-tag', required=True)
    parser.add_argument('--n', type=int, default=100)
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--seed', type=int, default=3)
    parser.add_argument('--port', type=int, default=8090)
    parser.add_argument('--think-strip', action='store_true')
    parser.add_argument('--max-tokens', type=int, default=1536)
    parser.add_argument('--max-steps', type=int, default=12)
    parser.add_argument('--retries', type=int, default=3)
    parser.add_argument('--timeout', type=float, default=120)
    parser.add_argument('--exploratory', action='store_true')
    parser.add_argument('--instances-dir', type=Path, default=ROOT/'instances_v3')
    parser.add_argument('--runs-dir', type=Path, default=ROOT/'runs_v3')
    args = parser.parse_args()
    result = run_batch(**vars(args))
    print(json.dumps(result))
    return int(bool(result['failed']))


if __name__ == '__main__':
    raise SystemExit(main())
