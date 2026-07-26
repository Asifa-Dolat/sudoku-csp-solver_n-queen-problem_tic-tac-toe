import random
import math
import time
import ipywidgets as widgets
from IPython.display import display, HTML, clear_output

N = 8
board = []
delay = 0.12

out = widgets.Output()
n_input = widgets.IntText(value=8, description="N Size:", layout=widgets.Layout(width="140px"))
btn_hc = widgets.Button(description="Steepest Hill Climbing")
btn_hc_restart = widgets.Button(description="Random Restarts")
btn_sa = widgets.Button(description="Simulated Annealing")
metrics_html = widgets.HTML(value="")


def attacking_pairs(bd):
    n = len(bd)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if bd[i] == bd[j] or abs(bd[i] - bd[j]) == abs(i - j):
                count += 1
    return count


def random_board(n):
    return [random.randint(0, n - 1) for _ in range(n)]


def render_board(bd, h_value, info_text):
    n = len(bd)
    cell_size = 38
    html = f"<div><b>{info_text}</b> &nbsp;|&nbsp; Attacking Pairs (h) = <b>{h_value}</b></div><br>"
    html += "<table style='border-collapse:collapse;'>"
    for row in range(n):
        html += "<tr>"
        for col in range(n):
            bg = "#EAEAEA" if (row + col) % 2 == 0 else "#7B9EBD"
            piece = "♛" if bd[col] == row else ""
            html += (f"<td style='width:{cell_size}px;height:{cell_size}px;"
                      f"background:{bg};text-align:center;font-size:20px;"
                      f"color:#C0392B;border:1px solid #999;'>{piece}</td>")
        html += "</tr>"
    html += "</table>"

    with out:
        clear_output(wait=True)
        display(HTML(html))
    time.sleep(delay)


def update_metrics(algo_name, moves, restarts, solved, time_taken):
    metrics_html.value = (
        f"<b>Algorithm:</b> {algo_name} | <b>Moves:</b> {moves} | "
        f"<b>Restarts:</b> {restarts} | <b>Solved:</b> {solved} | "
        f"<b>Time:</b> {time_taken:.3f}s"
    )


def best_neighbor(bd):
    n = len(bd)
    best_bd = bd[:]
    best_h = attacking_pairs(bd)
    for col in range(n):
        orig_row = bd[col]
        for row in range(n):
            if row == orig_row:
                continue
            new_bd = bd[:]
            new_bd[col] = row
            h = attacking_pairs(new_bd)
            if h < best_h:
                best_h = h
                best_bd = new_bd
    return best_bd, best_h


def run_hill_climbing(_=None):
    global board, N
    N = n_input.value
    start = time.time()
    board = random_board(N)
    moves = 0
    h = attacking_pairs(board)
    render_board(board, h, "Steepest-Ascent Hill Climbing running...")

    while True:
        neighbor, neighbor_h = best_neighbor(board)
        if neighbor_h >= h:
            break
        board = neighbor
        h = neighbor_h
        moves += 1
        render_board(board, h, f"Hill Climbing Move #{moves}")

    solved = (h == 0)
    time_taken = time.time() - start
    render_board(board, h, "Solution Found!" if solved else "Stuck at local optimum.")
    update_metrics("Hill Climbing", moves, 0, solved, time_taken)


def run_hill_climbing_restarts(_=None, max_restarts=30):
    global board, N
    N = n_input.value
    start = time.time()
    restarts = 0
    total_moves = 0
    solved = False

    while restarts < max_restarts and not solved:
        board = random_board(N)
        h = attacking_pairs(board)
        render_board(board, h, f"Random Restart #{restarts + 1}")

        while True:
            neighbor, neighbor_h = best_neighbor(board)
            if neighbor_h >= h:
                break
            board = neighbor
            h = neighbor_h
            total_moves += 1
            render_board(board, h, f"Restart #{restarts + 1} - Move {total_moves}")

        if h == 0:
            solved = True
        restarts += 1

    time_taken = time.time() - start
    render_board(board, attacking_pairs(board), "Solved!" if solved else "Restart limit reached.")
    update_metrics("HC + Random Restarts", total_moves, restarts, solved, time_taken)


def run_simulated_annealing(_=None, temp=4.0, cooling_rate=0.993, min_temp=0.01):
    global board, N
    N = n_input.value
    start = time.time()
    board = random_board(N)
    h = attacking_pairs(board)
    moves = 0
    render_board(board, h, f"Simulated Annealing: T={temp:.2f}")

    while temp > min_temp and h > 0:
        col = random.randint(0, N - 1)
        row = random.randint(0, N - 1)
        new_bd = board[:]
        new_bd[col] = row
        new_h = attacking_pairs(new_bd)
        delta = new_h - h

        if delta < 0 or random.random() < math.exp(-delta / temp):
            board = new_bd
            h = new_h
            moves += 1

        temp *= cooling_rate
        if moves % 5 == 0:
            render_board(board, h, f"Simulated Annealing: T={temp:.2f}")

    solved = (h == 0)
    time_taken = time.time() - start
    render_board(board, h, "Solved!" if solved else "Cooled down without solution.")
    update_metrics("Simulated Annealing", moves, 0, solved, time_taken)


btn_hc.on_click(run_hill_climbing)
btn_hc_restart.on_click(run_hill_climbing_restarts)
btn_sa.on_click(run_simulated_annealing)

controls = widgets.HBox([n_input, btn_hc, btn_hc_restart, btn_sa])
display(controls, out, metrics_html)