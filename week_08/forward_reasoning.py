"""Program 9: First-Order Logic using Forward Reasoning."""

from itertools import product

FACTS = {
    ('American', 'Robert'), ('Missile', 'T1'),
    ('Owns', 'A', 'T1'), ('Enemy', 'A', 'America')
}
RULES = [
    ([('Missile', '?m')], ('Weapon', '?m')),
    ([('Enemy', '?n', 'America')], ('Hostile', '?n')),
    ([('Missile', '?m'), ('Owns', 'A', '?m')],
     ('Sells', 'Robert', '?m', 'A')),
    ([('American', '?p'), ('Weapon', '?w'),
      ('Sells', '?p', '?w', '?n'), ('Hostile', '?n')],
     ('Criminal', '?p')),
]

def ground(atom, theta):
    return tuple(theta.get(item, item) for item in atom)

def forward_chain(facts, rules):
    known, trace = set(facts), []
    constants = sorted({arg for fact in facts for arg in fact[1:]})
    constants = sorted(set(constants) | {
        arg for body, head in rules for atom in body + [head]
        for arg in atom[1:] if not arg.startswith('?')})
    while True:
        added = set()
        for body, head in rules:
            variables = sorted({arg for atom in body + [head]
                                for arg in atom[1:] if arg.startswith('?')})
            for values in product(constants, repeat=len(variables)):
                theta = dict(zip(variables, values))
                if all(ground(atom, theta) in known for atom in body):
                    added.add(ground(head, theta))
        added -= known
        if not added:
            return known, trace
        trace.append(sorted(added))
        known.update(added)

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    known, trace = forward_chain(FACTS, RULES)
    for round_no, additions in enumerate(trace, 1):
        print(f'Round {round_no}:')
        for fact in additions:
            print('  Inferred:', fact)
    for query in [('Criminal', 'Robert'), ('Criminal', 'John')]:
        status = 'PROVED' if query in known else 'NOT PROVED'
        print('Query:', query, '->', status)
