"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: UNION-FIND (Disjoint Set Union)                ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Connect components dynamically                               ║
║  - Detect cycles in undirected graph                            ║
║  - "Are X and Y connected?" in O(α(n)) ≈ O(1)                 ║
║  - Kruskal's MST algorithm                                      ║
║  - Account merging, friend circles                              ║
║                                                                  ║
║ KEY OPERATIONS:                                                  ║
║  find(x) → root of x's component                               ║
║  union(x, y) → merge x and y's components                      ║
║                                                                  ║
║ OPTIMIZATIONS:                                                   ║
║  Path Compression: point all nodes directly to root            ║
║  Union by Rank: attach smaller tree under larger                ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# TEMPLATE: UNION-FIND CLASS
# ─────────────────────────────────────────────

class UnionFind:
    """Union-Find with path compression and union by rank."""

    def __init__(self, n):
        self.parent = list(range(n))    # parent[i] = i initially (self-root)
        self.rank = [0] * n             # rank (approximate height)
        self.components = n             # start with n isolated nodes

    def find(self, x):
        """Find root with path compression."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # PATH COMPRESSION
        return self.parent[x]

    def union(self, x, y):
        """Merge components of x and y. Returns False if already connected."""
        px, py = self.find(x), self.find(y)
        if px == py:
            return False                # already in same component

        # UNION BY RANK: attach smaller tree under larger
        if self.rank[px] < self.rank[py]:
            px, py = py, px             # ensure px has higher rank
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1

        self.components -= 1
        return True

    def connected(self, x, y):
        return self.find(x) == self.find(y)


# ─────────────────────────────────────────────
# PATTERN 1: COUNT CONNECTED COMPONENTS
# ─────────────────────────────────────────────

def count_components(n, edges):
    """Count connected components in undirected graph. (LC #323)"""
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.components


# ─────────────────────────────────────────────
# PATTERN 2: CYCLE DETECTION (UNDIRECTED)
# ─────────────────────────────────────────────

def has_cycle_undirected(n, edges):
    """Detect cycle in undirected graph using Union-Find.
    
    If we try to union two nodes that are already in the same
    component → adding this edge would create a cycle.
    """
    uf = UnionFind(n)
    for u, v in edges:
        if not uf.union(u, v):          # already connected = cycle
            return True
    return False


# ─────────────────────────────────────────────
# PATTERN 3: KRUSKAL'S MST
# ─────────────────────────────────────────────
# Sort edges by weight. Add edge if it connects two different components.

def kruskal_mst(n, edges):
    """Minimum Spanning Tree using Kruskal's algorithm.
    edges = [(weight, u, v), ...]
    Returns total MST weight.
    """
    edges.sort()                        # sort by weight
    uf = UnionFind(n)
    mst_weight = 0
    mst_edges = []

    for weight, u, v in edges:
        if uf.union(u, v):              # connects two components
            mst_weight += weight
            mst_edges.append((u, v, weight))
            if len(mst_edges) == n - 1: # MST has exactly n-1 edges
                break

    return mst_weight, mst_edges


# ─────────────────────────────────────────────
# PATTERN 4: ACCOUNTS MERGE (String-based UF)
# ─────────────────────────────────────────────

def accounts_merge(accounts):
    """Merge accounts sharing an email. (LC #721)"""
    email_to_id = {}
    email_to_name = {}
    uf_parent = {}

    def find(x):
        if x != uf_parent.setdefault(x, x):
            uf_parent[x] = find(uf_parent[x])
        return uf_parent[x]

    def union(x, y):
        uf_parent[find(x)] = find(y)

    for account in accounts:
        name = account[0]
        first_email = account[1]
        for email in account[1:]:
            email_to_name[email] = name
            union(email, first_email)   # link all emails to first

    # Group by root
    from collections import defaultdict
    groups = defaultdict(list)
    for email in email_to_name:
        groups[find(email)].append(email)

    return [[email_to_name[root]] + sorted(emails)
            for root, emails in groups.items()]


# ─────────────────────────────────────────────
# PATTERN 5: REDUNDANT CONNECTION
# ─────────────────────────────────────────────

def find_redundant_connection(edges):
    """Find the edge causing a cycle in a tree. (LC #684)"""
    uf = UnionFind(len(edges) + 1)
    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]
    return []


# ─────────────────────────────────────────────
# PATTERN 6: NUMBER OF ISLANDS WITH UNION-FIND
# ─────────────────────────────────────────────

def num_islands_uf(grid):
    """Count islands using Union-Find. (LC #200 variant)"""
    if not grid:
        return 0
    ROWS, COLS = len(grid), len(grid[0])

    def cell_id(r, c):
        return r * COLS + c

    uf = UnionFind(ROWS * COLS)
    island_count = 0

    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == '1':
                island_count += 1
                for dr, dc in [(1,0),(0,1)]:
                    nr, nc = r+dr, c+dc
                    if (0 <= nr < ROWS and 0 <= nc < COLS
                            and grid[nr][nc] == '1'):
                        if uf.union(cell_id(r,c), cell_id(nr,nc)):
                            island_count -= 1

    return island_count


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== UNION-FIND ===")

    uf = UnionFind(5)
    uf.union(0, 1)
    uf.union(1, 2)
    uf.union(3, 4)
    print(f"Connected 0-2? {uf.connected(0, 2)}")   # True
    print(f"Connected 0-3? {uf.connected(0, 3)}")   # False
    print(f"Components: {uf.components}")            # 2

    print(f"Count components n=5 [(0,1),(1,2),(3,4)]: {count_components(5, [(0,1),(1,2),(3,4)])}")  # 2

    print(f"Has cycle [(0,1),(1,2),(2,0)]: {has_cycle_undirected(3, [(0,1),(1,2),(2,0)])}")  # True
    print(f"Has cycle [(0,1),(1,2)]: {has_cycle_undirected(3, [(0,1),(1,2)])}")             # False

    edges = [(1,0,1),(2,0,2),(3,1,2),(4,2,3),(5,3,4)]  # (weight,u,v) sorted
    weight, mst = kruskal_mst(5, edges)
    print(f"Kruskal MST weight: {weight}")

    print(f"Redundant connection [(1,2),(1,3),(2,3)]: {find_redundant_connection([(1,2),(1,3),(2,3)])}")  # [2,3]

    grid = [["1","1","0"],["0","1","0"],["0","0","1"]]
    print(f"Islands (UF) in 3x3 grid: {num_islands_uf(grid)}")  # 2

    accounts = [["John","johnsmith@mail.com","john_newyork@mail.com"],
                ["John","johnsmith@mail.com","john00@mail.com"],
                ["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]
    merged = accounts_merge(accounts)
    print(f"Merged accounts count: {len(merged)}")  # 3
