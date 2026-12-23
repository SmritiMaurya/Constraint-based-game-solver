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


def print_queens(model, grid, colors, n):
    print("Solved Queens Board:")

    for i in range(n):
        for j in range(n):
            if is_true(model.evaluate(grid[i][j])):
                print("1", end=" ")
            else:
                print("0", end=" ")
        print()


def solve_queens(filename):
    colors, n = read_puzzle(filename)
    grid = []

    for i in range(n):
        row = []
        for j in range(n):
            row.append(Bool(f'q_{i}_{j}'))
        grid.append(row)

    s = Solver()

    #one queen in each row
    for i in range(n):
        s.add(Or([grid[i][j] for j in range(n)]))
        for j in range(n):
            for k in range(j + 1, n):
                s.add(Not(And(grid[i][j], grid[i][k])))
    
    #one queen in each column
    for j in range(n):
        s.add(Or([grid[i][j] for i in range(n)]))
        for i in range(n):
            for k in range(i + 1, n):
                s.add(Not(And(grid[i][j], grid[k][j])))
    
    # No two queens in diagonally adjacent cells
    for i in range(n - 1):
        for j in range(n):
            if j + 1 < n:
                s.add(Not(And(grid[i][j], grid[i + 1][j + 1])))
            if j - 1 >= 0:
                s.add(Not(And(grid[i][j], grid[i + 1][j - 1])))

    # One queen in each colour
    unique_colors = set()

    for i in range(n):
        for j in range(n):
            unique_colors.add(colors[i][j])

    for color in unique_colors:
        cells = []

        for i in range(n):
            for j in range(n):
                if colors[i][j] == color:
                    cells.append(grid[i][j])

        s.add(Or(cells))

        for a in range(len(cells)):
            for b in range(a + 1, len(cells)):
                s.add(Not(And(cells[a], cells[b])))

    # Solve the puzzle.
    if s.check() == sat:
        print(f"Satisfiable! Solved {n}x{n} Queens:")
        print_queens(s.model(), grid, colors, n)
    else:
        print("Unsatisfiable: No solution exists.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python queens/queens.py <test_file>")
        sys.exit(1)

    solve_queens(sys.argv[1])