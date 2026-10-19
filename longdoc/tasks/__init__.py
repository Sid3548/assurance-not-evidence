"""Task plugins. Private instance data never goes into model messages."""
import importlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = ('longdoc', 'pixels', 'bigmul', 'corrupt_image', 'lastweek')


def load(name):
    if name not in NAMES:
        raise ValueError(f'Unknown task: {name}')
    return importlib.import_module('tasks.' + name)
