"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: GRAPH TRAVERSAL (BFS & DFS)                   ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  BFS:                                                           ║
║    - Shortest path in unweighted graph                         ║
║    - Level-by-level traversal                                   ║
║    - "Nearest X" problems                                       ║
║  DFS:                                                           ║
║    - Connected components                                       ║
║    - Cycle detection                                            ║
║    - Topological sort                                           ║
║    - Any path existence                                         ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  BFS: use a queue (FIFO) — explores level by level             ║
║  DFS: use a stack / recursion — go deep before wide            ║
╚══════════════════════════════════════════════════════════════════╝
"""

from collections import deque, defaultdict

# ─────────────────────────────────────────────
# PATTERN 1: BFS — SHORTEST PATH
# ─────────────────────────────────────────────

def bfs_shortest_path(graph, start, end):
    """Find shortest path from start to end in unweighted graph."""
    if start == end:
        return [start]

    visited = {start}
    queue = deque([(start, [start])])   # (node, path_so_far)

    while queue:
        node, path = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in visited:
                new_path = path + [neighbor]
                if neighbor == end:
                    return new_path
                visited.add(neighbor)
                queue.append((neighbor, new_path))

    return []   # no path


def bfs_level_order(graph, start):
    """BFS by levels — returns list of levels."""
    visited = {start}
    queue = deque([start])
    levels = []

    while queue:
        level = []
        for _ in range(len(queue)):     # process entire level at once
            node = queue.popleft()
            level.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        levels.append(level)

    return levels


# ─────────────────────────────────────────────
# PATTERN 2: GRID BFS (Island / Maze)
# ─────────────────────────────────────────────

def shortest_path_grid(grid):
    """Shortest path from top-left to bottom-right in 0/1 grid.
    0=open, 1=blocked. (LC #1091 variant)
    """
    ROWS, COLS = len(grid), len(grid[0])
    if grid[0][0] == 1 or grid[ROWS-1][COLS-1] == 1:
        return -1

    directions = [(0,1),(1,0),(0,-1),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
    queue = deque([(0, 0, 1)])          # (r, c, dist)
    visited = {(0, 0)}

    while queue:
        r, c, dist = queue.popleft()

        if r == ROWS-1 and c == COLS-1:
            return dist

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < ROWS and 0 <= nc < COLS
                    and grid[nr][nc] == 0 and (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.append((nr, nc, dist + 1))

    return -1


def num_islands(grid):
    """Count islands (connected 1s). (LC #200)"""
    if not grid:
        return 0
    ROWS, COLS = len(grid), len(grid[0])
    count = 0

    def bfs(r, c):
        queue = deque([(r, c)])
        grid[r][c] = '0'               # mark visited by sinking island
        while queue:
            row, col = queue.popleft()
            for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                nr, nc = row + dr, col + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == '1':
                    queue.append((nr, nc))
                    grid[nr][nc] = '0'

    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == '1':
                bfs(r, c)
                count += 1

    return count


# ─────────────────────────────────────────────
# PATTERN 3: DFS — CONNECTED COMPONENTS
# ─────────────────────────────────────────────

def dfs_iterative(graph, start):
    """Iterative DFS — explore all reachable nodes."""
    visited = set()
    stack = [start]
    order = []

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)

    return order


def count_connected_components(n, edges):
    """Count connected components in undirected graph. (LC #323)"""
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = set()
    count = 0

    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    for node in range(n):
        if node not in visited:
            dfs(node)
            count += 1

    return count


# ─────────────────────────────────────────────
# PATTERN 4: TOPOLOGICAL SORT (BFS / Kahn's Algorithm)
# ─────────────────────────────────────────────
# Process nodes with 0 in-degree first.
# Each time we remove a node, reduce in-degree of neighbors.

def topological_sort_bfs(n, prerequisites):
    """Topological sort using BFS (Kahn's). (LC #207 Course Schedule)"""
    in_degree = [0] * n
    graph = defaultdict(list)

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    # Start with all nodes that have no prerequisites
    queue = deque([i for i in range(n) if in_degree[i] == 0])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return order if len(order) == n else []  # empty = cycle detected


def topological_sort_dfs(n, prerequisites):
    """Topological sort using DFS post-order."""
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    visited = set()
    cycle = set()
    result = []

    def dfs(node):
        if node in cycle:
            return False        # cycle detected
        if node in visited:
            return True

        cycle.add(node)
        for neighbor in graph[node]:
            if not dfs(neighbor):
                return False
        cycle.remove(node)
        visited.add(node)
        result.append(node)
        return True

    for node in range(n):
        if not dfs(node):
            return []

    return result[::-1]         # reverse post-order = topological order


# ─────────────────────────────────────────────
# PATTERN 5: MULTI-SOURCE BFS
# ─────────────────────────────────────────────
# Start BFS from MULTIPLE sources simultaneously.
# "Distance from nearest X" type problems.

def walls_and_gates(rooms):
    """Fill each empty room with distance to nearest gate. (LC #286)
    0=gate, -1=wall, INF=empty room.
    """
    INF = float('inf')
    ROWS, COLS = len(rooms), len(rooms[0])
    queue = deque()

    # All gates as starting points
    for r in range(ROWS):
        for c in range(COLS):
            if rooms[r][c] == 0:
                queue.append((r, c))

    while queue:
        r, c = queue.popleft()
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS and rooms[nr][nc] == INF:
                rooms[nr][nc] = rooms[r][c] + 1
                queue.append((nr, nc))

    return rooms


# ─────────────────────────────────────────────
# PATTERN 6: CYCLE DETECTION IN DIRECTED GRAPH
# ─────────────────────────────────────────────

def has_cycle_directed(n, edges):
    """Detect cycle in directed graph using DFS colors."""
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    WHITE, GRAY, BLACK = 0, 1, 2     # unvisited, in-progress, done
    color = [WHITE] * n

    def dfs(node):
        color[node] = GRAY
        for neighbor in graph[node]:
            if color[neighbor] == GRAY:
                return True          # back edge = cycle
            if color[neighbor] == WHITE and dfs(neighbor):
                return True
        color[node] = BLACK
        return False

    return any(dfs(i) for i in range(n) if color[i] == WHITE)


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== GRAPH TRAVERSAL ===")

    graph = {
        'A': ['B', 'C'], 'B': ['A', 'D', 'E'],
        'C': ['A', 'F'], 'D': ['B'], 'E': ['B', 'F'], 'F': ['C', 'E']
    }
    print(f"Shortest path A→F: {bfs_shortest_path(graph, 'A', 'F')}")
    print(f"BFS levels from A: {bfs_level_order(graph, 'A')}")

    grid1 = [["1","1","0","0","0"],["1","1","0","0","0"],
             ["0","0","1","0","0"],["0","0","0","1","1"]]
    print(f"Num islands: {num_islands(grid1)}")   # 3

    print(f"Connected components n=5 edges=[(0,1),(1,2),(3,4)]: {count_connected_components(5, [(0,1),(1,2),(3,4)])}")  # 2

    prereqs = [[1,0],[2,0],[3,1],[3,2]]
    print(f"Topo sort BFS: {topological_sort_bfs(4, prereqs)}")
    print(f"Topo sort DFS: {topological_sort_dfs(4, prereqs)}")

    print(f"Has cycle directed [(0,1),(1,2),(2,0)]: {has_cycle_directed(3, [(0,1),(1,2),(2,0)])}")  # True
    print(f"Has cycle directed [(0,1),(1,2)]: {has_cycle_directed(3, [(0,1),(1,2)])}")             # False

    INF = float('inf')
    rooms = [[-1,0,INF,INF],[INF,INF,INF,-1],[INF,-1,INF,-1],[0,-1,INF,INF]]
    print(f"Walls and gates:\n")
    for row in walls_and_gates(rooms):
        print(f"  {row}")
