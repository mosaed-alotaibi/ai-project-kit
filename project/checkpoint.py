#!/usr/bin/env python3
"""Optional structural checkpoint using Python 3.9 or newer."""
import argparse
import datetime
import pathlib
import re
import subprocess
import sys

FILES = ('GOALS.md', 'docs/ROADMAP.md', 'docs/PRODUCTS.md', 'PROGRESS.md')


class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def parse(texts, root=None):
    for line in texts[1].splitlines():
        if re.match(r'^\s*(?:[-*+]|[0-9]+\.)\s*\[[ xX]\]', line):
            require(line.startswith(('- [ ] ', '- [x] ')), 'malformed acceptance check')
    markers = any(re.search(r'^## |^- \[[ xX]\]', text, re.M) for text in texts)
    if not markers:
        return None
    goals, challenges, products, checks = {}, {}, {}, {}
    for index, target in enumerate((goals, challenges, products)):
        current = None
        for line in texts[index].splitlines():
            if line.startswith('## '):
                parts = [part.strip() for part in line[3:].split('|')]
                kind = ('G', 'C', 'P')[index]
                require(len(parts) == (2 if index == 0 else 4), 'malformed heading')
                key = parts[0]
                require(re.fullmatch(kind + r'[1-9][0-9]*', key) and key not in target, 'invalid or duplicate ID')
                require(bool(parts[-1]), 'empty title')
                if index == 1:
                    require(parts[2] in ('planned', 'active', 'blocked', 'complete'), 'invalid challenge state')
                if index == 2:
                    require(parts[2] in ('proposed', 'active', 'maintained', 'retired'), 'invalid product state')
                target[key] = parts
                current = key
            elif re.match(r'^- \[([^\]]?\]|[^\]]*\] A[0-9])', line):
                require(index == 1 and current is not None, 'check outside challenge')
                match = re.fullmatch(r'- \[([ x])\] (A[1-9][0-9]*) \| ([^|]+) \| ([^|]+)', line)
                require(match is not None, 'malformed acceptance check')
                state, key, description, proof = match.groups()
                description, proof = description.strip(), proof.strip()
                check_key = (current, key)
                require(check_key not in checks and description and proof, 'duplicate or empty acceptance check')
                require(state == 'x' or proof == '-', 'unchecked check must use - evidence')
                if state == 'x':
                    path = pathlib.PurePosixPath(proof)
                    require(proof != '-' and not path.is_absolute() and '..' not in path.parts
                            and '\\' not in proof and ':' not in proof, 'unsafe evidence path')
                    if root is not None:
                        resolved = (root / proof).resolve()
                        require(root in resolved.parents and resolved.is_file() and resolved.stat().st_size > 0,
                                'missing, empty, or escaping evidence file')
                checks[check_key] = (state, description, proof)
    require(goals and challenges and products, 'missing goals, challenges, or products')
    for key, parts in challenges.items():
        require(parts[1] in goals, 'challenge references unknown goal')
        own = [value for (owner, _), value in checks.items() if owner == key]
        require(own, 'challenge has no acceptance checks')
        if parts[2] == 'complete':
            require(all(value[0] == 'x' for value in own), 'completed challenge has unchecked acceptance')
    for parts in products.values():
        links = [link.strip() for link in parts[1].split(',')]
        require(len(links) == len(set(links)) and all(link in challenges for link in links),
                'product references duplicate or unknown challenge')
    blocks = re.split(r'(?m)^## ', texts[3])
    require(len(blocks) > 1, 'missing progress handoff')
    latest = blocks[1].strip()
    require(bool(latest), 'empty progress heading')
    heading = latest.splitlines()[0]
    match = re.fullmatch(r'(\d{4}-\d{2}-\d{2}) \| (.+)', heading)
    require(match is not None, 'malformed progress heading')
    try:
        datetime.date.fromisoformat(match.group(1))
    except ValueError:
        raise Invalid('invalid progress date')
    fields = {}
    for line in latest.splitlines()[1:]:
        if line.startswith('**'):
            match = re.fullmatch(r'\*\*([^*]+)\*\*\s+(.+)', line)
            require(match is not None, 'malformed progress field')
            name, value = match.groups()
            require(name not in fields and value.strip(), 'duplicate or empty progress field')
            fields[name] = value.strip()
    required = ('Scope', 'Baseline', 'Acceptance', 'Result', 'Evidence', 'Next')
    require(all(name in fields for name in required), 'missing progress field')
    scope = fields['Scope'].split()
    require(len(scope) == len(set(scope)) and all(key in {**goals, **challenges, **products} for key in scope),
            'invalid progress scope')
    require(len(scope) == 3 and sum(key in goals for key in scope) == 1
            and sum(key in challenges for key in scope) == 1 and sum(key in products for key in scope) == 1,
            'progress scope requires one goal, challenge, and product')
    goal = next(key for key in scope if key in goals)
    challenge = next(key for key in scope if key in challenges)
    product = next(key for key in scope if key in products)
    require(challenges[challenge][1] == goal and challenge in
            [key.strip() for key in products[product][1].split(',')], 'progress scope is not linked')
    return goals, challenges, products, checks, latest, fields


def git(root, *args):
    result = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True, encoding='utf-8')
    require(result.returncode == 0, 'Git baseline unavailable')
    return result.stdout.strip('\n')


def closeout(root, base, current):
    require(current is not None, 'EMPTY cannot close out')
    commit = git(root, 'rev-parse', '--verify', '--end-of-options', base + '^{commit}')
    top = pathlib.Path(git(root, 'rev-parse', '--show-toplevel')).resolve()
    prefix = root.relative_to(top).as_posix()
    prefix = '' if prefix == '.' else prefix + '/'
    texts = [git(root, 'show', commit + ':' + prefix + name) for name in FILES]
    previous = parse(texts)
    if previous is None:
        return
    require(previous[4] != current[4], 'latest progress handoff unchanged from baseline')
    drift = any(set(previous[index]) != set(current[index]) for index in range(4))
    for index in range(3):
        old, new = previous[index], current[index]
        for key, value in old.items():
            if key not in new:
                drift = True
            elif index:
                drift |= value[1] != new[key][1]
                terminal = 'complete' if index == 1 else 'retired'
                drift |= value[2] == terminal and new[key][2] != terminal
    for key, value in previous[3].items():
        new = current[3].get(key)
        drift |= new is None or (new is not None and (value[1] != new[1] or (value[0] == 'x' and new[0] != 'x')))
    require(not drift or 'Scope change' in current[5], 'scope drift needs a Scope change explanation')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', help='Git commit or revision for structural closeout')
    args = parser.parse_args(argv)
    root = pathlib.Path(__file__).resolve().parent
    try:
        texts = [(root / name).read_text(encoding='utf-8') for name in FILES]
        current = parse(texts, root)
        if args.base is not None:
            closeout(root, args.base, current)
        if current is None:
            print('EMPTY — no verification performed; structural-only')
        else:
            counts = [len(part) for part in current[:4]]
            checked = sum(value[0] == 'x' for value in current[3].values())
            print(('PASS — {} goals, {} challenges, {} products, {} checks '
                   '({} checked, {} open); structural-only').format(*counts, checked, counts[3] - checked))
        return 0
    except (OSError, RuntimeError, ValueError) as error:
        print('FAIL — {}; structural-only'.format(error))
        return 1


if __name__ == '__main__':
    sys.exit(main())
