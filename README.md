# Sudoku Game

A classic Sudoku game built with **Python** and **Pygame**.  
Simple UI, clean code structure, and a solver/generator for puzzles.

## Features
- Generates valid Sudoku boards and removes cells based on difficulty (Easy, Medium, Hard).
- Backtracking solver for validation and testing.
- Interactive board:
  - Click or use arrow keys to select a cell.
  - Type 1–9 to sketch; **Enter** to confirm; **Delete/Backspace** to clear.
- Buttons: **Reset**, **Restart**, **Exit**.
- Win / Game Over screens when the board is full.

## Requirements
- Python **3.10+** (3.11 recommended)
- `pygame` (pinned in `requirements.txt`)

## Install
```bash
# clone and enter the project
git clone <your-repo-url>
cd Sudoku

# create virtual env and install deps
make install
```
What this does: creates `.venv/` and installs packages from `requirements.txt`.

## Run
```bash
make run
```
Runs `sudoku.py` using the virtual environment’s Python.

## Test
```bash
make test
```
Runs any unit tests (e.g., solver/generator) via `pytest`.

## Clean
```bash
make clean
```
Deletes the `.venv/` folder to free space or reset the environment.  

## How to Play
1. Start the game and choose a difficulty.  
2. Select a cell (mouse or arrows).  
3. Type a number to sketch → press **Enter** to place it.  
4. Use **Delete/Backspace** to clear.  
5. Fill all cells correctly to win.

## File Overview
- `sudoku.py` – main entry (menus, game loop, end screens)  
- `board.py` – Board class (grid rendering, selection, validation)  
- `cell.py` – Cell class (values, sketching, drawing)  
- `sudoku_generator.py` – official generator (fills values, removes cells)  
- `generator.py` – alternate simple generator (solve then remove)  
- `solver.py` – backtracking solver (used by generator/tests)  
- `constants.py` – sizes, colors, fonts  
- `requirements.txt` – dependencies  
- `Makefile` – shortcuts: `install`, `run`, `test`, `clean`

## Author 
**Alexis Morales Amaro**  
University of Florida — B.S. in Computer Science (College of Engineering) 
