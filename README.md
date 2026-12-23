
# Constraint-Based Puzzle Solver using Python and Z3

A collection of logic-based puzzle solvers implemented in Python using the Z3 SMT solver. The project translates puzzle rules and input configurations into logical constraints to automatically generate valid solutions and identify unsatisfiable puzzles.

## Overview

The project currently supports three types of puzzles:

### 1. Sudoku Solver
- Supports both **6×6 and 9×9 Sudoku** puzzles.
- Enforces unique values across every row and column.
- Handles subgrid constraints (2×3 for 6×6 and 3×3 for 9×9).
- Reads predefined clues from input text files.

### 2. Queens Puzzle Solver
- Uses a Boolean constraint model to represent queen placements.
- Ensures exactly one queen in every row and column.
- Prevents queens from attacking each other diagonally.
- Supports colour-based constraints, ensuring exactly one queen is placed in each colour region.

### 3. Tango Puzzle Solver
- Models binary cell values (0 and 1) using Boolean variables.
- Ensures an equal number of 0s and 1s in every row and column.
- Prevents three consecutive identical values horizontally or vertically.
- Supports fixed cell clues and equality (`=`) or inequality (`x`) relationships between adjacent cells.

## Project Structure

```text
game-solver/
├── sudoku/
│   ├── sudoku.py
│   └── tests/
├── queens/
│   ├── queens.py
│   └── tests/
├── tango/
│   ├── tango.py
│   └── tests/
├── .gitignore
└── README.md
```

## Requirements

- Python 3.8+
- Z3 Solver (`z3-solver`)

## Installation

Install the required Python package:

```bash
pip install z3-solver
```

## Running the Solvers

Run the following commands from the project root directory:

**Sudoku**
```bash
python3 sudoku/sudoku.py sudoku/tests/test1.txt
```

**Queens**
```bash
python3 queens/queens.py queens/tests/test1.txt
```

**Tango**
```bash
python3 tango/tango.py tango/tests/test1.txt
```

Replace `test1.txt` with the desired input file.

## Input Formats

- **Sudoku:** Grid-based input containing predefined numbers and empty cells. Supports 6×6 and 9×9 configurations.
- **Queens:** An N×N grid specifying the colour region of each cell.
- **Tango:** An expanded (2N−1)×(2N−1) grid encoding cell values, fixed clues, and relationships between adjacent cells.

## Output

Each solver:
- Parses and validates the input puzzle.
- Constructs the corresponding logical constraints.
- Uses Z3 to check whether a solution exists.
- Prints a valid solution if the puzzle is satisfiable.
- Reports when a puzzle is unsatisfiable.

## Technologies Used

- Python
- Z3 SMT Solver
- Constraint Satisfaction
- Boolean Logic Modelling
