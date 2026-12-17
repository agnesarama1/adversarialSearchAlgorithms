"""Static evaluation in centipawns, from White's perspective."""
import chess

VALUE = (0, 100, 320, 330, 500, 900, 0)


def side_score(board: chess.Board, color: chess.Color, king: int, enemy: int) -> int:
    own = board.occupied_co[color]
    pawns = own & board.pawns
    ring = chess.BB_KING_ATTACKS[king]
    score = 12 * (ring & pawns).bit_count()
    attacks = ring

    # Pawn and king attacks depend only on square and color.
    for square in chess.scan_forward(pawns):
        rank = chess.square_rank(square)
        advance = (rank if color else 7 - rank) - 1
        score += VALUE[chess.PAWN] + 8 * advance
        attacks |= chess.BB_PAWN_ATTACKS[color][square]

    for square in chess.scan_forward(own & ~(pawns | board.kings)):
        targets = board.attacks_mask(square)
        score += VALUE[board.piece_type_at(square)] + 2 * (targets & ~own).bit_count()
        attacks |= targets

    # Count each controlled square only once, even if multiple pieces attack it.
    score += 9 * (attacks & chess.BB_KING_ATTACKS[enemy]).bit_count()
    score += 25 * bool(attacks & chess.BB_SQUARES[enemy])
    return score + 5 * (attacks & chess.BB_CENTER).bit_count()


def evaluate(board: chess.Board) -> int:
    """Estimate a nonterminal position with both kings present."""
    white, black = board.king(chess.WHITE), board.king(chess.BLACK)
    return (side_score(board, chess.WHITE, white, black)
            - side_score(board, chess.BLACK, black, white))
