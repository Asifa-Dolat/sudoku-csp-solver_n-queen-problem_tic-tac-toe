# Intelligent Search Suite

A three-part AI search assignment demonstrating **Local Search**, **Adversarial Search**, and
**Constraint Satisfaction (CSP)** techniques.

| Part | Topic | Folder |
|---|---|---|
| A | N-Queens Local Search Visualizer | `part_a_nqueens/` |
| B | Adversarial Game-Playing Agent (Tic-Tac-Toe) | `part_b_tictactoe/` |
| C | CSP Sudoku Solver | `part_c_sudoku/` |

Each folder contains **two versions** of the same program:
- `*_visualizer.py` / `*_ai.py` / `*_csp_solver.py` — desktop GUI version built with **Tkinter**.
- `*_notebook.py` — the exact same algorithms, but rendered with **ipywidgets** so it runs
  directly inside Jupyter Notebook / Google Colab if Tkinter is not available on your machine.
  Use whichever fits your setup; you only need to demo one at the viva.

---

## Requirements

- Python 3.9+
- Desktop (Tkinter) versions: no extra install needed on most systems.
  - **Windows**: Tkinter ships with the official Python installer (tick "tcl/tk and IDLE" if missing).
  - **Mac**: `brew install python-tk`
  - **Linux**: `sudo apt-get install python3-tk`
- Notebook (ipywidgets) versions: `pip install ipywidgets`

No third-party AI/search libraries are used — every algorithm (hill climbing, simulated
annealing, minimax, alpha-beta, AC-3, backtracking) is implemented from scratch in plain Python.

---

## Part A — N-Queens Local Search Visualizer

**Run (desktop GUI):**
```bash
cd part_a_nqueens
python3 nqueens_visualizer.py
```

**Run (notebook):** paste the contents of `nqueens_notebook.py` into a Jupyter/Colab cell and run it.

**How to use:**
1. Enter board size N (4–12) in the text box.
2. Click one of the three algorithm buttons:
   - **Steepest-Ascent Hill Climbing**
   - **Hill Climbing with Random Restarts**
   - **Simulated Annealing** (cooling schedule: `T = T * 0.995` each step, starting at `T = 4.0`)
3. Watch the board update move-by-move with the current heuristic value
   (number of attacking queen pairs) shown above the board.
4. After the run finishes, the metrics line shows moves/restarts taken, whether a solution
   (h = 0) was found, and time taken.

**To change parameters for the viva:** the cooling rate, initial temperature, and max restart
count are plain function arguments (`run_simulated_annealing(initial_temp=..., cooling_rate=...)`,
`run_hill_climbing_restarts(max_restarts=...)`) — easy to point to and modify live.

---

## Part B — Adversarial Game-Playing Agent (Tic-Tac-Toe)

**Run (desktop GUI):**
```bash
cd part_b_tictactoe
python3 tictactoe_ai.py
```

**Run (notebook):** paste the contents of `tictactoe_notebook.py` into a Jupyter/Colab cell and run it.

**How to use:**
1. Human plays **X**, click any empty cell to move.
2. The AI (**O**) replies automatically.
3. After every AI move, the label below the board shows:
   - Nodes expanded by plain **Minimax**
   - Nodes expanded by **Alpha-Beta Pruning**
   - Nodes pruned (the difference) — proving Alpha-Beta explores the same game tree more efficiently.
4. Click **Restart Game** to play again.

Tic-Tac-Toe is small enough to be solved fully, so no depth cutoff or evaluation function is
needed (as allowed by the assignment brief).

---

## Part C — CSP Sudoku Solver

**Run (desktop GUI):**
```bash
cd part_c_sudoku
python3 sudoku_csp_solver.py
```

**Run (notebook):** paste the contents of `sudoku_notebook.py` into a Jupyter/Colab cell,
edit the puzzle text (9 rows of 9 digits, `0` = empty), and run it.

**How to use:**
1. Enter a partially filled 9×9 puzzle (blank/0 = empty cell).
2. Click **Solve**. The solver:
   - Runs **AC-3** first to shrink candidate domains through constraint propagation.
   - Then runs **Backtracking Search** with the **MRV** (Minimum Remaining Values) heuristic
     and **Forward Checking** to complete the assignment.
3. Colors show what happened:
   - **Yellow** = cell was solved purely by AC-3, before any search was needed.
   - **Green** = cell was filled in by the backtracking search.
4. Metrics line shows number of backtracks, number of cells solved by AC-3 alone, and total solve time.

---

## Code Structure (modularity)

Every part keeps the **search algorithm functions separate from the GUI code**:
- `attacking_pairs`, `best_neighbor`, `run_hill_climbing*`, `run_simulated_annealing` (Part A)
- `minimax`, `alphabeta`, `find_best_move` (Part B)
- `revise`, `ac3`, `select_unassigned_cell`, `forward_check`, `backtracking_search` (Part C)

The GUI functions only call these — they contain no search logic themselves — so the same
algorithm functions could be reused with a different interface (e.g. console or a different GUI).

---

## Repository / Submission Notes

- See `report/` for the PDF report (implementation explanation, pros/cons, experimental findings).
- Commit history in this repo reflects iterative development of each part.
- Before submission, rename the zipped project folder to `AI_A1_XXF-YYYY.zip`
  (replace `XXF-YYYY` with your actual registration number).
