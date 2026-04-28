"""
Vier Gewinnt - Spiellogik
HHBKTendo Strategiespiele-Prototyp, 6x6 Felder (LF4020)
Nur Spiellogik - UI und KI (MiniMax) kommen in separate Module.
"""

# ---------------------------------------------------------------------------
# Konstanten
# ---------------------------------------------------------------------------

ROWS = 6          # Anzahl Zeilen
COLS = 6          # Anzahl Spalten
WIN_LENGTH = 4    # Steine in Reihe zum Gewinnen

EMPTY = 0         # Leeres Feld
PLAYER_ONE = 1    # Menschlicher Spieler (beginnt immer, LF4040)
PLAYER_TWO = 2    # KI-Spieler

RESULT_WIN     = "WIN"      # Jemand hat gewonnen
RESULT_DRAW    = "DRAW"     # Brett voll, kein Gewinner
RESULT_ONGOING = "ONGOING"  # Spiel läuft noch


# ---------------------------------------------------------------------------
# Brett-Verwaltung
# ---------------------------------------------------------------------------

def create_board():
    """Leeres ROWS x COLS Brett als 2D-Liste zurückgeben."""
    board = [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]
    return board


def get_cell(board, row, col):
    """Wert der Zelle (row, col) zurückgeben."""
    return board[row][col]


def is_valid_position(row, col):
    """Prüfen ob (row, col) innerhalb des Spielfelds liegt."""
    return 0 <= row < ROWS and 0 <= col < COLS


def is_cell_empty(board, row, col):
    """True wenn die Zelle leer ist."""
    return board[row][col] == EMPTY


def get_empty_cells(board):
    """Liste aller leeren Felder als (row, col)-Tupel zurückgeben."""
    empty_cells = []
    for row in range(ROWS):
        for col in range(COLS):
            if board[row][col] == EMPTY:
                empty_cells.append((row, col))
    return empty_cells


def copy_board(board):
    """Tiefe Kopie des Bretts erstellen (für MiniMax-Simulation)."""
    return [row[:] for row in board]


# ---------------------------------------------------------------------------
# Spielzug-Logik
# ---------------------------------------------------------------------------

def get_valid_moves(board):
    """Alle erlaubten Züge (= alle leeren Felder) zurückgeben."""
    return get_empty_cells(board)


def is_valid_move(board, row, col):
    """True wenn (row, col) im Spielfeld liegt und leer ist."""
    return is_valid_position(row, col) and is_cell_empty(board, row, col)


def make_move(board, row, col, player):
    """Stein des Spielers auf (row, col) setzen. True bei Erfolg."""
    if not is_valid_move(board, row, col):
        return False
    board[row][col] = player
    return True


def undo_move(board, row, col):
    """Zug rückgängig machen - Zelle auf EMPTY setzen (Backtracking)."""
    board[row][col] = EMPTY


# ---------------------------------------------------------------------------
# Gewinn- und Spielstandsprüfung
# ---------------------------------------------------------------------------

def check_winner(board):
    """
    Brett nach 4 zusammenhängenden Steinen (Zeile, Spalte, Diagonale) durchsuchen.
    Gibt PLAYER_ONE / PLAYER_TWO zurück, oder None wenn kein Gewinner.
    """
    # Horizontal
    for row in range(ROWS):
        for col in range(COLS - WIN_LENGTH + 1):
            first = board[row][col]
            if first == EMPTY:
                continue
            if all(board[row][col + k] == first for k in range(1, WIN_LENGTH)):
                return first

    # Vertikal
    for col in range(COLS):
        for row in range(ROWS - WIN_LENGTH + 1):
            first = board[row][col]
            if first == EMPTY:
                continue
            if all(board[row + k][col] == first for k in range(1, WIN_LENGTH)):
                return first

    # Diagonale links-oben -> rechts-unten (\)
    for row in range(ROWS - WIN_LENGTH + 1):
        for col in range(COLS - WIN_LENGTH + 1):
            first = board[row][col]
            if first == EMPTY:
                continue
            if all(board[row + k][col + k] == first for k in range(1, WIN_LENGTH)):
                return first

    # Diagonale rechts-oben -> links-unten (/)
    for row in range(WIN_LENGTH - 1, ROWS):
        for col in range(COLS - WIN_LENGTH + 1):
            first = board[row][col]
            if first == EMPTY:
                continue
            if all(board[row - k][col + k] == first for k in range(1, WIN_LENGTH)):
                return first

    return None


