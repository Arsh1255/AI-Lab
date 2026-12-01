"""Program 11: Alpha-Beta Pruning."""

from math import inf

TREE = [[[10, 9], [14, 18]], [[5, 4], [50, 3]]]

def alphabeta(node, maximizing=True, alpha=-inf, beta=inf,
              trace=None, path='Root'):
    if trace is None:
        trace = []
    if isinstance(node, int):
        trace.append(f'Visit {path}: {node}')
        return node
    if not node:
        raise ValueError('Internal nodes must have children.')
    value = -inf if maximizing else inf
    for i, child in enumerate(node):
        result = alphabeta(child, not maximizing, alpha, beta,
                           trace, f'{path}.{i + 1}')
        if maximizing:
            value = max(value, result)
            alpha = max(alpha, value)
        else:
            value = min(value, result)
            beta = min(beta, value)
        if alpha >= beta and i < len(node) - 1:
            trace.append(f'PRUNE {path}: alpha={alpha} >= beta={beta}')
            break
    return value

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    print('Leaf values: 10, 9, 14, 18, 5, 4, 50, 3')
    trace = []
    value = alphabeta(TREE, trace=trace)
    for line in trace:
        print(line)
    print('Optimal root value:', value)
    print('Chosen action: Branch 1')
    print('Leaves visited:', sum(x.startswith('Visit') for x in trace), '/ 8')
