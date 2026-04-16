import random
import heapq
import statistics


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


def move_cost(node1, node2):
    x1,y1 = node_to_xy(node1)
    x2,y2 = node_to_xy(node2)

    dx = abs(x1-x2)
    dy = abs(y1-y2)

    if dx == 1 and dy == 1:
        return 1.4
    return 1.0
def calculate_path_cost(path):
    if not path or len(path)<2:
        return 0
    total = 0
    for i in range(len(path)-1):
        total += move_cost(path[i], path[i+1])
    return round(total,2)

#print maze as grid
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
                "path_length": len(final_path)-1,
                "depth_found": depth_limit,
            }
    return{
        "visited_nodes": full_visited_order,
        "time": total_explored,
        "final_path": None,
        "path_cost": None,
        "path_cost" : 0,
        "depth_found": None,


   }

def Chebyshev_Distance(node, goal):
    x1,y1 = node_to_xy(node)
    x2,y2 = node_to_xy(goal)
    return max(abs(x1-x2),abs(y1-y2))

def best_first_search(start,goal,barriers):
    pq = []
    heapq.heappush(pq,(Chebyshev_Distance(start,goal),start))

    visited = set()
    parent = {}
    visited_order = []

    while pq:
        heuristic_value, current = heapq.heappop(pq)
        if current in visited:
            continue
        visited.add(current)
        visited_order.append(current)

        if current == goal:
            path = []
            temp = current
            while temp in parent:
                path.append(temp)
                temp = parent[temp]
            path.append(start)
            path.reverse()

            return{
                "visited_nodes": visited_order,
                "time" : len(visited_order),
                "final_path": path,
                "path_cost" : calculate_path_cost(path),
                "path_length" : len(path) -1
            }
        for neighbor in get_neighbors(current, barriers):
            if neighbor not in visited:
                if neighbor not in parent:
                    parent[neighbor] = current

                heapq.heappush(
                    pq,
                    (Chebyshev_Distance(neighbor,goal),neighbor)
                )
    return {
        "visited_nodes": visited_order,
        "time" : len(visited_order),
        "final_path": None,
        "path_cost": None,
        "path_length": 0,
    }

def safe_mean(values):
    return round(statistics.mean(values),2) if values else 0
def safe_variance(values):
    if len(values) < 2:
        return 0
    return round(statistics.variance(values),2)

iddfs_times = []
iddfs_lengths = []

bestfs_times = []
bestfs_lengths = []

print("\n================= Task 5 RESULTS ================\n")
for run in range(1,4):
    print(f"\n======= Maze {run} ======\n")

    start, goal, barriers = create_maze()

    print("Start Node:", start, "Coordinates:", node_to_xy(start))
    print("Goal Node:", goal, "Coordinates:", node_to_xy(goal))
    print("Barrier Nodes:", sorted(barriers))
    print_maze(start,goal,barriers)

    #IDDFS
    iddfs_result = iterative_deepening_dfs(start,goal,barriers)

    print("\n---------- IDDFS Results ----------")
    print("Visited Nodes:", iddfs_result["visited_nodes"])
    print("Time:", iddfs_result["time"])
    print("Final Path:", iddfs_result["final_path"])
    print("Path Length:", iddfs_result["path_length"])
    print("Path Cost:", iddfs_result["path_cost"])
    print("Depth Found:", iddfs_result["depth_found"])

    #BFS
    bestfs_result = best_first_search(start, goal, barriers,)

    print("\n---------- Best First Search Results ----------")
    print("Visited Nodes:", bestfs_result["visited_nodes"])
    print("Time:", bestfs_result["time"])
    print("Final Path:", bestfs_result["final_path"])
    print("Path Length:", bestfs_result["path_length"])
    print("Path Cost:", bestfs_result["path_cost"])

    #Stire stats
    iddfs_times.append(iddfs_result["time"])
    iddfs_lengths.append(iddfs_result["path_length"])

    bestfs_times.append(bestfs_result["time"])
    bestfs_lengths.append(bestfs_result["path_length"])

    print("\n=============== SUMMARY STATISTICS ===========\n")

    print("IDDFS Times:", iddfs_times)
    print("IDDFS Path Lengths:", iddfs_lengths)
    print("IDDFS Mean Time:", safe_mean(iddfs_times))
    print("IDDFS Variance of Time:", safe_variance(iddfs_times))
    print("IDDFS  Mean Path Length:", safe_mean(iddfs_lengths))
    print("IDDFS Variance of Path Length:", safe_variance(iddfs_lengths))

    print()

    print("Best First Search Times :", bestfs_times)
    print("Best First Search Path Lengths :", bestfs_lengths)
    print("Best First Search Mean Time:", safe_mean(bestfs_times))
    print("Best First Search Variance of Time:", safe_variance(bestfs_times))
    print("Best First Search Mean Path Length:", safe_mean(bestfs_lengths))
    print("Best First Search Variance of Path Length:", safe_variance(bestfs_lengths))
    print()