def is_board_full(board):
    """True wenn keine leeren Felder mehr vorhanden sind."""
    for row in range(ROWS):
        for col in range(COLS):
            if board[row][col] == EMPTY:
                return False
    return True


def get_game_result(board):
    """
    Aktuellen Spielstatus ermitteln.
    Gibt (RESULT_WIN, gewinner), (RESULT_DRAW, None) oder (RESULT_ONGOING, None) zurück.
    """
    winner = check_winner(board)
    if winner is not None:
        return (RESULT_WIN, winner)
    if is_board_full(board):
        return (RESULT_DRAW, None)
    return (RESULT_ONGOING, None)


def is_terminal_state(board):
    """True wenn das Spiel vorbei ist - Abbruchbedingung für MiniMax."""
    result, _ = get_game_result(board)
    return result != RESULT_ONGOING


# ---------------------------------------------------------------------------
# Spielerwechsel
# ---------------------------------------------------------------------------

def get_opponent(player):
    """Den jeweils anderen Spieler zurückgeben."""
    return PLAYER_TWO if player == PLAYER_ONE else PLAYER_ONE


def get_starting_player():
    """Startspieler zurückgeben - laut LF4040 immer PLAYER_ONE."""
    return PLAYER_ONE


# ---------------------------------------------------------------------------
# KI-Schnittstelle (LN5040)
# ---------------------------------------------------------------------------

def get_board_state_for_ai(board):
    """Tiefe Kopie des Bretts für den KI-Algorithmus bereitstellen."""
    return copy_board(board)


def apply_ai_move(board, row, col, player):
    """KI-Zug auf das echte Brett anwenden. Gibt True bei Erfolg zurück."""
    return make_move(board, row, col, player)


# ---------------------------------------------------------------------------
# Debug-Hilfsfunktion
# ---------------------------------------------------------------------------

def board_to_string(board):
    """Brett als lesbaren String ausgeben (für Tests / Debugging)."""
    header = "  " + " ".join(str(c) for c in range(COLS))
    rows_str = []
    for row in range(ROWS):
        cells = " ".join("." if board[row][col] == EMPTY
                         else str(board[row][col])
                         for col in range(COLS))
        rows_str.append(f"{row} {cells}")
    return header + "\n" + "\n".join(rows_str)


# ---------------------------------------------------------------------------
# Selbsttest
# ---------------------------------------------------------------------------
"""
if __name__ == "__main__":
    test_board = create_board()
    current_player = get_starting_player()

    print("=== Vier gewinnt – Selbsttest ===\n")
    print("Leeres Brett:")
    print(board_to_string(test_board))
    print()

    # 4 Steine in Zeile 0 für Spieler 1 setzen
    test_moves = [(0, 0), (0, 1), (0, 2), (0, 3)]
    for (r, c) in test_moves:
        make_move(test_board, r, c, PLAYER_ONE)

    print("Brett nach vier Zügen von Spieler 1:")
    print(board_to_string(test_board))
    print()

    result, winner = get_game_result(test_board)
    print(f"Spielstatus : {result}")
    print(f"Gewinner-ID : {winner}")
    assert result == RESULT_WIN and winner == PLAYER_ONE, "Selbsttest fehlgeschlagen!"
    print("\nSelbsttest bestanden ✓")
"""