import heapq
# INITIAL STATE OF THE PUZZLE 0 represents the blank tile
initial_state = [
    [2,8,3],
    [1,6,4],
    [7,0,5]
]
# GOAL STATE 
goal_state = [
    [1,2,3],
    [8,0,4],
    [7,6,5]
]
# POSSIBLE MOVEMENTS OF THE BLANK TILE
# Up, Down, Left, Right
moves = [(-1,0),(1,0),(0,-1),(0,1)]

# NODE CLASS
# Represents a state in the search tree
class Node:
    def __init__(self, state, parent, g, h):
        self.state = state
        self.parent = parent
        self.g = g
        self.h = h
        self.f = g + h   # evaluation function
    # required for priority queue comparison
    def __lt__(self, other):
        return self.f < other.f

# HEURISTIC FUNCTION
# Manhattan Distance
def heuristic(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            tile = state[i][j]
            if tile != 0:
                for x in range(3):
                    for y in range(3):
                        if goal_state[x][y] == tile:
                            goal_x, goal_y = x, y
                distance += abs(i - goal_x) + abs(j - goal_y)

    return distance

# FIND POSITION OF BLANK TILE
def find_blank(state):

    for i in range(3):
        for j in range(3):

            if state[i][j] == 0:
                return i, j

# GENERATE SUCCESSOR STATES
def generate_successors(state):
    successors = []
    x, y = find_blank(state)
    for move in moves:
        new_x = x + move[0]
        new_y = y + move[1]
        if 0 <= new_x < 3 and 0 <= new_y < 3:
            new_state = [row[:] for row in state]
            new_state[x][y], new_state[new_x][new_y] = \
            new_state[new_x][new_y], new_state[x][y]

            successors.append(new_state)
    return successors
# PRINT PUZZLE STATE
def print_state(state):

    for row in state:
        print(row)

    print()

# RECONSTRUCT SOLUTION PATH
def get_solution_path(node):

    path = []

    while node:
        path.append(node.state)
        node = node.parent

    return path[::-1]

# A* SEARCH ALGORITHM
def a_star_search():
    open_list = []
    closed_set = set()
    start_node = Node(initial_state, None, 0, heuristic(initial_state))
    heapq.heappush(open_list, start_node)
    while open_list:
        current_node = heapq.heappop(open_list)
        # goal check
        if current_node.state == goal_state:
            return get_solution_path(current_node)
        closed_set.add(str(current_node.state))
        successors = generate_successors(current_node.state)
        for state in successors:
            if str(state) in closed_set:
                continue
            g = current_node.g + 1
            h = heuristic(state)
            new_node = Node(state, current_node, g, h)
            heapq.heappush(open_list, new_node)
    return None
# MAIN PROGRAM
solution = a_star_search()
print("\nSolution Path:\n")
step = 0
for state in solution:
    print("Step", step)
    print_state(state)
    step += 1
print("Total Moves (Cost):", len(solution) - 1)

