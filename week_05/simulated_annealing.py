"""Program 6: 8-Queens using Simulated Annealing."""

import math
import random


def conflicts(state):
    return sum(state[a] == state[b] or
               abs(state[a] - state[b]) == b - a
               for a in range(len(state))
               for b in range(a + 1, len(state)))

def show_board(state):
    for row in range(len(state)):
        print(' '.join('Q' if state[col] == row else '.'
                       for col in range(len(state))))


def anneal(seed=5, attempts=30, steps=20000):
    rng = random.Random(seed)
    for attempt in range(1, attempts + 1):
        state = [rng.randrange(8) for _ in range(8)]
        initial = state[:]
        temperature = 8.0
        for step in range(steps):
            cost = conflicts(state)
            if cost == 0:
                return state, initial, attempt, step
            nxt = state[:]
            col = rng.randrange(8)
            rows = [r for r in range(8) if r != state[col]]
            nxt[col] = rng.choice(rows)
            delta = conflicts(nxt) - cost
            if delta <= 0 or rng.random() < math.exp(-delta / temperature):
                state = nxt
            temperature = max(0.01, temperature * 0.9995)
        if conflicts(state) == 0:
            return state, initial, attempt, steps
    return None

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    print('8-Queens | fixed seed: 5 | geometric cooling')
    result = anneal()
    if result is None:
        print('No solution within the configured search budget.')
    else:
        state, initial, attempt, step = result
        print('Initial state:', initial)
        print('Solution found | restart:', attempt, '| steps:', step)
        print('Final state:', state, '| conflicts:', conflicts(state))
        show_board(state)
