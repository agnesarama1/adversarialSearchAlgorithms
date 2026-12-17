import unittest
from unittest.mock import patch
import chess
from evaluation import evaluate
from search import FEN, MATE, search, starting_board


class SearchTests(unittest.TestCase):
    def test_assignment(self):
        for color, count in [(True, 8), (False, 28)]:
            board = starting_board(color)
            self.assertEqual(board.fen(), FEN if color else FEN.replace(" w ", " b "))
            self.assertEqual(board.legal_moves.count(), count)
            for depth in range(1, 4):
                with self.subTest(color=color, depth=depth):
                    original = board.fen()
                    full = search(board, depth, pruning=False)
                    cut = search(board, depth)
                    self.assertEqual((full.pv, full.score), (cut.pv, cut.score))
                    self.assertEqual(board.fen(), original)
                    self.assertFalse(board.move_stack)
                    if depth == 1:
                        self.assertEqual(full.nodes, count + 1)
                        self.assertEqual(full.nodes, cut.nodes)
                    else:
                        self.assertLess(cut.nodes, full.nodes)
                    replay = board.copy()
                    self.assertEqual(len(cut.pv), depth)
                    for move in cut.pv:
                        self.assertIn(move, replay.legal_moves)
                        replay.push(move)
                    self.assertEqual(evaluate(replay), cut.score)

    def test_mate_at_horizon(self):
        board = chess.Board("7k/8/5KQ1/8/8/8/8/8 w - - 0 1")
        for position, sign in [(board, 1), (board.mirror(), -1)]:
            result = search(position, 1)
            self.assertEqual(result.score, sign * (MATE - 1))
            position.push(result.best_move)
            self.assertTrue(position.is_checkmate())
            self.assertEqual(search(position, 0).score, sign * MATE)

    def test_draws(self):
        for fen in ["7k/5K2/6Q1/8/8/8/8/8 b - - 0 1",
                    "7k/8/8/8/8/8/8/K7 w - - 0 1"]:
            result = search(chess.Board(fen), 2)
            self.assertEqual((result.score, result.nodes, result.best_move), (0, 1, None))

    def test_symmetry(self):
        board = starting_board(True)
        board.push_san("Qxd5")
        self.assertGreater(evaluate(board), 800)
        self.assertEqual(evaluate(board), -evaluate(board.mirror()))

    @patch("search.evaluate", return_value=0)
    def test_ties_keep_first_move(self, _evaluate):
        board = chess.Board()
        first = next(iter(board.legal_moves))
        for pruning in (False, True):
            self.assertEqual(search(board, 2, pruning=pruning).best_move, first)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            search(chess.Board(), -1)
        with self.assertRaises(ValueError):
            search(chess.Board.empty(), 2)

    def test_fivefold_repetition(self):
        board = chess.Board()
        for move in ["g1f3", "g8f6", "f3g1", "f6g8"] * 4:
            board.push_uci(move)
        result = search(board, 1)
        self.assertEqual((result.nodes, result.score, result.pv), (1, 0, ()))
        board.pop()
        self.assertIsNotNone(search(board, 1).best_move)

    def test_depth_four_reference_lines(self):
        for color, score, line in [
            (True, 962, "1. Qxd5 f5 2. Qb7+ Kh6"),
            (False, -98, "1...Qxd4 2. Kh3 Qd7+ 3. Qf5"),
        ]:
            board = starting_board(color)
            result = search(board, 4)
            self.assertEqual((result.score, board.variation_san(result.pv)), (score, line))
