"""
=======================================================================
  SUDOKU PUZZLE SOLVER  |  AI Lab Project  |  Module 2
  CSP: AC-3 Algorithm + Backtracking Search  |  Tkinter GUI
=======================================================================
HOW TO RUN:
    python module2.py
    (tkinter is built into Python, no pip needed)
CONTROLS:
    Click cell to select, type 1-9 to fill, Backspace to clear
    Arrow keys to move between cells
=======================================================================
"""

import tkinter as tk
from tkinter import messagebox
import time
import copy

# =======================================================================
#  DATASET  —  12 verified valid puzzles (Easy x4, Medium x4, Hard x4)
#  0 = empty cell
# =======================================================================

PUZZLES = {
    "Easy": [
        [[5,3,0,0,7,0,0,0,0],[6,0,0,1,9,5,0,0,0],[0,9,8,0,0,0,0,6,0],
         [8,0,0,0,6,0,0,0,3],[4,0,0,8,0,3,0,0,1],[7,0,0,0,2,0,0,0,6],
         [0,6,0,0,0,0,2,8,0],[0,0,0,4,1,9,0,0,5],[0,0,0,0,8,0,0,7,9]],

        [[0,0,0,2,6,0,7,0,1],[6,8,0,0,7,0,0,9,0],[1,9,0,0,0,4,5,0,0],
         [8,2,0,1,0,0,0,4,0],[0,0,4,6,0,2,9,0,0],[0,5,0,0,0,3,0,2,8],
         [0,0,9,3,0,0,0,7,4],[0,4,0,0,5,0,0,3,6],[7,0,3,0,1,8,0,0,0]],

        [[0,2,0,6,0,8,0,0,0],[5,8,0,0,0,9,7,0,0],[0,0,0,0,4,0,0,0,0],
         [3,7,0,0,0,0,5,0,0],[6,0,0,0,0,0,0,0,4],[0,0,8,0,0,0,0,1,3],
         [0,0,0,0,2,0,0,0,0],[0,0,9,8,0,0,0,3,6],[0,0,0,3,0,6,0,9,0]],

        [[0,3,0,0,0,0,0,2,0],[0,0,0,0,0,0,0,1,4],[0,0,6,0,1,0,0,7,3],
         [0,2,0,0,0,0,0,0,0],[0,1,0,0,0,0,0,4,0],[0,0,0,0,0,0,0,5,0],
         [3,4,0,0,5,0,6,0,0],[2,0,0,0,0,0,0,0,0],[0,8,0,0,0,0,0,9,0]],
    ],
    "Medium": [
        [[0,0,0,0,0,0,6,8,0],[0,0,0,0,7,3,0,0,9],[3,0,9,0,0,0,0,4,5],
         [4,9,0,0,0,0,0,0,0],[8,0,3,0,5,0,9,0,2],[0,0,0,0,0,0,0,3,6],
         [9,6,0,0,0,0,3,0,8],[7,0,0,6,8,0,0,0,0],[0,2,8,0,0,0,0,0,0]],

        [[0,0,5,3,0,0,0,0,0],[8,0,0,0,0,0,0,2,0],[0,7,0,0,1,0,5,0,0],
         [4,0,0,0,0,5,3,0,0],[0,1,0,0,7,0,0,0,6],[0,0,3,2,0,0,0,8,0],
         [0,6,0,5,0,0,0,0,9],[0,0,4,0,0,0,0,3,0],[0,0,0,0,0,9,7,0,0]],

        [[0,0,0,6,0,0,4,0,0],[7,0,0,0,0,3,6,0,0],[0,0,0,0,9,1,0,8,0],
         [0,0,0,0,0,0,0,0,0],[0,5,0,1,8,0,0,0,3],[0,0,0,3,0,6,0,4,5],
         [0,4,0,2,0,0,0,6,0],[9,0,3,0,0,0,0,0,0],[0,2,0,0,0,0,1,0,0]],

        [[0,3,0,0,0,0,0,2,0],[6,0,0,0,0,0,0,5,0],[0,0,0,9,0,8,0,0,7],
         [0,0,5,0,4,0,1,0,0],[0,7,0,0,0,0,0,3,0],[0,0,1,0,6,0,4,0,0],
         [4,0,0,7,0,9,0,0,0],[0,5,0,0,0,0,0,0,6],[0,2,0,0,0,0,0,4,0]],
    ],
    "Hard": [
        [[8,0,0,0,0,0,0,0,0],[0,0,3,6,0,0,0,0,0],[0,7,0,0,9,0,2,0,0],
         [0,5,0,0,0,7,0,0,0],[0,0,0,0,4,5,7,0,0],[0,0,0,1,0,0,0,3,0],
         [0,0,1,0,0,0,0,6,8],[0,0,8,5,0,0,0,1,0],[0,9,0,0,0,0,4,0,0]],

        [[0,0,0,0,0,0,0,0,0],[0,0,0,0,0,3,0,8,5],[0,0,1,0,2,0,0,0,0],
         [0,0,0,5,0,7,0,0,0],[0,0,4,0,0,0,1,0,0],[0,9,0,0,0,0,0,0,0],
         [5,0,0,0,0,0,0,7,3],[0,0,2,0,1,0,0,0,0],[0,0,0,0,4,0,0,0,9]],

        [[1,0,0,0,0,7,0,9,0],[0,3,0,0,2,0,0,0,8],[0,0,9,6,0,0,5,0,0],
         [0,0,5,3,0,0,9,0,0],[0,1,0,0,8,0,0,0,2],[6,0,0,0,0,4,0,0,0],
         [3,0,0,0,0,0,0,1,0],[0,4,0,0,0,0,0,0,7],[0,0,7,0,0,0,3,0,0]],

        [[0,0,5,0,0,0,0,0,0],[0,0,0,0,0,0,0,2,0],[0,4,0,0,0,0,9,0,0],
         [6,0,0,0,0,0,0,0,1],[0,0,0,4,0,5,0,0,0],[1,0,0,0,0,0,0,0,7],
         [0,0,2,0,0,0,0,6,0],[0,3,0,0,0,0,0,0,0],[0,0,0,0,0,0,8,0,0]],
    ],
}

