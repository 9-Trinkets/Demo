"""
Perfect Tic-Tac-Toe: minimax AI that never loses.

Board positions:
  0 | 1 | 2
  ---------
  3 | 4 | 5
  ---------
  6 | 7 | 8
"""

from __future__ import annotations

EMPTY = " "
X = "X"
O = "O"

WINS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def new_board() -> list[str]:
    return [EMPTY] * 9


def winner(board: list[str]) -> str | None:
    """Return the winning player ('X' or 'O'), or None."""
    for a, b, c in WINS:
        if board[a] == board[b] == board[c] != EMPTY:
            return board[a]
    return None


def is_full(board: list[str]) -> bool:
    return EMPTY not in board


def game_over(board: list[str]) -> bool:
    return winner(board) is not None or is_full(board)


def available_moves(board: list[str]) -> list[int]:
    return [i for i, v in enumerate(board) if v == EMPTY]


def opponent(player: str) -> str:
    return O if player == X else X


def minimax(board: list[str], player: str, maximising: bool) -> int:
    """Return the minimax score for the current board state.

    The AI ('X' by convention) is the maximising player.
    Score: +1 = X wins, -1 = O wins, 0 = draw.
    """
    w = winner(board)
    if w == X:
        return 1
    if w == O:
        return -1
    if is_full(board):
        return 0

    if maximising:
        best = -2
        for move in available_moves(board):
            board[move] = player
            score = minimax(board, opponent(player), False)
            board[move] = EMPTY
            best = max(best, score)
        return best
    else:
        best = 2
        for move in available_moves(board):
            board[move] = player
            score = minimax(board, opponent(player), True)
            board[move] = EMPTY
            best = min(best, score)
        return best


def best_move(board: list[str], ai_player: str) -> int:
    """Return the index of the best move for *ai_player*."""
    maximising = ai_player == X
    best_score = -2 if maximising else 2
    best_idx = -1

    for move in available_moves(board):
        board[move] = ai_player
        score = minimax(board, opponent(ai_player), not maximising)
        board[move] = EMPTY
        if maximising and score > best_score:
            best_score, best_idx = score, move
        elif not maximising and score < best_score:
            best_score, best_idx = score, move

    return best_idx


def render(board: list[str]) -> str:
    rows = []
    for r in range(3):
        rows.append(" | ".join(board[r * 3 + c] for c in range(3)))
    return "\n---------\n".join(rows)


def play_game(human_player: str = O) -> None:
    """Interactive CLI game: human vs. perfect AI."""
    board = new_board()
    ai = opponent(human_player)
    current = X  # X always goes first

    print("Tic-Tac-Toe — you are '{}'".format(human_player))
    print("Board positions: 0-8 (top-left to bottom-right)\n")

    while not game_over(board):
        print(render(board))
        print()

        if current == human_player:
            while True:
                try:
                    move = int(input("Your move (0-8): "))
                    if 0 <= move <= 8 and board[move] == EMPTY:
                        break
                    print("Invalid move. Try again.")
                except ValueError:
                    print("Enter a number 0-8.")
        else:
            move = best_move(board, ai)
            print("AI plays:", move)

        board[move] = current
        current = opponent(current)

    print(render(board))
    print()
    w = winner(board)
    if w:
        print("{} wins!".format(w))
    else:
        print("It's a draw!")


if __name__ == "__main__":
    play_game()
