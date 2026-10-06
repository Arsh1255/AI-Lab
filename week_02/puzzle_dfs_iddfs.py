"""Program 3: 8-Puzzle using DFS and Iterative Deepening."""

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


def dfs(start, goal):
    if not solvable(start, goal):
        return None
    stack, parents = [start], {start: None}
    while stack:
        state = stack.pop()
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parents[state]
            return path[::-1]
        for nxt in reversed(list(neighbors(state))):
            if nxt not in parents:
                parents[nxt] = state
                stack.append(nxt)
    return None

def depth_limited(path, goal, limit):
    if path[-1] == goal:
        return path[:]
    if limit == 0:
        return None
    for nxt in neighbors(path[-1]):
        if nxt not in path:
            result = depth_limited(path + [nxt], goal, limit - 1)
            if result is not None:
                return result
    return None

def iddfs(start, goal, max_depth=31):
    if not solvable(start, goal):
        return None
    for limit in range(max_depth + 1):
        path = depth_limited([start], goal, limit)
        if path is not None:
            return path
    return None

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    for name, search in [('DFS', dfs), ('IDDFS', iddfs)]:
        path = search(start, goal)
        print(f'{name}: {len(path) - 1} moves')
        show_path(path)
