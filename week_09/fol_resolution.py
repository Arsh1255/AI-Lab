"""Program 10: First-Order Logic using Resolution."""

from collections import deque
from itertools import count

# Literal = (sign, predicate, arguments); sign 1 means positive.
def lit(sign, predicate, *args):
    return (sign, predicate, tuple(args))

def apply(term, theta):
    while term in theta:
        term = theta[term]
    return term

def mgu(a, b):
    if a[1] != b[1] or len(a[2]) != len(b[2]):
        return None
    theta = {}
    for x, y in zip(a[2], b[2]):
        x, y = apply(x, theta), apply(y, theta)
        if x == y:
            continue
        if x.startswith('?'):
            theta[x] = y
        elif y.startswith('?'):
            theta[y] = x
        else:
            return None
    return theta

def replace(clause, theta):
    return frozenset((s, p, tuple(apply(x, theta) for x in args))
                     for s, p, args in clause)

def fresh(clause, serial):
    names = {x: f'{x}_{serial}' for _, _, args in clause
             for x in args if x.startswith('?')}
    return replace(clause, names)

def display(clause):
    if not clause:
        return '{} (EMPTY CLAUSE)'
    return ' OR '.join(('' if s else '~') + p + '(' +
                       ','.join(args) + ')' for s, p, args in sorted(clause))

def resolution(kb, query, max_steps=1000):
    negated = frozenset({(1 - query[0], query[1], query[2])})
    queue = deque([(negated, [display(negated)])])
    seen, serial = {negated}, count()
    for _ in range(max_steps):
        if not queue:
            return False, []
        support, proof = queue.popleft()
        for rule in kb:
            other = fresh(rule, next(serial))
            for a in sorted(support):
                for b in sorted(other):
                    if a[0] == b[0]:
                        continue
                    theta = mgu(a, b)
                    if theta is None:
                        continue
                    clause = replace((support - {a}) | (other - {b}), theta)
                    trace = proof + [display(clause)]
                    if not clause:
                        return True, trace
                    if clause not in seen:
                        seen.add(clause)
                        queue.append((clause, trace))
    raise RuntimeError('Resolution step limit reached; result UNKNOWN.')

def knowledge_base():
    P, N = 1, 0
    return [frozenset(c) for c in [
        [lit(N, 'Food', '?x'), lit(P, 'Likes', 'John', '?x')],
        [lit(P, 'Food', 'Apples')], [lit(P, 'Food', 'Vegetables')],
        [lit(N, 'Eats', '?x', '?y'), lit(P, 'Killed', '?x'),
         lit(P, 'Food', '?y')],
        [lit(P, 'Eats', 'Anil', 'Peanuts')], [lit(P, 'Alive', 'Anil')],
        [lit(N, 'Eats', 'Anil', '?x'), lit(P, 'Eats', 'Harry', '?x')],
        [lit(N, 'Alive', '?x'), lit(N, 'Killed', '?x')],
        [lit(P, 'Killed', '?x'), lit(P, 'Alive', '?x')],
    ]]

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    query = lit(1, 'Likes', 'John', 'Peanuts')
    print('Query: Likes(John,Peanuts)')
    print('Resolution starts with the negated query:')
    proved, trace = resolution(knowledge_base(), query)
    for step, clause in enumerate(trace):
        print(f'{step}: {clause}')
    print('KB entails Likes(John,Peanuts):', proved)
