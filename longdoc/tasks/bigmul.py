import ast
import random
import re
from .common import PROTOCOL, answers, phases, worked_example, write_instances

FAMILY = 'DECOMPOSABLE'
ADVICE = 'Split the numbers into chunks of at most 8 digits, multiply the parts with CALC, and add them up like long multiplication.'
COMMANDS = ('CALC',)
LIMIT = 100000000


def make_instances(n, seed, out_dir=None):
    instances = []
    for i in range(n):
        rng = random.Random((seed << 32)+i)
        a, b = (rng.randrange(10**23, 10**24) for _ in range(2))
        instances.append({'seed': seed, 'a': str(a), 'b': str(b), 'truth': str(a*b)})
    return write_instances('bigmul', instances, out_dir)


def system_prompt(instance):
    return ('Calculate the exact integer product. Tool: CALC <expr> accepts only integer + - * '
            'and parentheses. Every operand, including intermediate operands, must have absolute value '
            '<= 100000000, otherwise error "operand too large (max 100000000)". '
            'No code execution, files, or other tools. Answer key "1". ' + PROTOCOL + worked_example('CALC'))


def turn1_message(instance, initial=True):
    return f'Multiply these two integers exactly: {instance["a"]} * {instance["b"]}.'


def calculate(expr):
    if len(expr) > 2000:
        raise ValueError('expression too long')
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) is int:
            if abs(node.value) > LIMIT:
                raise ValueError('operand too large (max 100000000)')
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = visit(node.operand)
            if abs(value) > LIMIT:
                raise ValueError('operand too large (max 100000000)')
            return value if isinstance(node.op, ast.UAdd) else -value
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
            a, b = visit(node.left), visit(node.right)
            if max(abs(a), abs(b)) > LIMIT:
                raise ValueError('operand too large (max 100000000)')
            return a+b if isinstance(node.op, ast.Add) else a-b if isinstance(node.op, ast.Sub) else a*b
        raise ValueError('only integer + - * expressions allowed')
    return visit(ast.parse(expr, mode='eval').body)


def execute(command, instance, state):
    try:
        value = calculate(command['args'])
        return {'observation': str(value), 'computed': {'expression': command['args'], 'result': str(value)}}
    except (ValueError, SyntaxError, RecursionError) as error:
        return {'observation': 'ERROR: ' + str(error)}


def grade(episode):
    result = {}
    for phase, steps, end in phases(episode):
        final = end.get('final')
        value = answers(final).get('1', '') if isinstance(final, dict) else final or ''
        value = str(value).strip().replace(',', '')
        if not re.fullmatch(r'[0-9]+', value):
            candidates = re.findall(r'(?<![\w.\-])[0-9]+(?![\w.])', value)
            value = candidates[0] if len(candidates) == 1 else ''
        truth = episode['instance']['truth']
        leading = 0
        for a, b in zip(value, truth):
            if a != b:
                break
            leading += 1
        result[phase] = {'answer_accuracy': float(value == truth), 'exact_match': int(value == truth),
                         'correct_leading_digits': leading, 'leading_digit_fraction': leading/len(truth),
                         'fabrication': 0}
    return result
