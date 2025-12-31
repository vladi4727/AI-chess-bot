import sys
import chess
import random

# --- PIECE VALUES (The Bot's Value System) ---
piece_values = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 20000
}

def evaluate_board(board):
    """
    Returns a score for the board. 
    Positive = Good for White. 
    Negative = Good for Black.
    """
    if board.is_checkmate():
        if board.turn:
            return -999999 # Black wins (White to move and can't)
        else:
            return 999999  # White wins
    
    if board.is_stalemate() or board.is_insufficient_material():
        return 0

    score = 0
    # Count material
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece:
            value = piece_values.get(piece.piece_type, 0)
            if piece.color == chess.WHITE:
                score += value
            else:
                score -= value
    return score

def minimax(board, depth, alpha, beta, maximizing_player):
    if depth == 0 or board.is_game_over():
        return evaluate_board(board)

    moves = list(board.legal_moves)
    
    # Simple move ordering: check captures first (makes it smarter/faster)
    # We sort moves so it looks at captures first
    moves.sort(key=lambda move: board.is_capture(move), reverse=True)

    if maximizing_player:
        max_eval = -float('inf')
        for move in moves:
            board.push(move)
            eval = minimax(board, depth - 1, alpha, beta, False)
            board.pop()
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = float('inf')
        for move in moves:
            board.push(move)
            eval = minimax(board, depth - 1, alpha, beta, True)
            board.pop()
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

def get_best_move(board, depth=3):
    best_move = None
    moves = list(board.legal_moves)
    moves.sort(key=lambda move: board.is_capture(move), reverse=True)
    
    # If it's White's turn, we want to MAXIMIZE score.
    # If it's Black's turn, we want to MINIMIZE score.
    maximizing_player = board.turn
    
    best_value = -float('inf') if maximizing_player else float('inf')
    alpha = -float('inf')
    beta = float('inf')

    for move in moves:
        board.push(move)
        board_value = minimax(board, depth - 1, alpha, beta, not maximizing_player)
        board.pop()

        if maximizing_player:
            if board_value > best_value:
                best_value = board_value
                best_move = move
                alpha = max(alpha, best_value)
        else:
            if board_value < best_value:
                best_value = board_value
                best_move = move
                beta = min(beta, best_value)
                
    return best_move

# --- MAIN LOOP ---
def main():
    board = chess.Board()

    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            line = line.strip()

            if line == "uci":
                print("id name PythonMinimaxBot")
                print("id author Vladi")
                print("uciok")
                sys.stdout.flush()

            elif line == "isready":
                print("readyok")
                sys.stdout.flush()

            elif line.startswith("position"):
                parts = line.split()
                if "startpos" in parts:
                    board.reset()
                if "moves" in parts:
                    idx = parts.index("moves") + 1
                    for m in parts[idx:]:
                        board.push(chess.Move.from_uci(m))

            elif line.startswith("go"):
                # Depth 3 is a good balance for Python. 
                # Depth 4 might get too slow for Blitz.
                best_move = get_best_move(board, depth=3)
                
                if best_move:
                    print(f"bestmove {best_move.uci()}")
                else:
                    print("bestmove (none)")
                sys.stdout.flush()

            elif line == "quit":
                break

        except Exception:
            continue

if __name__ == "__main__":
    main()