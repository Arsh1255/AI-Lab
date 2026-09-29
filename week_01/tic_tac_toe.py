"""Program 1: Tic-Tac-Toe using Minimax."""

from functools import lru_cache

LINES = ((0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6))

def winner(board):
    for a, b, c in LINES:
        if board[a] != '.' and board[a] == board[b] == board[c]:
            return board[a]
    return None

@lru_cache(None)
def minimax(board, turn):
    result = winner(board)
    if result:
        return 1 if result == 'X' else -1
    if '.' not in board:
        return 0
    scores = []
    for i, value in enumerate(board):
        if value == '.':
            next_board = board[:i] + turn + board[i + 1:]
            other = 'O' if turn == 'X' else 'X'
            scores.append(minimax(next_board, other))
    return max(scores) if turn == 'X' else min(scores)

def best_move(board):
    choices = [i for i, cell in enumerate(board) if cell == '.']
    if winner(board) or not choices:
        return None
    return max(choices, key=lambda i: minimax(
        board[:i] + 'X' + board[i + 1:], 'O'))

def show(board):
    for i in range(0, 9, 3):
        print(' | '.join(board[i:i + 3]))

def play():
    board, turn = '.' * 9, 'O'
    show(board)
    while not winner(board) and '.' in board:
        if turn == 'X':
            i = best_move(board)
            print('Computer chooses:', i + 1)
        else:
            try:
                i = int(input('Choose a square (1-9): ')) - 1
                if not 0 <= i < 9 or board[i] != '.':
                    print('Choose an empty square from 1 to 9.')
                    continue
            except ValueError:
                print('Enter a number from 1 to 9.')
                continue
        board = board[:i] + turn + board[i + 1:]
        show(board)
        turn = 'X' if turn == 'O' else 'O'
    print('Winner: ' + winner(board) if winner(board) else 'Draw')

if __name__ == '__main__':
    import sys
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    if '--play' in sys.argv:
        play()
    else:
        board = 'XX.OO....'
        print('Minimax demonstration: computer X to move')
        show(board)
        i = best_move(board)
        print('Computer chooses square:', i + 1)
        board = board[:i] + 'X' + board[i + 1:]
        show(board)
        print('Winner:', winner(board))
        print('Use --play for an interactive game.')
