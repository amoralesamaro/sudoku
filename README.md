# Sudoku

I built this game with three classmates for my first project at the University of Florida. We used Python for the puzzle logic and Pygame for the interactive board.

The course provided part of the [puzzle generator](sudoku_generator.py). In 2025, I came back to add the [backtracking solver](solver.py) and its tests.

Solve a puzzle yourself or press **S** to let the solver fill the grid. Easy starts with 30 blanks, Medium with 40, and Hard with 50.

## Try the solver

The sample puzzle and test use only the Python standard library.

```bash
git clone https://github.com/amoralesamaro/sudoku.git
cd sudoku
python3 solver.py
python3 -m unittest discover -s tests -v
```

The [backtracking solver](solver.py) tries digits that fit each cell’s row, column, and 3×3 box. At a dead end, it undoes its last choice and tries the next digit.

The [solver tests](tests/test_solver.py) use Python’s built-in `unittest` module. They check every row, column and box, verify that the starting clues stay in place and cover conflicting or impossible puzzles. `make test` runs the same test.

## Play the game

On macOS or Linux with Make and Python 3.11 installed, run this command from the repository folder.

```bash
make run PY=python3.11
```

The [Makefile](Makefile) defaults to `python3.12`. The command above selects Python 3.11, creates `.venv`, installs [Pygame](requirements.txt), and starts [the game](sudoku.py). `make clean` removes the virtual environment and cached Python files.

### Controls

| Action | Control |
| --- | --- |
| Select a cell | Click it or use the arrow keys |
| Pencil in a digit | Press 1 through 9 |
| Confirm the digit | Enter |
| Clear an entry | Backspace or Delete |
| Try the solver on the current board | S |
| Clear your entries | Reset |
| Choose a new puzzle | Restart |

## Code guide

- [sudoku_generator.py](sudoku_generator.py) builds the puzzles used in the game.
- [board.py](board.py) and [cell.py](cell.py) draw the grid and handle input.
- [generator.py](generator.py) generates puzzles using the solver.
- [constants.py](constants.py) defines the board dimensions and colors.

## Original project team

Alexis Morales Amaro, Maria Moncada, Grecia Ocando, and Carlos Felipe · University of Florida
