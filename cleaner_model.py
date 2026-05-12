import random

board = [
    ["Dirty","Dirty","Dirty"],
    ["Dirty", "Clean", "Dirty"],
    ["Clean", "Dirty", "Clean"],
    ["Dirty", "Clean", "Dirty"]
]

ROWS = len(board)
COLS = len(board[0])

rules = {
    "Dirty": "SUCK",
    "Clean": "MOVE"
}

visited = set()

def percept(x, y):
    return (x, y, board[x][y])

def interpret_input(percept):

    x, y, status = percept

    state = {
        "x": x,
        "y": y,
        "status": status
    }

    return state

def valid_moves(x, y):

    moves = []

    if y + 1 < COLS:
        moves.append(("RIGHT", x, y + 1))

    if y - 1 >= 0:
        moves.append(("LEFT", x, y - 1))

    if x - 1 >= 0:
        moves.append(("UP", x - 1, y))

    if x + 1 < ROWS:
        moves.append(("DOWN", x + 1, y))

    return moves

def rule_match(state, rules):

    if state["status"] == "Dirty":
        return rules["Dirty"]

    return rules["Clean"]

def model_based_agent(percept):

    state = interpret_input(percept)

    rule = rule_match(state, rules)

    if rule == "SUCK":
        return "SUCK"

    moves = valid_moves(state["x"], state["y"])

    unvisited = []

    for move in moves:

        direction, nx, ny = move

        if (nx, ny) not in visited:
            unvisited.append(move)

    if len(unvisited) > 0:

        direction, nx, ny = random.choice(unvisited)

    else:

        direction, nx, ny = random.choice(moves)

    return direction

def act(action, x, y):

    if action == "SUCK":

        board[x][y] = "Clean"

    elif action == "RIGHT":

        y += 1

    elif action == "LEFT":

        y -= 1

    elif action == "UP":

        x -= 1

    elif action == "DOWN":

        x += 1

    visited.add((x, y))

    return x, y

def print_board(agent_x, agent_y):

    for i in range(ROWS):

        row = []

        for j in range(COLS):

            cell = board[i][j]

            if i == agent_x and j == agent_y:
                row.append(f"A({cell})")
            else:
                row.append(cell)

        print(row)

    print()

def all_clean():

    for row in board:

        if "Dirty" in row:
            return False

    return True

agent_x = 0
agent_y = 0

while True:

    agent_x = int(input("x: "))
    agent_y = int(input("y: "))

    if agent_x >= ROWS or agent_x < 0:

        print("nhập lại x(0-3),y(0-2)")

    elif agent_y >= COLS or agent_y < 0:

        print("nhập lại x(0-3),y(0-2)")

    else:
        break

x, y = agent_x, agent_y

visited.add((x, y))

while True:

    print_board(x, y)

    p = percept(x, y)

    print("PERCEPT:", p)

    print("VISITED:", visited)

    action = model_based_agent(p)

    print("ACTION:", action)

    x, y = act(action, x, y)

    if all_clean():

        print_board(x, y)

        print("ALL CLEAN!")

        break

    print("-" * 30)