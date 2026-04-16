import random


GRID_SIZE = 6
TOTAL_NODES = GRID_SIZE * GRID_SIZE

#convert node number to x,y
def node_to_xy(node):
    x = node//GRID_SIZE
    y = node%GRID_SIZE
    return x, y
#convert (x,y) to node number
def xy_to_node(x,y):
    return x * GRID_SIZE + y
#Create maze with random start,goal,barriers
def create_maze():
    nodes = list(range(TOTAL_NODES))
#start 0-11
    start = random.choice(range(0,12))
#goal 24-35
    goal = random.choice(range(24,36))
#barriers : 4 random (excluding start and goal)
    remaining = [n for n in nodes if n not in [start,goal]]
    barriers = set(random.sample(remaining,4))
    return start,goal,barriers
#Get neighbors (including diagonals )
def get_neighbors(node, barriers):
    directions = [
        (-1,-1), (-1,0), (-1,1),
        (0, -1),         (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]
    x,y = node_to_xy(node)
    neighbors = []

    for dx, dy in directions :
        nx, ny = x + dx, y + dy
        if 0<=nx<GRID_SIZE and 0<=ny<GRID_SIZE:
            neighbor_node = xy_to_node(nx,ny)
            if neighbor_node not in barriers:
                neighbors.append(neighbor_node)

    neighbors.sort()
    return neighbors

def Chebyshev_Distance(node, goal):
    x1,y1 = node_to_xy(node)
    x2,y2 = node_to_xy(goal)

    return max(abs(x1-x2),abs(y1-y2))

def print_maze(start,goal,barriers):
    print("\n Maze Grid \n")

    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            node = xy_to_node(i,j)

            if node == start:
                print("S",end="")
            elif node == goal:
                print("G",end="")
            elif node in barriers:
                print("X",end="")
            else:
                print(" . ",end="")

        print()

def print_heuristics(goal,barriers):
    print("\n Heuristics \n")
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            node = xy_to_node(i,j)
            if node in barriers:
                print("XX",end="")
            else:
                h = Chebyshev_Distance(node,goal)
                print(f"{h:2d}", end="")
        print()

start, goal, barriers = create_maze()
print("Start Node:",start,"Coordinates:",node_to_xy(start))
print("Goal Node:",goal,"Coordinates:",node_to_xy(goal))
print("Barrier Nodes:",sorted(barriers))

print_maze(start,goal,barriers)
print_heuristics(goal,barriers)