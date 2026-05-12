import random
state = [
    [1, 3, 5],
    [4, 6, 8],
    [2, 7, 0]
]

goal = [
    [1,2,3],
    [6,5,4],
    [7,8,0]
]

visited_states = set()
rules = {

    (0,0): ["RIGHT", "DOWN"],

    (0,1): ["LEFT", "RIGHT", "DOWN"],

    (0,2): ["LEFT", "DOWN"],

    (1,0): ["UP", "RIGHT", "DOWN"],

    (1,1): ["UP", "DOWN", "LEFT", "RIGHT"],

    (1,2): ["UP", "LEFT", "DOWN"],

    (2,0): ["UP", "RIGHT"],

    (2,1): ["UP", "LEFT", "RIGHT"],

    (2,2): ["UP", "LEFT"]
}
def interpret_input(percept):

    for i in range(3):
        for j in range(3):

            if percept[i][j] == 0:
                return (i, j)

def rule_match(state_position, rules):

    return rules.get(state_position)

def copy_board(board):

    return [row[:] for row in board]

def board_to_tuple(board):

    return tuple(tuple(row) for row in board)

def update_state(board, action):

    board = copy_board(board)

    row, col = interpret_input(board)

    if action == "LEFT":

        board[row][col], board[row][col-1] = \
        board[row][col-1], board[row][col]

    elif action == "RIGHT":

        board[row][col], board[row][col+1] = \
        board[row][col+1], board[row][col]

    elif action == "UP":

        board[row][col], board[row-1][col] = \
        board[row-1][col], board[row][col]

    elif action == "DOWN":

        board[row][col], board[row+1][col] = \
        board[row+1][col], board[row][col]

    return board

def model_based_agent(percept):

    current_state = interpret_input(percept)

    possible_actions = rule_match(current_state, rules)

    valid_new_states = []

    for action in possible_actions:

        new_board = update_state(percept, action)

        board_key = board_to_tuple(new_board)

        if board_key not in visited_states:

            valid_new_states.append((action, new_board))


    if len(valid_new_states) == 0:

        print("WARNING: ALL STATES VISITED")

        return None

    chosen_action, chosen_board = random.choice(valid_new_states)

    visited_states.add(board_to_tuple(chosen_board))

    return chosen_board

def print_board(board):

    for row in board:

        for value in row:

            if value == 0:
                print("_", end=" ")
            else:
                print(value, end=" ")

        print()

    print()


def attain_goal(board):

    return board == goal

visited_states.add(board_to_tuple(state))

print("INITIAL BOARD:")
print_board(state)

while True:

    if attain_goal(state):

        print("GOAL REACHED!")
        break

    new_state = model_based_agent(state)

    # kẹt
    if new_state is None:

        print("AGENT STUCK!")
        break

    state = new_state

    print_board(state)