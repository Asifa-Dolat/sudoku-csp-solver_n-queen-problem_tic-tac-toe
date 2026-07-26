import time
import ipywidgets as widgets
from IPython.display import display, HTML, clear_output

grid = [[0] * 9 for _ in range(9)]
domains = {}
backtrack_count = 0
cells_solved_by_ac3 = 0

puzzle_input = widgets.Textarea(
    value="530070000\n600195000\n098000060\n800060003\n400803001\n700020006\n060000280\n000419005\n000080079",
    description="Puzzle:",
    layout=widgets.Layout(width="220px", height="180px")
)
solve_btn = widgets.Button(description="Solve")
clear_btn = widgets.Button(description="Clear")
out = widgets.Output()
status_html = widgets.HTML(value="Enter puzzle digits (0 = empty), then click Solve.")
metrics_html = widgets.HTML(value="")

cell_colors = [["white"] * 9 for _ in range(9)]
display_grid = [row[:] for row in grid]


def peers(row, col):
    result = set()
    for c in range(9):
        if c != col:
            result.add((row, c))
    for r in range(9):
        if r != row:
            result.add((r, col))
    box_r, box_c = (row // 3) * 3, (col // 3) * 3
    for r in range(box_r, box_r + 3):
        for c in range(box_c, box_c + 3):
            if (r, c) != (row, col):
                result.add((r, c))
    return result


def init_domains():
    global domains
    domains = {}
    for r in range(9):
        for c in range(9):
            if grid[r][c] != 0:
                domains[(r, c)] = {grid[r][c]}
            else:
                domains[(r, c)] = set(range(1, 10))


def revise(x, y):
    revised = False
    to_remove = set()
    for vx in domains[x]:
        if domains[y] == {vx}:
            to_remove.add(vx)
    if to_remove:
        domains[x] -= to_remove
        revised = True
    return revised


def ac3():
    queue = []
    for r in range(9):
        for c in range(9):
            for p in peers(r, c):
                queue.append(((r, c), p))

    while queue:
        x, y = queue.pop(0)
        if revise(x, y):
            if len(domains[x]) == 0:
                return False
            for p in peers(*x):
                if p != y:
                    queue.append((p, x))
    return True


def select_unassigned_cell(assignment):
    unassigned = [(r, c) for r in range(9) for c in range(9) if assignment[r][c] == 0]
    if not unassigned:
        return None
    unassigned.sort(key=lambda rc: len(domains[rc]))
    return unassigned[0]


def is_consistent(assignment, row, col, value):
    for (pr, pc) in peers(row, col):
        if assignment[pr][pc] == value:
            return False
    return True


def forward_check(assignment, row, col, value, removed):
    ok = True
    for p in peers(row, col):
        pr, pc = p
        if assignment[pr][pc] == 0 and value in domains[p]:
            domains[p].discard(value)
            removed.append((p, value))
            if len(domains[p]) == 0:
                ok = False
    return ok


def undo_forward_check(removed):
    for (p, value) in removed:
        domains[p].add(value)


def backtracking_search(assignment):
    global backtrack_count

    cell = select_unassigned_cell(assignment)
    if cell is None:
        return True

    row, col = cell
    for value in sorted(domains[cell]):
        if is_consistent(assignment, row, col, value):
            assignment[row][col] = value
            display_grid[row][col] = value
            cell_colors[row][col] = "#D4EFDF"

            removed = []
            fc_ok = forward_check(assignment, row, col, value, removed)

            if fc_ok and backtracking_search(assignment):
                return True

            undo_forward_check(removed)
            assignment[row][col] = 0
            display_grid[row][col] = 0
            cell_colors[row][col] = "white"
            backtrack_count += 1

    return False


def render_grid(title):
    html = f"<div><b>{title}</b></div><br><table style='border-collapse:collapse;'>"
    for r in range(9):
        html += "<tr>"
        for c in range(9):
            val = display_grid[r][c]
            text = str(val) if val != 0 else ""
            border_top = "3px solid black" if r % 3 == 0 else "1px solid #999"
            border_left = "3px solid black" if c % 3 == 0 else "1px solid #999"
            border_bottom = "3px solid black" if r == 8 else "1px solid #999"
            border_right = "3px solid black" if c == 8 else "1px solid #999"
            html += (f"<td style='width:30px;height:30px;text-align:center;font-size:15px;"
                     f"background:{cell_colors[r][c]};"
                     f"border-top:{border_top};border-left:{border_left};"
                     f"border-bottom:{border_bottom};border-right:{border_right};'>{text}</td>")
        html += "</tr>"
    html += "</table>"
    with out:
        clear_output(wait=True)
        display(HTML(html))


def parse_puzzle():
    global grid, display_grid, cell_colors
    lines = [line.strip() for line in puzzle_input.value.strip().split("\n") if line.strip()]
    grid = [[0] * 9 for _ in range(9)]
    for r, line in enumerate(lines[:9]):
        for c, ch in enumerate(line[:9]):
            grid[r][c] = int(ch) if ch.isdigit() else 0
    display_grid = [row[:] for row in grid]
    cell_colors = [["white"] * 9 for _ in range(9)]


def solve(_=None):
    global backtrack_count, cells_solved_by_ac3
    parse_puzzle()
    backtrack_count = 0
    start = time.time()

    render_grid("Original Puzzle State")
    init_domains()
    status_html.value = "Executing AC-3 propagation..."

    if not ac3():
        status_html.value = "AC-3 found puzzle is inconsistent."
        return

    cells_solved_by_ac3 = 0
    for (r, c), dom in domains.items():
        if grid[r][c] == 0 and len(dom) == 1:
            cells_solved_by_ac3 += 1
            display_grid[r][c] = next(iter(dom))
            cell_colors[r][c] = "#FCF3CF"

    render_grid("After AC-3 Propagation (Yellow = Solved by AC-3)")
    status_html.value = "AC-3 complete. Executing Backtracking Search (MRV + FC)..."

    assignment = [row[:] for row in grid]
    for (r, c), dom in domains.items():
        if assignment[r][c] == 0 and len(dom) == 1:
            assignment[r][c] = next(iter(dom))

    solved = backtracking_search(assignment)
    time_taken = time.time() - start

    if solved:
        for r in range(9):
            for c in range(9):
                display_grid[r][c] = assignment[r][c]
        render_grid("Solved! (Green = Filled by Backtracking Search)")
        status_html.value = "Solved successfully!"
    else:
        render_grid("No solution exists.")
        status_html.value = "No solution found."

    metrics_html.value = (
        f"<b>Backtracks:</b> {backtrack_count} | "
        f"<b>Solved by AC-3:</b> {cells_solved_by_ac3} | "
        f"<b>Total Time:</b> {time_taken:.3f}s"
    )


def clear_all(_=None):
    global grid, display_grid, cell_colors
    puzzle_input.value = "0" * 9 + "\n" + ("0" * 9 + "\n") * 7 + "0" * 9
    grid = [[0] * 9 for _ in range(9)]
    display_grid = [row[:] for row in grid]
    cell_colors = [["white"] * 9 for _ in range(9)]
    render_grid("Cleared. Enter puzzle digits and click Solve.")
    status_html.value = ""
    metrics_html.value = ""


solve_btn.on_click(solve)
clear_btn.on_click(clear_all)

controls = widgets.HBox([puzzle_input, widgets.VBox([solve_btn, clear_btn])])
display(controls, status_html, out, metrics_html)
render_grid("Enter a puzzle above and click Solve.")