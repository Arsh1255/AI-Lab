"""Program 4: A* Search for the 8-Puzzle."""

import heapq


def neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new = list(state)
            other = nr * 3 + nc
            new[blank], new[other] = new[other], new[blank]
            yield tuple(new)

def solvable(start, goal):
    for state in (start, goal):
        if len(state) != 9 or set(state) != set(range(9)):
            raise ValueError('A board must contain 0 to 8 exactly once.')
    def parity(state):
        a = [x for x in state if x]
        return sum(a[i] > a[j] for i in range(8)
                   for j in range(i + 1, 8)) % 2
    return parity(start) == parity(goal)

def show_path(path):
    for step, state in enumerate(path):
        print(f'Step {step}:')
        for i in range(0, 9, 3):
            print(' '.join(str(x) if x else '_' for x in state[i:i+3]))


def manhattan(state, goal):
    total = 0
    for i, tile in enumerate(state):
        if tile:
            j = goal.index(tile)
            total += abs(i // 3 - j // 3) + abs(i % 3 - j % 3)
    return total

def astar(start, goal):
    if not solvable(start, goal):
        return None
    queue = [(manhattan(start, goal), 0, start)]
    best, parents = {start: 0}, {start: None}
    while queue:
        _, cost, state = heapq.heappop(queue)
        if cost != best[state]:
            continue
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parents[state]
            return path[::-1]
        for nxt in neighbors(state):
            new_cost = cost + 1
            if new_cost < best.get(nxt, float('inf')):
                best[nxt], parents[nxt] = new_cost, state
                score = new_cost + manhattan(nxt, goal)
                heapq.heappush(queue, (score, new_cost, nxt))
    return None

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    print('Heuristic: Manhattan distance; f(n) = g(n) + h(n)')
    path = astar(start, goal)
    print('Optimal moves:', len(path) - 1)
    show_path(path)
