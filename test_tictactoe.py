"""Tests for Perfect Tic-Tac-Toe."""

import pytest
from tictactoe import (
    EMPTY, X, O,
    new_board, winner, is_full, game_over,
    available_moves, opponent, minimax, best_move, render,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def board_from(cells: str) -> list[str]:
    """Create a board from a 9-char string: 'X', 'O', or '.' for empty."""
    assert len(cells) == 9
    return [EMPTY if c == "." else c for c in cells]


# ---------------------------------------------------------------------------
# Basic board utilities
# ---------------------------------------------------------------------------

class TestNewBoard:
    def test_nine_cells(self):
        assert len(new_board()) == 9

    def test_all_empty(self):
        assert all(c == EMPTY for c in new_board())


class TestWinner:
    def test_no_winner_empty(self):
        assert winner(new_board()) is None

    def test_x_wins_top_row(self):
        b = board_from("XXX......")
        assert winner(b) == X

    def test_o_wins_middle_row(self):
        b = board_from("...OOO...")
        assert winner(b) == O

    def test_x_wins_column(self):
        b = board_from("X..X..X..")
        assert winner(b) == X

    def test_o_wins_diagonal(self):
        b = board_from("O...O...O")
        assert winner(b) == O

    def test_x_wins_anti_diagonal(self):
        b = board_from("..X.X.X..")
        assert winner(b) == X

    def test_no_winner_full_draw(self):
        b = board_from("XOXOOXXXO")  # Draw position
        assert winner(b) is None


class TestIsFull:
    def test_empty_not_full(self):
        assert not is_full(new_board())

    def test_full_board(self):
        b = board_from("XOXOOXXXO")
        assert is_full(b)

    def test_partial_not_full(self):
        b = board_from("XO.......")
        assert not is_full(b)


class TestGameOver:
    def test_empty_not_over(self):
        assert not game_over(new_board())

    def test_winner_is_over(self):
        b = board_from("XXX......")
        assert game_over(b)

    def test_full_draw_is_over(self):
        b = board_from("XOXOOXXXO")
        assert game_over(b)


class TestAvailableMoves:
    def test_empty_board_all_moves(self):
        assert available_moves(new_board()) == list(range(9))

    def test_partial_board(self):
        b = board_from("XO.......")
        assert available_moves(b) == [2, 3, 4, 5, 6, 7, 8]

    def test_full_board_no_moves(self):
        b = board_from("XOXOOXXXO")
        assert available_moves(b) == []


class TestOpponent:
    def test_x_opponent_is_o(self):
        assert opponent(X) == O

    def test_o_opponent_is_x(self):
        assert opponent(O) == X


# ---------------------------------------------------------------------------
# Minimax scoring
# ---------------------------------------------------------------------------

class TestMinimax:
    def test_x_wins_immediately(self):
        # X has already won — score should be +1
        b = board_from("XXX......")
        assert minimax(b, O, False) == 1

    def test_o_wins_immediately(self):
        b = board_from("...OOO...")
        assert minimax(b, X, True) == -1

    def test_draw_returns_zero(self):
        b = board_from("XOXOOXXXO")
        # No one won and board is full
        assert minimax(b, X, True) == 0

    def test_x_can_win_in_one(self):
        # X needs to play position 2 to win
        b = board_from("XX......O")
        # Maximising, X to play: best outcome is +1
        score = minimax(b, X, True)
        assert score == 1

    def test_o_can_win_in_one(self):
        # O needs to play position 5 to win
        b = board_from("...OO.X.X")
        score = minimax(b, O, False)
        assert score == -1


# ---------------------------------------------------------------------------
# Best-move selection
# ---------------------------------------------------------------------------

class TestBestMove:
    def test_take_winning_move_x(self):
        # X can win by playing position 2
        b = board_from("XX.O.O...")
        move = best_move(b, X)
        assert move == 2

    def test_take_winning_move_o(self):
        # O has top row (0,1) and wins immediately at 2; after the move O has won
        b = board_from("OO..X..X.")
        move = best_move(b, O)
        b[move] = O
        assert winner(b) == O

    def test_block_opponent_win(self):
        # O must block X from winning at position 2
        b = board_from("XX.OO....")
        # Wait — O wins here directly (position 6 for O win)
        # Let's make a board where X threatens only and O must block:
        b = board_from("XX......O")  # X threatens positions 2 (XX.)
        move = best_move(b, O)
        assert move == 2  # O must block

    def test_play_valid_on_empty(self):
        # All moves are equally optimal from an empty board; just verify validity
        b = new_board()
        move = best_move(b, X)
        assert 0 <= move <= 8
        assert b[move] == EMPTY

    def test_returns_valid_index(self):
        b = board_from("XO.OX....")
        move = best_move(b, X)
        assert 0 <= move <= 8
        assert b[move] == EMPTY


# ---------------------------------------------------------------------------
# AI never loses (exhaustive game simulations)
# ---------------------------------------------------------------------------

def simulate(board: list[str], current: str, ai: str) -> str | None:
    """Play out a game with AI on both sides (or just one). Returns winner."""
    if game_over(board):
        return winner(board)
    if current == ai or True:  # AI plays all moves for exhaustive test
        move = best_move(board, current)
    board[move] = current
    return simulate(board, opponent(current), ai)


def exhaustive_results(ai: str) -> list[str | None]:
    """Collect outcomes of all possible games when AI plays as *ai*."""
    results: list[str | None] = []

    def play(board: list[str], current: str):
        if game_over(board):
            results.append(winner(board))
            return
        if current == ai:
            move = best_move(board, ai)
            board[move] = current
            play(board, opponent(current))
            board[move] = EMPTY
        else:
            for move in available_moves(board):
                board[move] = current
                play(board, opponent(current))
                board[move] = EMPTY

    play(new_board(), X)
    return results


class TestAINeverLoses:
    def test_ai_as_x_never_loses(self):
        """When AI plays X, it should never lose (all outcomes are X-win or draw)."""
        results = exhaustive_results(X)
        assert len(results) > 0
        for r in results:
            assert r != O, f"AI (X) lost — final winner was O"

    def test_ai_as_o_never_loses(self):
        """When AI plays O, it should never lose (all outcomes are O-win or draw)."""
        results = exhaustive_results(O)
        assert len(results) > 0
        for r in results:
            assert r != X, f"AI (O) lost — final winner was X"


# ---------------------------------------------------------------------------
# Render
# ---------------------------------------------------------------------------

class TestRender:
    def test_render_empty(self):
        out = render(new_board())
        assert out.count("|") == 6
        assert out.count("---------") == 2

    def test_render_contains_pieces(self):
        b = board_from("XO.......")
        out = render(b)
        assert "X" in out
        assert "O" in out
