def process(data):
    grid = [list(line) for line in data.strip().split('\n') if line.strip()]
    if not grid:
        return 0

    R = len(grid)
    C = len(grid[0])
    WORD = "XMAS"
    L = len(WORD)
    count = 0
    DIRECTIONS = [
        (0, 1), (0, -1),      # Horizontal
        (1, 0), (-1, 0),      # Vertical
        (1, 1), (-1, -1),     # Main Diagonal
        (1, -1), (-1, 1)      # Anti-Diagonal
    ]

    for r in range(R):
        for c in range(C):
            for dr, dc in DIRECTIONS:
                is_match = True
                for k in range(L):
                    nr, nc = r + k * dr, c + k * dc
                    if not (0 <= nr < R and 0 <= nc < C):
                        is_match = False
                        break
                    if grid[nr][nc] != WORD[k]:
                        is_match = False
                        break
                if is_match:
                    count += 1

    return count


puzzle_input = """\
MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX
"""

print(process(puzzle_input))