# =======================================================================
#  NEIGHBOR LOOKUP  (precomputed for speed)
# =======================================================================

#this precompute all neighbors for every cell so we dont recalculate each time
def _build_neighbor_map():
    nb = {}
    for row in range(9):
        for col in range(9):
            s = set()
            for c in range(9):
                if c != col: s.add((row, c))
            for r in range(9):
                if r != row: s.add((r, col))
            br, bc = 3*(row//3), 3*(col//3)
            for r in range(br, br+3):
                for c in range(bc, bc+3):
                    if (r,c) != (row,col): s.add((r,c))
            nb[(row,col)] = s
    return nb

NEIGHBORS = _build_neighbor_map()

# =======================================================================
#  CSP ALGORITHMS
# =======================================================================

#this build initial domains for all cells
#fixed cells get single value domain, empty cells get all values minus used by neighbors
def build_domains(grid):
    domains = {}
    for r in range(9):
        for c in range(9):
            if grid[r][c] != 0:
                domains[(r,c)] = {grid[r][c]}
            else:
                used = {grid[nr][nc] for nr,nc in NEIGHBORS[(r,c)] if grid[nr][nc] != 0}
                domains[(r,c)] = set(range(1,10)) - used
    return domains


#revise function check if we can remove any value from Xi domain
#value x in Xi has no support if xj is assigned to x (so xi cant also be x)
def revise(domains, xi, xj):
    revised = False
    to_remove = set()
    for x in domains[xi]:
        if domains[xj] <= {x}:
            to_remove.add(x)
    if to_remove:
        domains[xi] -= to_remove
        revised = True
    return revised


#AC3 algorithm enforce arc consistency, return False if inconsistency found
#only queue arcs where xi is not a given clue cell to avoid wrong pruning
def ac3(domains, given_cells):
    queue = []
    for xi in domains:
        if xi not in given_cells:
            for xj in NEIGHBORS[xi]:
                queue.append((xi, xj))

    while queue:
        xi, xj = queue.pop(0)
        if revise(domains, xi, xj):
            if len(domains[xi]) == 0:
                return False
            for xk in NEIGHBORS[xi]:
                if xk != xj and xi not in given_cells:
                    queue.append((xk, xi))
    return True


#propagate constraints by filling cells with single domain value repeatedly
def propagate(domains):
    changed = True
    while changed:
        changed = False
        for cell in list(domains.keys()):
            if len(domains[cell]) == 1:
                val = next(iter(domains[cell]))
                for nb in NEIGHBORS[cell]:
                    if val in domains[nb] and len(domains[nb]) > 1:
                        domains[nb].discard(val)
                        if len(domains[nb]) == 0:
                            return False
                        changed = True
    return True


#check if value is consistent with current grid assignment
def is_consistent(grid, row, col, value):
    for c in range(9):
        if c != col and grid[row][c] == value:
            return False
    for r in range(9):
        if r != row and grid[r][col] == value:
            return False
    br, bc = 3*(row//3), 3*(col//3)
    for r in range(br, br+3):
        for c in range(bc, bc+3):
            if (r,c) != (row,col) and grid[r][c] == value:
                return False
    return True


#backtrack search with MRV heuristic and forward checking
def backtrack(grid, domains):
    best = None
    best_len = 10
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                l = len(domains[(r,c)])
                if l == 0:
                    return False
                if l < best_len:
                    best_len = l
                    best = (r, c)

    if best is None:
        return True

    r, c = best
    for val in sorted(domains[(r,c)]):
        if is_consistent(grid, r, c, val):
            grid[r][c] = val
            saved = {k: set(v) for k, v in domains.items()}
            domains[(r,c)] = {val}

            if propagate(domains):
                if backtrack(grid, domains):
                    return True

            grid[r][c] = 0
            for k in domains:
                domains[k] = saved[k]

    return False


#main solve entry point, run selected algorithm and return solution + time
def solve_puzzle(puzzle, algorithm):
    grid = copy.deepcopy(puzzle)
    given = {(r,c) for r in range(9) for c in range(9) if puzzle[r][c] != 0}
    domains = build_domains(grid)
    t0 = time.perf_counter()

    if algorithm == "AC-3":
        if not ac3(domains, given):
            return None, (time.perf_counter()-t0)*1000
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0 and len(domains[(r,c)]) == 1:
                    grid[r][c] = next(iter(domains[(r,c)]))
        if any(grid[r][c] == 0 for r in range(9) for c in range(9)):
            if not backtrack(grid, domains):
                return None, (time.perf_counter()-t0)*1000

    else:
        if not backtrack(grid, domains):
            return None, (time.perf_counter()-t0)*1000

    elapsed = (time.perf_counter()-t0)*1000
    complete = all(grid[r][c] != 0 for r in range(9) for c in range(9))
    return (grid if complete else None), elapsed


# =======================================================================
#  COLOUR PALETTE
# =======================================================================

BG             = "#0d0d12"
PANEL_BG       = "#14161e"
GLASS_FILL     = "#1c1f2b"
BORDER_COL     = "#2a2d40"
ACCENT         = "#8fa8f8"
ACCENT2        = "#6b85e8"
TEXT_PRI       = "#dde2f0"
TEXT_SEC       = "#6a7090"
TEXT_MUTED     = "#3a3e55"
GREEN          = "#5db888"
ORANGE         = "#e0904a"
RED            = "#d85a68"
YELLOW         = "#d8c048"
PURPLE         = "#9070d8"
WHITE          = "#eef0ff"

CELL_EMPTY_BG  = "#171922"
CELL_FIXED_BG  = "#0f1018"
CELL_SELECT_BG = "#1e2238"
CELL_HINT_BG   = "#0f2018"
CELL_ERROR_BG  = "#28101a"
CELL_SOLVED_BG = "#101e2a"
CELL_HOVER_BG  = "#191c2a"

FIXED_FG       = "#c8ccde"
USER_FG        = ACCENT
HINT_FG        = GREEN
SOLVED_FG      = "#7aaed8"
ERROR_FG       = RED

BOX_LINE       = "#383c58"
CELL_LINE      = "#1e2030"

# =======================================================================
#  GUI
# =======================================================================

class SudokuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku CSP Solver — AI Lab Module 2")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.difficulty  = tk.StringVar(value="Easy")
        self.puzzle_num  = tk.IntVar(value=1)
        self.algorithm   = tk.StringVar(value="AC-3")
        self.selected    = None
        self.puzzle      = None
        self.user_grid   = None
        self.solution    = None
        self.cells       = {}
        self.hint_cells  = set()
        self.error_cells = set()

        self._build_ui()
        self._load_puzzle()

    # ── build UI ──────────────────────────────────────────────────────
    def _build_ui(self):
        left = tk.Frame(self.root, bg=BG, padx=20, pady=16)
        left.grid(row=0, column=0)

        tk.Label(left, text="SUDOKU  CSP  SOLVER",
                 font=("Courier New", 14, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=(0,2))

        tk.Label(left, text="Arc Consistency-3  vs  Backtracking Search",
                 font=("Courier New", 9), bg=BG, fg=TEXT_SEC).pack(pady=(0,10))

        CANVAS_SIZE = 468
        self.canvas = tk.Canvas(left, width=CANVAS_SIZE, height=CANVAS_SIZE,
                                bg=CELL_EMPTY_BG, highlightthickness=2,
                                highlightbackground=BORDER_COL)
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self._on_click)
        self.root.bind("<Key>", self._on_key)

        self.time_label = tk.Label(left, text="Time: --",
                                   font=("Courier New", 10),
                                   bg=BG, fg=TEXT_SEC, pady=5)
        self.time_label.pack()

        right = tk.Frame(self.root, bg=PANEL_BG, padx=16, pady=16, width=210)
        right.grid(row=0, column=1, sticky="ns")
        right.grid_propagate(False)

        rb_cfg = dict(bg=PANEL_BG, activebackground=PANEL_BG,
                      selectcolor=GLASS_FILL, fg=TEXT_PRI,
                      activeforeground=ACCENT,
                      font=("Courier New", 10))

        self._sep(right, "DIFFICULTY")
        for d in ["Easy", "Medium", "Hard"]:
            tk.Radiobutton(right, text=d, variable=self.difficulty, value=d,
                           command=self._on_difficulty_change, **rb_cfg).pack(anchor="w", padx=6)

        self._sep(right, "PUZZLE")
        for i in range(1, 5):
            tk.Radiobutton(right, text=f"Puzzle {i}", variable=self.puzzle_num, value=i,
                           command=self._load_puzzle, **rb_cfg).pack(anchor="w", padx=6)

        self._sep(right, "ALGORITHM")
        for a in ["AC-3", "Backtracking"]:
            tk.Radiobutton(right, text=a, variable=self.algorithm, value=a,
                           **rb_cfg).pack(anchor="w", padx=6)

        self._sep(right, "ACTIONS")
        btn = dict(bg=GLASS_FILL, activebackground=BORDER_COL,
                   activeforeground=WHITE, font=("Courier New", 10, "bold"),
                   relief="flat", bd=0, padx=8, pady=5, cursor="hand2")

        tk.Button(right, text="  SOLVE  ", fg=ACCENT,
                  command=self._solve, **btn).pack(fill="x", pady=2, padx=4)
        tk.Button(right, text="  HINT   ", fg=GREEN,
                  command=self._hint, **btn).pack(fill="x", pady=2, padx=4)
        tk.Button(right, text="  CHECK  ", fg=YELLOW,
                  command=self._check, **btn).pack(fill="x", pady=2, padx=4)
        tk.Button(right, text="  RESET  ", fg=ORANGE,
                  command=self._load_puzzle, **btn).pack(fill="x", pady=2, padx=4)

        self._sep(right, "LEGEND")
        for fg, bg, lbl in [
            (FIXED_FG,  CELL_FIXED_BG,  "Given clue"),
            (USER_FG,   CELL_EMPTY_BG,  "Your input"),
            (HINT_FG,   CELL_HINT_BG,   "Hint cell"),
            (SOLVED_FG, CELL_SOLVED_BG, "Solved"),
            (ERROR_FG,  CELL_ERROR_BG,  "Conflict"),
        ]:
            row = tk.Frame(right, bg=PANEL_BG)
            row.pack(anchor="w", pady=1, padx=6)
            tk.Label(row, text="  ", bg=bg, relief="flat", width=2).pack(side="left", padx=(0,5))
            tk.Label(row, text=lbl, font=("Courier New", 9),
                     bg=PANEL_BG, fg=TEXT_SEC).pack(side="left")

        self._sep(right, "STATUS")
        self.info_label = tk.Label(right,
            text="Select puzzle\nand press Solve",
            font=("Courier New", 9), bg=PANEL_BG,
            fg=TEXT_SEC, justify="left", wraplength=175)
        self.info_label.pack(anchor="w", padx=6)

    def _sep(self, parent, title):
        tk.Label(parent, text=f"-- {title} --",
                 font=("Courier New", 8), bg=PANEL_BG,
                 fg=TEXT_MUTED).pack(anchor="w", pady=(10,1))
        tk.Frame(parent, bg=BORDER_COL, height=1).pack(fill="x", pady=(0,3))

    # ── load puzzle ───────────────────────────────────────────────────
    def _load_puzzle(self):
        d = self.difficulty.get()
        n = self.puzzle_num.get() - 1
        self.puzzle      = copy.deepcopy(PUZZLES[d][n])
        self.user_grid   = copy.deepcopy(self.puzzle)
        self.solution    = None
        self.selected    = None
        self.hint_cells  = set()
        self.error_cells = set()
        self.time_label.config(text="Time: --", fg=TEXT_SEC)
        self.info_label.config(
            text=f"{d}  Puzzle {n+1}\nPress Solve to run\n{self.algorithm.get()}")
        self._draw_grid()

    def _on_difficulty_change(self):
        self.puzzle_num.set(1)
        self._load_puzzle()

    # ── draw ──────────────────────────────────────────────────────────
    def _draw_grid(self):
        self.canvas.delete("all")
        self.cells = {}
        S  = 468
        M  = 10
        GS = (S - 2*M) / 9
        self.gstart = M
        self.gcell  = GS

        for r in range(9):
            for c in range(9):
                x1 = M + c*GS;  y1 = M + r*GS
                x2 = x1 + GS;   y2 = y1 + GS

                if (r,c) == self.selected:
                    fill = CELL_SELECT_BG
                elif (r,c) in self.error_cells:
                    fill = CELL_ERROR_BG
                elif (r,c) in self.hint_cells:
                    fill = CELL_HINT_BG
                elif self.solution and self.puzzle[r][c] == 0 and self.user_grid[r][c] != 0:
                    fill = CELL_SOLVED_BG
                elif self.puzzle[r][c] != 0:
                    fill = CELL_FIXED_BG
                else:
                    fill = CELL_EMPTY_BG

                self.cells[(r,c)] = self.canvas.create_rectangle(
                    x1, y1, x2, y2, fill=fill, outline="")

                #shade same row/col/box as selected
                if self.selected and (r,c) != self.selected:
                    sr, sc = self.selected
                    if r==sr or c==sc or (r//3==sr//3 and c//3==sc//3):
                        self.canvas.create_rectangle(
                            x1, y1, x2, y2,
                            fill="#171a28", outline="", stipple="gray12")

                val = self.user_grid[r][c]
                if val != 0:
                    if self.puzzle[r][c] != 0:
                        fg    = FIXED_FG
                        font  = ("Courier New", int(GS*0.48), "bold")
                    elif (r,c) in self.hint_cells:
                        fg    = HINT_FG
                        font  = ("Courier New", int(GS*0.46), "bold")
                    elif (r,c) in self.error_cells:
                        fg    = ERROR_FG
                        font  = ("Courier New", int(GS*0.46), "bold")
                    elif self.solution:
                        fg    = SOLVED_FG
                        font  = ("Courier New", int(GS*0.46), "bold")
                    else:
                        fg    = USER_FG
                        font  = ("Courier New", int(GS*0.46))
                    self.canvas.create_text(
                        x1+GS/2, y1+GS/2, text=str(val), fill=fg, font=font)

        #grid lines — thin for cells, thick for boxes
        for i in range(10):
            x = M + i*GS;  y = M + i*GS
            w = 2 if i % 3 == 0 else 0.6
            col = BOX_LINE if i % 3 == 0 else CELL_LINE
            self.canvas.create_line(x, M, x, S-M, fill=col, width=w)
            self.canvas.create_line(M, y, S-M, y, fill=col, width=w)

    # ── click ─────────────────────────────────────────────────────────
    def _on_click(self, event):
        c = int((event.x - self.gstart) // self.gcell)
        r = int((event.y - self.gstart) // self.gcell)
        if 0 <= r < 9 and 0 <= c < 9:
            self.selected = (r, c)
            self._draw_grid()

    # ── key input ─────────────────────────────────────────────────────
    def _on_key(self, event):
        if self.selected is None:
            return
        r, c = self.selected

        if event.keysym in [str(i) for i in range(1,10)]:
            if self.puzzle[r][c] == 0:
                val = int(event.keysym)
                self.user_grid[r][c] = val
                self.error_cells.discard((r,c))
                if not is_consistent(self.user_grid, r, c, val):
                    self.error_cells.add((r,c))
        elif event.keysym in ("BackSpace","Delete","0"):
            if self.puzzle[r][c] == 0:
                self.user_grid[r][c] = 0
                self.error_cells.discard((r,c))
        elif event.keysym == "Up"    and r > 0: self.selected = (r-1, c)
        elif event.keysym == "Down"  and r < 8: self.selected = (r+1, c)
        elif event.keysym == "Left"  and c > 0: self.selected = (r, c-1)
        elif event.keysym == "Right" and c < 8: self.selected = (r, c+1)

        self._draw_grid()

    # ── solve ─────────────────────────────────────────────────────────
    def _solve(self):
        algo = self.algorithm.get()
        d    = self.difficulty.get()
        n    = self.puzzle_num.get()
        self.info_label.config(text=f"Running {algo}...\nPlease wait")
        self.root.update()

        sol, elapsed = solve_puzzle(self.puzzle, algo)

        if sol is None:
            self.info_label.config(text="No solution found!")
            messagebox.showerror("Error", "Solver could not find a solution.")
            return

        self.solution    = sol
        self.user_grid   = copy.deepcopy(sol)
        self.error_cells = set()

        ms_str = f"{elapsed:.3f} ms"
        self.time_label.config(
            text=f"Time: {ms_str}  |  {algo}",
            fg=GREEN if elapsed < 20 else YELLOW)

        self.info_label.config(
            text=f"{d}  Puzzle {n}\n{algo}\nTime: {ms_str}")
        self._draw_grid()

    # ── hint ──────────────────────────────────────────────────────────
    def _hint(self):
        if self.solution is None:
            sol, _ = solve_puzzle(self.puzzle, self.algorithm.get())
            if sol is None:
                messagebox.showerror("Error", "Cannot generate hint — no solution found.")
                return
            self.solution = sol

        for r in range(9):
            for c in range(9):
                if self.user_grid[r][c] == 0:
                    self.user_grid[r][c] = self.solution[r][c]
                    self.hint_cells.add((r,c))
                    self.error_cells.discard((r,c))
                    self.selected = (r,c)
                    self.info_label.config(
                        text=f"Hint given:\nRow {r+1}, Col {c+1} = {self.solution[r][c]}")
                    self._draw_grid()
                    return

        messagebox.showinfo("Hint", "Puzzle is already complete!")

    # ── check ─────────────────────────────────────────────────────────
    def _check(self):
        if self.solution is None:
            sol, _ = solve_puzzle(self.puzzle, self.algorithm.get())
            if sol is None:
                messagebox.showerror("Error", "Cannot check — no solution found.")
                return
            self.solution = sol

        self.error_cells = set()
        wrong = 0
        for r in range(9):
            for c in range(9):
                if self.puzzle[r][c] == 0 and self.user_grid[r][c] != 0:
                    if self.user_grid[r][c] != self.solution[r][c]:
                        self.error_cells.add((r,c))
                        wrong += 1

        empty = sum(1 for r in range(9) for c in range(9)
                    if self.user_grid[r][c] == 0)

        if wrong == 0 and empty == 0:
            self.info_label.config(text="Solved correctly!\nAll cells correct.")
            messagebox.showinfo("Check", "Puzzle solved correctly!")
        elif wrong == 0:
            self.info_label.config(text=f"No errors so far!\n{empty} cells remaining")
        else:
            self.info_label.config(text=f"{wrong} error(s) found\nHighlighted in red")

        self._draw_grid()


# =======================================================================
if __name__ == "__main__":
    root = tk.Tk()
    app  = SudokuApp(root)
    root.mainloop()