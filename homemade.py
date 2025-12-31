import chess
import random
import os

# --- THE TRICK ---
# We create a fake result object that looks exactly like what the bot wants.
# It has a .move attribute, so the bot won't crash when reading it.
class MyResult:
    def __init__(self, move):
        self.move = move
        self.ponder = None
        self.info = {}
# -----------------

class ExampleEngine:
    def __init__(self, *args, **kwargs):
        print("\n" + "="*50)
        print(">>> ENGINE READY (CUSTOM OBJECT MODE) <<<")
        print("="*50 + "\n")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, tb):
        pass

    def get_opponent_info(self, info):
        pass

    def get_pid(self):
        return os.getpid()

    def quit(self):
        print(">>> ENGINE QUIT")

    def search(self, board, limit, *args):
        print(f">>> THINKING... (Turn: {'White' if board.turn else 'Black'})")
        
        moves = list(board.legal_moves)
        if not moves:
            # Return fake object with None (Draw/Mate)
            return MyResult(None)

        # Pick random move
        best_move = random.choice(moves)
        
        print(f">>> SENDING MOVE: {best_move}")
        
        # --- RETURN THE FAKE OBJECT ---
        return MyResult(best_move)
        # ------------------------------

    # Alias
    def play_move(self, board, limit, *args):
        return self.search(board, limit, *args)