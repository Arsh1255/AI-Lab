"""Program 5: N-Queens using Hill Climbing."""

def conflicts(state):
    return sum(state[a] == state[b] or
               abs(state[a] - state[b]) == b - a
               for a in range(len(state))
               for b in range(a + 1, len(state)))

def show_board(state):
    for row in range(len(state)):
        print(' '.join('Q' if state[col] == row else '.'
                       for col in range(len(state))))


def hill_climbing(initial):
    current = tuple(initial)
    if sorted(current) != list(range(len(current))):
        raise ValueError('Use a permutation: one queen per row/column.')
    trace = [current]
    while conflicts(current):
        candidates = []
        for a in range(len(current)):
            for b in range(a + 1, len(current)):
                nxt = list(current)
                nxt[a], nxt[b] = nxt[b], nxt[a]
                candidates.append(tuple(nxt))
        best = min(candidates, key=lambda x: (conflicts(x), x))
        if conflicts(best) >= conflicts(current):
            return current, trace, 'Local optimum reached'
        current = best
        trace.append(current)
    return current, trace, 'Solution found'

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    print('4-Queens; neighbor = swap two queen rows')
    state, trace, status = hill_climbing((0, 1, 2, 3))
    for item in trace:
        print('State:', list(item), '| conflicts:', conflicts(item))
    print(status)
    show_board(state)
