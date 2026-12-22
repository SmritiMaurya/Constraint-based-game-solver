# Sudoku Solver using Z3

A Sudoku solver implemented in Python using the Z3 SAT/SMT solver. The project models Sudoku rules as logical constraints and uses Z3 to determine whether a puzzle is satisfiable and generate a valid solution.

## Overview

The Sudoku grid is represented using Boolean variables, where each variable indicates whether a particular digit occupies a particular cell.

Z3 constraints enforce the standard Sudoku rules:

- Each cell contains exactly one digit from 1 to 9.
- Each digit appears exactly once in every row.
- Each digit appears exactly once in every column.
- Each digit appears exactly once in every 3×3 subgrid.

The solver also reads puzzle clues from text files and checks whether the given puzzle is satisfiable.

## Project Structure

```text
sudoku_solver/
├── sudoku/
│   ├── sudoku.py
│   └── tests/
│       ├── test1.txt
│       ├── test2.txt
│       ├── test3.txt
│       └── test4.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.8+
- Z3 Solver (`z3-solver`)

## Installation

Install the Z3 Python package:

```bash
pip install z3-solver
```

## Running the Solver

From the project root directory, run:

```bash
python sudoku/sudoku.py
```

The solver automatically reads all `.txt` puzzle files from the `sudoku/tests/` directory and processes them individually.

## Output

For each puzzle, the solver:

- Displays the puzzle filename.
- Checks whether the constraints are satisfiable.
- Prints a completed Sudoku grid if a solution exists.
- Reports that no solution exists if the puzzle is unsatisfiable.

## Technologies Used

- Python
- Z3 SAT/SMT Solver
- Constraint Satisfaction

