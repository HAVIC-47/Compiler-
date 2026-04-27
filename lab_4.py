import sys
import os
import copy

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass


def build_grammar(lines):
    rules = {}
    for line in lines:
        if '->' in line:
            head, body = line.split('->', 1)
        elif '→' in line:
            head, body = line.split('→', 1)
        else:
            continue
        head = head.strip()
        for prod in body.split('|'):
            prod = prod.strip()
            if head not in rules:
                rules[head] = []
            rules[head].append(prod)
    return rules


def load_cases(path):
    cases = []
    buffer = []
    with open(path, 'r', encoding='utf-8') as fh:
        for raw in fh:
            text = raw.strip()
            if text.startswith('#'):
                continue
            if not text:
                if buffer:
                    cases.append(build_grammar(buffer))
                    buffer = []
                continue
            buffer.append(text)
    if buffer:
        cases.append(build_grammar(buffer))
    return cases


def remove_direct_recursion(rules):
    updated = {}
    for head in rules:
        recursive = []
        safe = []
        for prod in rules[head]:
            if prod.startswith(head) and len(prod) > len(head):
                recursive.append(prod[len(head):])
            else:
                safe.append(prod)

        if recursive:
            prime = head + "'"
            while prime in rules or prime in updated:
                prime += "'"
            updated[head] = [s + prime for s in safe] if safe else [prime]
            updated[prime] = [r + prime for r in recursive] + ['ε']
        else:
            updated[head] = list(rules[head])
    return updated


def remove_indirect_recursion(rules):
    heads = list(rules.keys())

    for outer in range(len(heads)):
        current = heads[outer]

        for inner in range(outer):
            earlier = heads[inner]
            expanded = []
            for prod in rules[current]:
                if prod.startswith(earlier):
                    tail = prod[len(earlier):]
                    for sub in rules[earlier]:
                        if sub == 'ε':
                            expanded.append(tail if tail else 'ε')
                        else:
                            expanded.append(sub + tail)
                else:
                    expanded.append(prod)
            rules[current] = expanded

        rules = remove_direct_recursion(rules)

    return rules


def display_grammar(rules):
    for head in rules:
        body = ' | '.join(rules[head])
        print(f"  {head} -> {body}")


def show_case(index, before, after):
    print('\n' + '=' * 56)
    print(f'Problem {index:02d}')
    print('-' * 56)
    print('Input:')
    display_grammar(before)
    print('Solution:')
    display_grammar(after)
    print('=' * 56)


def run():
    filename = sys.argv[1] if len(sys.argv) > 1 else 'grammar.txt'
    if not os.path.isabs(filename):
        candidate = os.path.join(os.path.dirname(__file__) or '.', filename)
        target = candidate if os.path.exists(candidate) else filename
    else:
        target = filename

    cases = load_cases(target)

    for index, gram in enumerate(cases, start=1):
        snapshot = copy.deepcopy(gram)
        result = remove_indirect_recursion(gram)
        show_case(index, snapshot, result)


if __name__ == '__main__':
    run()
