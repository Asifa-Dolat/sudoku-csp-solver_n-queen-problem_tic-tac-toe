import ipywidgets as widgets
from IPython.display import display, HTML

board = [" "] * 9
buttons = []
info_html = widgets.HTML(value="Your turn (X). Click any cell to start.")
game_over = False

HUMAN = "X"
AI = "O"

nodes_expanded_minimax = 0
nodes_expanded_alphabeta = 0


def check_winner(bd):
    lines = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a, b, c in lines:
        if bd[a] != " " and bd[a] == bd[b] == bd[c]:
            return bd[a]
    if " " not in bd:
        return "Draw"
    return None


def minimax(bd, is_maximizing):
    global nodes_expanded_minimax
    nodes_expanded_minimax += 1

    winner = check_winner(bd)
    if winner == AI:
        return 1
    if winner == HUMAN:
        return -1
    if winner == "Draw":
        return 0

    if is_maximizing:
        best = -999
        for i in range(9):
            if bd[i] == " ":
                bd[i] = AI
                best = max(best, minimax(bd, False))
                bd[i] = " "
        return best
    else:
        best = 999
        for i in range(9):
            if bd[i] == " ":
                bd[i] = HUMAN
                best = min(best, minimax(bd, True))
                bd[i] = " "
        return best


def alphabeta(bd, is_maximizing, alpha, beta):
    global nodes_expanded_alphabeta
    nodes_expanded_alphabeta += 1

    winner = check_winner(bd)
    if winner == AI:
        return 1
    if winner == HUMAN:
        return -1
    if winner == "Draw":
        return 0

    if is_maximizing:
        best = -999
        for i in range(9):
            if bd[i] == " ":
                bd[i] = AI
                best = max(best, alphabeta(bd, False, alpha, beta))
                bd[i] = " "
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = 999
        for i in range(9):
            if bd[i] == " ":
                bd[i] = HUMAN
                best = min(best, alphabeta(bd, True, alpha, beta))
                bd[i] = " "
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best


def find_best_move():
    global nodes_expanded_minimax, nodes_expanded_alphabeta
    nodes_expanded_minimax = 0
    nodes_expanded_alphabeta = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = AI
            minimax(board, False)
            board[i] = " "

    best_score = -999
    best_move = None
    alpha, beta = -999, 999
    for i in range(9):
        if board[i] == " ":
            board[i] = AI
            score = alphabeta(board, False, alpha, beta)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
            alpha = max(alpha, best_score)

    return best_move


def refresh_buttons():
    for i, b in enumerate(buttons):
        b.description = board[i] if board[i] != " " else " "
        b.disabled = (board[i] != " ") or game_over


def human_move(btn):
    global game_over
    index = buttons.index(btn)
    if game_over or board[index] != " ":
        return

    board[index] = HUMAN
    refresh_buttons()

    winner = check_winner(board)
    if winner:
        end_game(winner)
        return

    ai_move()


def ai_move():
    global game_over
    move = find_best_move()
    if move is not None:
        board[move] = AI
    refresh_buttons()

    pruned = nodes_expanded_minimax - nodes_expanded_alphabeta
    info_html.value = (
        f"<b>Minimax Nodes:</b> {nodes_expanded_minimax} | "
        f"<b>Alpha-Beta Nodes:</b> {nodes_expanded_alphabeta} | "
        f"<b>Pruned:</b> {pruned}"
    )

    winner = check_winner(board)
    if winner:
        end_game(winner)


def end_game(winner):
    global game_over
    game_over = True
    msg = "It's a Draw!" if winner == "Draw" else f"Winner: {winner}"
    info_html.value = info_html.value + f" &nbsp; -> <b>{msg}</b>"
    refresh_buttons()


def reset_game(_=None):
    global board, game_over
    board = [" "] * 9
    game_over = False
    refresh_buttons()
    info_html.value = "New Game. Your turn (X)."


buttons = []
rows = []
for r in range(3):
    row_buttons = []
    for c in range(3):
        b = widgets.Button(description=" ", layout=widgets.Layout(width="60px", height="60px"))
        b.on_click(human_move)
        buttons.append(b)
        row_buttons.append(b)
    rows.append(widgets.HBox(row_buttons))

restart_btn = widgets.Button(description="Restart Game")
restart_btn.on_click(reset_game)

display(widgets.VBox(rows), restart_btn, info_html)