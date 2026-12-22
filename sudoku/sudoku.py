
from z3 import *
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TEST_DIR = BASE_DIR / "tests"


def create_grid():
    return [[[Bool(f'{i}_{j}_{k}') for k in range(9)]
             for j in range(9)] for i in range(9)]


def print_sudoku(m, grid):
    print("Solved Sudoku Board:")
    for i in range(9):
        row_output = []
        for j in range(9):
            for k in range(9):
                if is_true(m.evaluate(grid[i][j][k])):
                    row_output.append(str(k + 1))
        print(" ".join(row_output))


def load_clues_from_file(filename, solver, grid):
    with open(filename, 'r') as file:
        lines = file.readlines()

    row_idx = 0
    for line in lines:
        clean_line = line.replace(" ", "").replace(",", "").strip()

        if not clean_line:
            continue

        for col_idx, char in enumerate(clean_line):
            if char in '123456789':
                k = int(char) - 1
                solver.add(grid[row_idx][col_idx][k] == True)

        row_idx += 1
        if row_idx == 9:
            break


def add_sudoku_constraints(s, grid):

    # Only one digit in each cell
    for i in range(9):
        for j in range(9):
            s.add(Or(grid[i][j][k] for k in range(9)))
            for k in range(9):
                for k2 in range(k + 1, 9):
                    s.add(Not(And(grid[i][j][k], grid[i][j][k2])))

    # One row should have only one digit of a kind
    for i in range(9):
        for k in range(9):
            for j in range(9):
                for j2 in range(j + 1, 9):
                    s.add(Not(And(grid[i][j][k], grid[i][j2][k])))

    # One column should have only one digit of a kind
    for j in range(9):
        for k in range(9):
            for i in range(9):
                for i2 in range(i + 1, 9):
                    s.add(Not(And(grid[i][j][k], grid[i2][j][k])))

    # Every 3x3 block should have one number of a kind
    for block_row in range(3):
        for block_col in range(3):
            for k in range(9):
                cells = [grid[r][c][k]
                         for r in range(block_row * 3, block_row * 3 + 3)
                         for c in range(block_col * 3, block_col * 3 + 3)]
                for a in range(len(cells)):
                    for b in range(a + 1, len(cells)):
                        s.add(Not(And(cells[a], cells[b])))


# Solve all test files
test_files = sorted(TEST_DIR.glob("*.txt"))

for filename in test_files:
    print("\n" + "=" * 40)
    print("Testing:", filename.name)
    print("=" * 40)

    grid = create_grid()
    s = Solver()

    add_sudoku_constraints(s, grid)
    load_clues_from_file(filename, s, grid)

    if s.check() == sat:
        print("Satisfiable! The valid state is:")
        print_sudoku(s.model(), grid)
    else:
        print("Unsatisfiable: No solution exists.")
