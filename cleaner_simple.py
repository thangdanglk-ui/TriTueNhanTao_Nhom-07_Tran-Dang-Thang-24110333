import random
'''
function simple_reflex_agent(percept) returns action
   persistent: rules
   state <- interpret-input(percept)
   rule <- rule-match(state, rules)
   action <- rule.Action
   return action
'''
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
        moves.append("RIGHT")

    if y - 1 >= 0:
        moves.append("LEFT")

    if x - 1 >= 0:
        moves.append("UP")

    if x + 1 < ROWS:
        moves.append("DOWN")

    return moves



def rule_match(state, rules):

    if state["status"] == "Dirty":
        return rules["Dirty"]

    return rules["Clean"]

def simple_reflex_agent(percept):

    state = interpret_input(percept)

    rule = rule_match(state, rules)

    action = rule
    if action == "MOVE":

        moves = valid_moves(state["x"], state["y"])

        action = random.choice(moves)

    return action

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

while True:

    print_board(x, y)

    p = percept(x, y)

    print("PERCEPT:", p)

    action = simple_reflex_agent(p)

    print("ACTION:", action)

    x, y = act(action, x, y)
    if all_clean():
        print_board(x, y)
        print("ALL CLEAN!")
        break
    print("-" * 30)