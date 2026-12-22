from z3 import *
import sys

def read_puzzle(filename):
    puzzle = []

    with open(filename, 'r') as file:
        for line in file:
            clean_line = line.replace(" ", "").replace(",", "").strip()

            if clean_line:
                puzzle.append(clean_line)

    n = len(puzzle)

    if n == 0 or any(len(row) != n for row in puzzle):
        raise ValueError("Invalid puzzle: expected a square grid.")

    return puzzle, n


def print_sudoku(model, grid, n):
    print("Solved Sudoku Board:")

    for i in range(n):
        row_output = []

        for j in range(n):
            for k in range(n):
                if is_true(model.evaluate(grid[i][j][k])):
                    row_output.append(str(k + 1))

        print(" ".join(row_output))


def solve_sudoku(filename):
    puzzle, n = read_puzzle(filename)

    if n == 9:
        box_rows = 3
        box_cols = 3
    elif n == 6:
        box_rows = 2
        box_cols = 3
    else:
        raise ValueError("Only 6x6 and 9x9 Sudoku are supported.")

    grid = []

    # Initialise the Boolean grid.
    for i in range(n):
        row = []

        for j in range(n):
            cell = []

            for k in range(n):
                cell.append(Bool(f'{i}_{j}_{k}'))

            row.append(cell)

        grid.append(row)

    s = Solver()

    # Each cell must contain exactly one digit.
    for i in range(n):
        for j in range(n):
            s.add(Or(grid[i][j]))

            for k in range(n):
                for k2 in range(k + 1, n):
                    s.add(Not(And(grid[i][j][k], grid[i][j][k2])))

    # No repeated digit in a row.
    for i in range(n):
        for k in range(n):
            for j in range(n):
                for j2 in range(j + 1, n):
                    s.add(Not(And(grid[i][j][k], grid[i][j2][k])))

    # No repeated digit in a column.
    for j in range(n):
        for k in range(n):
            for i in range(n):
                for i2 in range(i + 1, n):
                    s.add(Not(And(grid[i][j][k], grid[i2][j][k])))

    # No repeated digit in a subgrid.
    for block_row in range(0, n, box_rows):
        for block_col in range(0, n, box_cols):
            for k in range(n):
                cells = [
                    grid[r][c][k]
                    for r in range(block_row, block_row + box_rows)
                    for c in range(block_col, block_col + box_cols)
                ]

                for a in range(len(cells)):
                    for b in range(a + 1, len(cells)):
                        s.add(Not(And(cells[a], cells[b])))

    # Load clues from the puzzle file.
    for i in range(n):
        for j in range(n):
            char = puzzle[i][j]

            if char in '123456789':
                k = int(char) - 1
                s.add(grid[i][j][k] == True)

    # Solve the puzzle.
    if s.check() == sat:
        print(f"Satisfiable! Solved {n}x{n} Sudoku:")
        print_sudoku(s.model(), grid, n)
    else:
        print("Unsatisfiable: No solution exists.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python sudoku/sudoku.py <test_file>")
        sys.exit(1)

    solve_sudoku(sys.argv[1])