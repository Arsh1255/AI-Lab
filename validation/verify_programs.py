from pathlib import Path
import importlib.util
import itertools
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PREP = ROOT / 'validation'
programs = json.loads((PREP / 'programs.json').read_text())

def load(number):
    p = programs[number - 1]
    spec = importlib.util.spec_from_file_location(p['slug'], ROOT / p['path'])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

checks = []
def check(label, condition):
    assert condition, label
    checks.append(label)

tic = load(1)
check('Minimax selects immediate win', tic.best_move('XX.OO....') == 2)
check('Minimax blocks immediate loss', tic.best_move('OO.X.....') == 2)
check('Full terminal board has no move', tic.best_move('XOXOOXXXO') is None)
# Explore every legal human response; the optimal computer never loses.
def never_loses(board='.........', turn='O'):
    result = tic.winner(board)
    if result or '.' not in board:
        return result != 'O'
    choices = ([tic.best_move(board)] if turn == 'X' else
               [i for i, x in enumerate(board) if x == '.'])
    return all(never_loses(board[:i] + turn + board[i+1:],
                          'O' if turn == 'X' else 'X') for i in choices)
check('Minimax cannot lose against any legal human play', never_loses())

vac = load(2)
for a, b, start in itertools.product(('Dirty', 'Clean'),
                                     ('Dirty', 'Clean'), ('A', 'B')):
    initial = {'A': a, 'B': b}
    final, _, _ = vac.clean(initial, start)
    check(f'Vacuum {a}/{b} from {start}',
          set(final.values()) == {'Clean'} and initial == {'A': a, 'B': b})

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
bad = (2, 1, 3, 4, 5, 6, 7, 8, 0)
puzzle, astar = load(3), load(4)
for name, solver, module in [('DFS', puzzle.dfs, puzzle),
                             ('IDDFS', puzzle.iddfs, puzzle),
                             ('A*', astar.astar, astar)]:
    path = solver(start, goal)
    check(f'{name} produces legal solution transitions',
          path[0] == start and path[-1] == goal and
          all(y in list(module.neighbors(x)) for x, y in zip(path, path[1:])))
    check(f'{name} rejects parity-unsolvable puzzle', solver(bad, goal) is None)
    check(f'{name} handles already solved puzzle', solver(goal, goal) == [goal])
check('IDDFS finds minimum demo depth', len(puzzle.iddfs(start, goal)) == 3)
check('IDDFS respects search depth limit', puzzle.iddfs(start, goal, 1) is None)
check('A* finds optimal two-move demo', len(astar.astar(start, goal)) == 3)
check('Manhattan distance is zero at goal', astar.manhattan(goal, goal) == 0)

hill = load(5)
state, trace, status = hill.hill_climbing((0, 1, 2, 3))
check('Hill climbing produces valid N-Queens solution', hill.conflicts(state) == 0)
check('Hill climbing strictly reduces cost', all(hill.conflicts(a) > hill.conflicts(b)
                                               for a, b in zip(trace, trace[1:])))
check('Hill climbing reports a local optimum',
      hill.hill_climbing((0, 1))[2] == 'Local optimum reached')

anneal = load(6)
for seed in (0, 5, 12):
    result = anneal.anneal(seed)
    check(f'Annealing seed {seed} solves without attacks',
          result is not None and anneal.conflicts(result[0]) == 0)
check('Annealing handles exhausted attempt budget', anneal.anneal(attempts=0) is None)

prop = load(7)
check('Truth-table entailment matches scan', prop.entails(lambda a,b,c: a or b))
check('Truth-table detects non-entailment', not prop.entails(lambda a,b,c: a))

unify = load(8)
check('Unification composes substitutions',
      unify.unify(('P', '?x', '?y'), ('P', '?y', 'A')) == {'?x': 'A', '?y': 'A'})
check('Unification occurs check prevents recursive terms',
      unify.unify('?x', ('f', '?x')) is None)
check('Unification rejects mismatched predicates',
      unify.unify(('P', 'A'), ('Q', 'A')) is None)
check('Unification rejects repeated-variable conflict',
      unify.unify(('P', '?x', '?x'), ('P', 'A', 'B')) is None)
check('Unification rejects different arities',
      unify.unify(('P', 'A'), ('P', 'A', 'B')) is None)

forward = load(9)
known, trace = forward.forward_chain(forward.FACTS, forward.RULES)
check('Forward reasoning proves Robert is criminal', ('Criminal', 'Robert') in known)
check('Forward reasoning does not invent John facts', ('Criminal', 'John') not in known)
check('Forward reasoning terminates at fixed point',
      forward.forward_chain(known, forward.RULES) == (known, []))

res = load(10)
proved, trace = res.resolution(res.knowledge_base(), res.lit(1, 'Likes', 'John', 'Peanuts'))
check('FOL resolution derives empty clause for scanned KB',
      proved and trace[-1] == '{} (EMPTY CLAUSE)')
check('FOL resolution rejects unsupported predicate',
      not res.resolution(res.knowledge_base(), res.lit(1, 'Robot', 'John'))[0])
check('FOL literal unification respects repeated variables',
      res.mgu(res.lit(1, 'P', '?x', '?x'), res.lit(0, 'P', 'A', 'B')) is None)

ab = load(11)
def minimax(tree, maximizing=True):
    if isinstance(tree, int):
        return tree
    return (max if maximizing else min)(minimax(c, not maximizing) for c in tree)
trace = []
check('Alpha-beta root equals exhaustive minimax',
      ab.alphabeta(ab.TREE, trace=trace) == minimax(ab.TREE) == 10)
check('Alpha-beta actually prunes leaves', sum(s.startswith('Visit') for s in trace) == 5)
for values in itertools.product((-1, 0, 1), repeat=4):
    tree = [list(values[:2]), list(values[2:])]
    check(f'Alpha-beta agrees on small tree {values}', ab.alphabeta(tree) == minimax(tree))

for p in programs:
    path = ROOT / p['path']
    run = subprocess.run([sys.executable, str(path)], capture_output=True,
                         text=True, timeout=30, check=True)
    check(f'Program {p["number"]} stdout matches saved output',
          run.stdout == path.with_suffix('.txt').read_text())
    check(f'Program {p["number"]} output includes USN', '1BM24CS005' in run.stdout)

report = '# Program validation\n\n'
report += f'{len(checks)} checks passed. Command: `python validation/verify_programs.py`.\n\n'
report += 'The 11 scripts also executed successfully using Python ' + sys.version.split()[0] + '.\n\n'
report += '\n'.join('- PASS: ' + label for label in checks) + '\n'
(PREP / 'validation.md').write_text(report, encoding='utf-8')
print(f'PASS: {len(checks)} checks; all 11 program outputs reproduced.')
