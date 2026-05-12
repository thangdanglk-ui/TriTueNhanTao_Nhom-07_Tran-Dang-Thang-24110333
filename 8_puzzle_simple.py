import random
'''
function simple_reflex_agent(percept) returns action
   persistent: rules
   state <- interpret-input(percept)
   rule <- rule-match(state, rules)
   action <- rule.Action
   return action
'''
state = [
    [1, 3, 5],
    [4, 6, 8],
    [2, 7, 0]
]
goal = [[1,2,3],[6,5,4],[7,8,0]]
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

def update_state(board, action):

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

def simple_reflex_agent(percept):

    current_state = interpret_input(percept)

    possible_actions = rule_match(current_state, rules)

    print("Possible actions:", possible_actions)

    action = possible_actions[random.randint(0,len(possible_actions)-1)]

    print("Chosen action:", action)

    new_state = update_state(percept, action)

    return new_state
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
    for i in range(3):
        for j in range(3):
            if board[i][j] != goal[i][j]:
                return False
    return True
print("INITIAL BOARD:")
print_board(state)


while not attain_goal(state):
    state = simple_reflex_agent(state)
    print_board(state)