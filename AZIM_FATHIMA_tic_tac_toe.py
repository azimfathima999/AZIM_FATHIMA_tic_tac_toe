"""
Magic Square Game — 2-Player Console Game
Two players take turns placing numbers on a grid.
Win by making any complete row, column, or diagonal where:
  - ALL numbers in that line belong to YOU (same player), AND
  - Their sum equals 15.
Mixed lines (numbers from both players) do NOT count as a win.
"""


# ─── Board Setup ──────────────────────────────────────────────────────────────

def create_board(n):
    """Return an n×n board of None. Each cell stores (number, player_index) or None."""
    return [[None] * n for _ in range(n)]


def magic_sum():
    """Target sum is always 15."""
    return 15


# ─── Display ──────────────────────────────────────────────────────────────────

def player_label(idx):
    return f"P{idx + 1}"


def print_board(board, n, names):
    """Each filled cell shows  num(PlayerName). Empty cells show ·."""
    max_name = max(len(names[0]), len(names[1]))
    cell_w = max(max_name + 4, 10)

    col_labels = "      " + "".join(f"C{c+1}".center(cell_w + 1) for c in range(n))
    border = "    +" + ("-" * cell_w + "+") * n

    print()
    print(col_labels)
    print(border)
    for r in range(n):
        row_str = f" R{r+1} |"
        for c in range(n):
            val = board[r][c]
            if val is not None:
                num, pidx = val
                content = f"{num}({names[pidx]})"
            else:
                content = "·"
            row_str += content.center(cell_w) + "|"
        print(row_str)
        print(border)

    print(f"\n  Magic sum to win: {magic_sum()}")
    print(f"  (Winning line must contain only ONE player's numbers summing to 15)")
    print()


def print_available(used, n):
    available = [i for i in range(1, n * n + 1) if i not in used]
    print(f"  Available numbers: {available}")


def print_scores(scores, names):
    print("\n  ── Scores ──────────────────")
    print(f"  {names[0]}: {scores[0]} wins")
    print(f"  {names[1]}: {scores[1]} wins")
    print(f"  Draws     : {scores[2]}")
    print("  ────────────────────────────\n")


# ─── Input ────────────────────────────────────────────────────────────────────

def get_position(n):
    while True:
        try:
            raw = input("  Position (row col, e.g. 1 2): ").strip().split()
            if len(raw) != 2:
                raise ValueError
            row, col = int(raw[0]) - 1, int(raw[1]) - 1
            if 0 <= row < n and 0 <= col < n:
                return row, col
            print(f"  ⚠  Row and column must be between 1 and {n}.")
        except ValueError:
            print("  ⚠  Enter two numbers like: 1 2")


def get_number(used, n):
    while True:
        try:
            num = int(input(f"  Number (1–{n * n}): ").strip())
            if num < 1 or num > n * n:
                print(f"  ⚠  Number must be between 1 and {n * n}.")
            elif num in used:
                print(f"  ⚠  {num} is already used. Pick another.")
            else:
                return num
        except ValueError:
            print("  ⚠  Enter a valid number.")


# ─── Win / Draw Detection ─────────────────────────────────────────────────────

def pure_line_wins(cells, player_idx):
    """
    A line wins for a player when:
      1. ALL cells in the line are filled by THAT player (no empty, no opponent cell).
      2. The sum of their numbers equals 15.
    """
    if any(cell is None for cell in cells):
        return False                                   # line not fully filled
    if any(cell[1] != player_idx for cell in cells):
        return False                                   # opponent's number in this line
    return sum(cell[0] for cell in cells) == magic_sum()


def describe_line(cells, names):
    parts = [f"{num}({names[pidx]})" for num, pidx in cells]
    return " + ".join(parts) + f" = {magic_sum()}"


def check_win(board, n, names, player_idx):
    """
    Check every row, column, and diagonal for a pure win by player_idx.
    Returns (True, description) or (False, '').
    """
    lines = []

    # Rows
    for r in range(n):
        lines.append((f"Row {r+1}", [board[r][c] for c in range(n)]))

    # Columns
    for c in range(n):
        lines.append((f"Col {c+1}", [board[r][c] for r in range(n)]))

    # Main diagonal
    lines.append(("Main diagonal", [board[i][i] for i in range(n)]))

    # Anti-diagonal
    lines.append(("Anti-diagonal", [board[i][n - 1 - i] for i in range(n)]))

    for label, cells in lines:
        if pure_line_wins(cells, player_idx):
            return True, f"{label}: {describe_line(cells, names)}"

    return False, ""


def check_draw(board, n):
    """True when every cell is filled and neither player won."""
    return all(board[r][c] is not None for r in range(n) for c in range(n))


# ─── Single Turn ──────────────────────────────────────────────────────────────

def take_turn(board, used, n, names, current):
    plabel = player_label(current)
    print(f"\n  {'─' * 42}")
    print(f"  ► {names[current]}'s Turn  [{plabel}]")
    print(f"  {'─' * 42}")
    print_board(board, n, names)
    print_available(used, n)
    print()

    while True:
        row, col = get_position(n)
        if board[row][col] is None:
            break
        print(f"  ⚠  Cell ({row+1}, {col+1}) is already taken. Choose another.")

    num = get_number(used, n)
    board[row][col] = (num, current)
    used.add(num)
    print(f"\n  ✔  {names[current]} [{plabel}] placed {num} at row {row+1}, col {col+1}")


# ─── One Full Game Round ──────────────────────────────────────────────────────

def play_round(n, names):
    board = create_board(n)
    used = set()
    current = 0

    while True:
        take_turn(board, used, n, names, current)

        won, win_desc = check_win(board, n, names, current)
        if won:
            print_board(board, n, names)
            print(f"  🏆  {names[current]} wins!")
            print(f"  Winning line → {win_desc}\n")
            return current

        if check_draw(board, n):
            print_board(board, n, names)
            print("  🤝  It's a draw!\n")
            return 2

        current = 1 - current


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("\n" + "=" * 48)
    print("           ✦  MAGIC SQUARE GAME  ✦")
    print("=" * 48)
    print("  To win: fill a row / col / diagonal with")
    print("  YOUR numbers only, summing to 15.")
    print("  Mixed lines (both players) don't count.")
    print("=" * 48)

    p1 = input("\n  Player 1 name: ").strip() or "Player 1"
    p2 = input("  Player 2 name: ").strip() or "Player 2"
    names = [p1, p2]

    while True:
        try:
            n = int(input("  Grid size (3 or more): ").strip())
            if n >= 3:
                break
            print("  ⚠  Must be at least 3.")
        except ValueError:
            print("  ⚠  Enter a number.")

    scores = [0, 0, 0]
    print(f"\n  {n}×{n} grid  |  Numbers 1–{n*n}  |  Magic sum = {magic_sum()}")
    print(f"  Fill a line with only YOUR numbers summing to {magic_sum()} to win!\n")

    while True:
        result = play_round(n, names)
        scores[result] += 1
        print_scores(scores, names)
        if input("  Play again? (y/n): ").strip().lower() != "y":
            break

    print("\n  Thanks for playing! 👋\n")


if __name__ == "__main__":
    main()