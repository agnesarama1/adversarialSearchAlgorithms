"""Depth-limited chess search. Positive scores favor White."""
from dataclasses import dataclass

import chess

from evaluation import VALUE, evaluate

FEN = "8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1"
MATE = 100_000
INF = MATE * 2


def starting_board(color: chess.Color) -> chess.Board:
    board = chess.Board(FEN)
    board.turn = color
    return board


def priority(board: chess.Board, move: chess.Move) -> int:
    """Promotions and valuable captures by cheap attackers first."""
    victim = board.piece_type_at(move.to_square)
    if victim is None and board.is_en_passant(move):
        victim = chess.PAWN
    gain = VALUE[move.promotion or 0] + VALUE[victim or 0]
    return 10 * gain - VALUE[board.piece_type_at(move.from_square)] if gain else 0


@dataclass(frozen=True)
class Result:
    score: int
    pv: tuple[chess.Move, ...]
    nodes: int

    @property
    def best_move(self) -> chess.Move | None:
        return self.pv[0] if self.pv else None


def search(board: chess.Board, depth: int, *, pruning: bool = True) -> Result:
    """MiniMax with optional Alpha-Beta cutoffs. Depth counts half-moves."""
    if depth < 0 or not board.is_valid():
        raise ValueError("Expected a valid board and nonnegative depth")
    nodes = 0

    def visit(remaining, alpha, beta):
        nonlocal nodes
        nodes += 1
        white = board.turn
        # At the horizon only existence matters. Else reuse moves for sorting.
        legal = board.generate_legal_moves()
        moves = list(legal) if remaining else None
        if not (moves if remaining else next(legal, None)):
            if board.is_check():
                mate = MATE - (depth - remaining)
                return (-mate if white else mate), ()
            return 0, ()
        if (board.is_insufficient_material() or board.is_seventyfive_moves()
                # Five occurrences require at least four cycles of four plies.
                or (board.halfmove_clock >= 16 and board.is_fivefold_repetition())):
            return 0, ()
        if remaining == 0:
            return evaluate(board), ()

        best = -INF if white else INF
        line = ()
        moves.sort(key=lambda m: priority(board, m), reverse=True)
        for move in moves:
            board.push(move)
            try:
                score, continuation = visit(remaining - 1, alpha, beta)
            finally:
                board.pop()
            if (score > best if white else score < best):
                best = score
                line = (move,) + continuation
            if pruning:
                if white:
                    alpha = max(alpha, best)
                else:
                    beta = min(beta, best)
                if alpha >= beta:
                    break
        return best, line

    score, pv = visit(depth, -INF, INF)
    return Result(score, pv, nodes)
