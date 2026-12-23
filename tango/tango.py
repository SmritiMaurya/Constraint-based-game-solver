from z3 import *
import sys


def read_puzzle(filename):
    puzzle = []

    with open(filename, 'r') as file:
        for line in file:
            clean_line = line.replace(" ", "").replace(",", "").strip()

            if clean_line:
                puzzle.append(clean_line)

    size = len(puzzle)

    if size == 0 or size % 2 == 0:
        raise ValueError("Invalid puzzle dimensions.")

    if any(len(row) != size for row in puzzle):
        raise ValueError("Invalid puzzle: expected a square grid.")

    n = (size + 1) // 2

    if n % 2 != 0:
        raise ValueError("Tango board size must be even.")

    # Validate the input format
    for i in range(size):
        for j in range(size):
            value = puzzle[i][j]

            if i % 2 == 0 and j % 2 == 0:
                if value not in ['0', '1', '.']:
                    raise ValueError("Invalid cell value.")

            elif i % 2 == 1 and j % 2 == 1:
                if value != '.':
                    raise ValueError("Unused positions must contain '.'.")

            else:
                if value not in ['.', '=', 'x']:
                    raise ValueError("Invalid relationship symbol.")

    return puzzle, n


def print_tango(model, grid, n):
    print("Solved Tango Board:")

    for i in range(n):
        for j in range(n):
            if is_true(model.evaluate(grid[i][j])):
                print("1", end=" ")
            else:
                print("0", end=" ")
        print()


def solve_tango(filename):
    puzzle, n = read_puzzle(filename)
    grid = []

    # Create Boolean variables for each cell
    for i in range(n):
        row = []
        for j in range(n):
            row.append(Bool(f'cell_{i}_{j}'))
        grid.append(row)

    s = Solver()

    # Fixed cell values
    for i in range(n):
        for j in range(n):
            value = puzzle[2 * i][2 * j]

            if value == '1':
                s.add(grid[i][j] == True)
            elif value == '0':
                s.add(grid[i][j] == False)

    # Horizontal relationships
    for i in range(n):
        for j in range(n - 1):
            relation = puzzle[2 * i][2 * j + 1]

            if relation == '=':
                s.add(grid[i][j] == grid[i][j + 1])
            elif relation == 'x':
                s.add(grid[i][j] != grid[i][j + 1])

    # Vertical relationships
    for i in range(n - 1):
        for j in range(n):
            relation = puzzle[2 * i + 1][2 * j]

            if relation == '=':
                s.add(grid[i][j] == grid[i + 1][j])
            elif relation == 'x':
                s.add(grid[i][j] != grid[i + 1][j])

    # No three consecutive identical values horizontally
    for i in range(n):
        for j in range(n - 2):
            s.add(
                Not(
                    And(
                        grid[i][j] == grid[i][j + 1],
                        grid[i][j + 1] == grid[i][j + 2]
                    )
                )
            )

    # No three consecutive identical values vertically
    for i in range(n - 2):
        for j in range(n):
            s.add(
                Not(
                    And(
                        grid[i][j] == grid[i + 1][j],
                        grid[i + 1][j] == grid[i + 2][j]
                    )
                )
            )

    # Equal number of 0s and 1s in each row
    for i in range(n):
        s.add(
            Sum([If(grid[i][j], 1, 0) for j in range(n)]) == n // 2
        )

    # Equal number of 0s and 1s in each column
    for j in range(n):
        s.add(
            Sum([If(grid[i][j], 1, 0) for i in range(n)]) == n // 2
        )

    # Solve the puzzle
    if s.check() == sat:
        print(f"Satisfiable! Solved {n}x{n} Tango:")
        print_tango(s.model(), grid, n)
    else:
        print("Unsatisfiable: No solution exists.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 tango/tango.py <test_file>")
        sys.exit(1)

    solve_tango(sys.argv[1])
