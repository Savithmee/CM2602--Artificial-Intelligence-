import random

GRID_SIZE = 6
TOTAL_NODES = GRID_SIZE * GRID_SIZE

def node_to_xy(node):
    x = node//GRID_SIZE
    y = node%GRID_SIZE
    return x, y

def xy_to_node(x,y):
    return x * GRID_SIZE + y

def create_maze():
    nodes = list(range(TOTAL_NODES))

    start = random.choice(range(0,12))

    goal = random.choice(range(24,36))

    remaining = [n for n in nodes if n not in [start,goal]]
    barriers = set(random.sample(remaining,4))
    return start,goal,barriers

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
def move_cost(node1, node2):
    x1,y1 = node_to_xy(node1)
    x2,y2 = node_to_xy(node2)

    dx = abs(x1-x2)
    dy = abs(y1-y2)

    if dx == 1 and dy == 1:
        return 1.4
    return 1.0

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


def depth_limited_search(current, goal, barriers, limit, visited_order,explored_count, path, seen_in_path):
    visited_order.append(current)
    explored_count[0] += 1

    if current == goal:
        return True, path.copy()

    if limit == 0:
        return False, None

    for neighbor in get_neighbors(current, barriers):
        if neighbor not in seen_in_path:
            seen_in_path.add(neighbor)
            path.append(neighbor)

            found, final_path = depth_limited_search(
                neighbor,goal,barriers,
                limit-1,visited_order,
                explored_count,path,seen_in_path
            )
            if found:
                return True, final_path

            path.pop()
            seen_in_path.remove(neighbor)
    return False, None
def iterative_deepening_dfs(start,goal,barriers):
    max_depth = TOTAL_NODES
    full_visited_order = []
    total_explored = 0

    for depth_limit in range(max_depth + 1):
        visited_order_this_round = []
        explored_count_this_round = [0]

        found, final_path = depth_limited_search(
            current= start,
            goal = goal,
            barriers = barriers,
            limit = depth_limit,
            visited_order = visited_order_this_round,
            explored_count = explored_count_this_round,
            path = [start],
            seen_in_path = {start}
        )

        full_visited_order.extend(visited_order_this_round)
        total_explored += explored_count_this_round[0]

        if found:
            total_time = total_explored
            total_path_cost = 0
            for i in range(len(final_path) -1):
                total_path_cost += move_cost(final_path[i],final_path[i+1])

            return{
                "visited_nodes": full_visited_order,
                "time": total_time,
                "final_path": final_path,
                "path_cost": round(total_path_cost,2),
                "depth_found": depth_limit,
            }
    return{
        "visited_nodes": full_visited_order,
        "time": total_explored,
        "final_path": final_path,
        "path_cost": round(total_explored,2),
        "depth_found": depth_limit,

    }


start, goal, barriers = create_maze()
print("Start Node:",start,"Coordinates:",node_to_xy(start))
print("Goal Node:",goal,"Coordinates:",node_to_xy(goal))
print("Barrier Nodes:",sorted(barriers))

print_maze(start,goal,barriers)

result = iterative_deepening_dfs(start,goal,barriers)

print("\n----- Iterative Deepening DFS Result -----")
print("Visited Nodes:",result["visited_nodes"])
print("Time:",result["time"])
print("Final Path:",result["final_path"])
print("Path Cost:",result["path_cost"])
print("Depth Found :",result["depth_found"])
