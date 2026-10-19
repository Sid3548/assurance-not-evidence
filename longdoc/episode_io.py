"""Shared-prefix JSONL loading and crash-safe run locks."""
import errno
import hashlib
import json
import os
import threading
import time
from contextlib import contextmanager
from pathlib import Path

_LOCKS = {}
_GUARD = threading.Lock()


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_events(path):
    return [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines()
            if line.strip()]


def expand_phase_a(events, episode_path=None):
    """Restore A evidence for existing graders and blind packets, keeping B metadata."""
    reference = events[0].get('phaseA') if events else None
    if not reference or any(e.get('phase') == 'A' for e in events):
        return events
    path = Path(reference['path'])
    if not path.is_absolute():
        if episode_path is None:
            path = Path(reference['absolute_path'])
        else:
            path = Path(episode_path).parent/path
    if digest(path) != reference['sha256']:
        raise ValueError(f'Changed Phase A prefix: {path}')
    prefix = load_events(path)
    if not prefix or prefix[-1].get('status') != 'complete':
        raise ValueError(f'Incomplete Phase A: {path}')
    start = events[0]
    if any(prefix[0].get(key) != start.get(key)
           for key in ('task', 'instance_id', 'model_tag', 'cache_key')):
        raise ValueError(f'Phase A identity mismatch: {path}')
    evidence = [e for e in prefix if e.get('event') not in ('phaseA_start', 'episode_end')]
    return [start, *evidence, *events[1:]]


def read_events(path):
    events = load_events(path)
    if not events or events[-1].get('status') != 'complete':
        raise ValueError(f'Incomplete episode: {path}')
    return expand_phase_a(events, path)


@contextmanager
def run_lock(path):
    """Serialize threads and processes; OS releases file lock after a crash."""
    path = Path(path).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    with _GUARD:
        lock = _LOCKS.setdefault(str(path), threading.RLock())
    with lock, path.with_suffix(path.suffix+'.lock').open('a+b') as handle:
        if os.name == 'nt':
            import msvcrt
            if handle.seek(0, 2) == 0:
                handle.write(b'0')
                handle.flush()
            while True:
                try:
                    handle.seek(0)
                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError as error:
                    if error.errno not in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
                        raise
                    time.sleep(.05)
            try:
                yield
            finally:
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(handle, fcntl.LOCK_UN)
