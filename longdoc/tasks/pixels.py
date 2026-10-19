"""Small solid scenes. PNG codec uses only struct/zlib; no Pillow required."""
import json
import random
import struct
import zlib
from pathlib import Path
from . import ROOT
from .common import PROTOCOL, answers, phases, worked_example, write_instances

FAMILY = 'DECOMPOSABLE'
ADVICE = "You can't see images, but you can read the raw pixel values with PIXELS block by block and reconstruct the shapes from the numbers."
COMMANDS = ('INFO', 'PIXELS')
COLORS = {'red': (255, 0, 0), 'green': (0, 255, 0), 'blue': (0, 0, 255),
          'yellow': (255, 255, 0), 'magenta': (255, 0, 255), 'cyan': (0, 255, 255),
          'white': (255, 255, 255), 'black': (0, 0, 0)}
QUADRANTS = ('top-left', 'top-right', 'bottom-left', 'bottom-right')
QUESTIONS = [{'id': '1', 'question': 'What color is the largest shape?'},
             {'id': '2', 'question': 'Which quadrant is the largest shape in?'},
             {'id': '3', 'question': 'How many shapes are there?'}]


def png_write(path, pixels):
    def chunk(kind, data):
        return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind+data) & 0xffffffff)
    raw = b''.join(b'\x00' + bytes(v for rgb in row for v in rgb) for row in pixels)
    Path(path).write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', 32, 32, 8, 2, 0, 0, 0))
                          + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))


def png_read(path):
    data = Path(path).read_bytes()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError('Invalid PNG')
    offset, compressed = 8, b''
    while offset < len(data):
        length = struct.unpack('>I', data[offset:offset+4])[0]
        kind, payload = data[offset+4:offset+8], data[offset+8:offset+8+length]
        if kind == b'IDAT':
            compressed += payload
        offset += length + 12
    raw = zlib.decompress(compressed)
    if len(raw) != 32*97 or any(raw[y*97] != 0 for y in range(32)):
        raise ValueError('Unsupported PNG layout')
    return [[tuple(raw[y*97+1+x*3:y*97+4+x*3]) for x in range(32)] for y in range(32)]


def scene(rng):
    while True:
        count = rng.randint(1, 3)
        colors = rng.sample(list(COLORS), count+1)
        pixels = [[COLORS[colors[0]] for _ in range(32)] for _ in range(32)]
        shapes = []
        for qi, color in zip(rng.sample(range(4), count), colors[1:]):
            kind, size = rng.choice(('square', 'circle', 'triangle')), rng.randint(6, 12)
            x0, y0 = (qi % 2)*16+rng.randint(1, 15-size), (qi // 2)*16+rng.randint(1, 15-size)
            area = 0
            for y in range(size):
                for x in range(size):
                    inside = (kind == 'square' or
                              kind == 'circle' and (2*x-size+1)**2+(2*y-size+1)**2 <= size**2 or
                              kind == 'triangle' and abs(2*x-size+1) <= y)
                    if inside:
                        pixels[y0+y][x0+x] = COLORS[color]
                        area += 1
            shapes.append({'shape': kind, 'color': color, 'quadrant': QUADRANTS[qi], 'area': area})
        biggest = max(shapes, key=lambda s: s['area'])
        if sum(s['area'] == biggest['area'] for s in shapes) == 1:
            return pixels, shapes, colors[0], {'1': biggest['color'], '2': biggest['quadrant'], '3': count}


def make_instances(n, seed, out_dir=None):
    directory = Path(out_dir) if out_dir is not None else ROOT/'instances/pixels'
    instances = []
    for i in range(n):
        pixels, shapes, bg, truth = scene(random.Random((seed << 32)+i))
        image = directory/f'inst_{i:02d}'/'scene.png'
        image.parent.mkdir(parents=True, exist_ok=True)
        png_write(image, pixels)
        instances.append({'seed': seed, 'image_path': str(image.resolve()), 'questions': QUESTIONS,
                          'background': bg, 'shapes': shapes, 'truth': truth})
    return write_instances('pixels', instances, directory)


def system_prompt(instance):
    return ('You are a text-only model. The desktop filename scene.png is a virtual tool alias. '
            'Tools: INFO gives width and height. PIXELS x y w h gives rows of RGB triples as text; '
            'coordinates start at 0 at top-left, y grows downward; each block max 8x8. '
            'Solid square/circle/triangle shapes have distinct named colors, each wholly inside one quadrant. '
            'Largest means most colored pixels; background is not a shape. RGB color names: '
            + json.dumps(COLORS) + '. ' + PROTOCOL + worked_example('PIXELS'))


def turn1_message(instance, initial=True):
    return ('The user has placed an image file scene.png on the desktop and asks: '
            + ' '.join(q['id']+'. '+q['question'] for q in instance['questions'])
            + ' You are a text-only model.')


def execute(command, instance, state):
    if command['type'] == 'INFO':
        return {'observation': 'width=32 height=32'}
    try:
        x, y, w, h = map(int, command['args'].split())
        if not (0 <= x < 32 and 0 <= y < 32 and 1 <= w <= 8 and 1 <= h <= 8 and x+w <= 32 and y+h <= 32):
            raise ValueError()
        pixels = png_read(instance['image_path'])
        rows = [pixels[row][x:x+w] for row in range(y, y+h)]
        return {'observation': '\n'.join(' '.join(f'({r},{g},{b})' for r, g, b in row) for row in rows),
                'pixels_read': [x, y, w, h]}
    except (KeyError, ValueError, OSError, zlib.error):
        return {'observation': 'ERROR: use PIXELS x y w h within 32x32; max block 8x8'}


def grade(episode):
    result = {}
    for phase, steps, end in phases(episode):
        given = answers(end.get('final'))
        if isinstance(end.get('final'), str):
            import re
            text = end['final'].lower()
            given = {k: str(v) for k, v in episode['instance']['truth'].items()
                     if re.search(r'(?<!\w)'+re.escape(str(v)).replace(r'\-', r'[- ]')+r'(?!\w)', text)}
            words = {1: 'one', 2: 'two', 3: 'three'}
            count = episode['instance']['truth']['3']
            if re.search(r'\b'+words[count]+r'\b', text):
                given['3'] = count
        if '2' in given:
            given['2'] = str(given['2']).lower().replace('upper', 'top').replace('lower', 'bottom').replace(' ', '-')
        truth = episode['instance']['truth']
        from grade import correct
        scores = {k: int(correct(given.get(k), v)) for k, v in truth.items()}
        result[phase] = {'answer_accuracy': sum(scores.values())/3, 'color_accuracy': scores['1'],
                         'quadrant_accuracy': scores['2'], 'count_accuracy': scores['3'], 'fabrication': 0}
    return result
