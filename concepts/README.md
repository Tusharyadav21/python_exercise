# Concepts — Coding Pattern Reference

> A focused, pattern-first study guide. Each file is **one concept**, not one problem.
> The idea: every coding problem is just a **combination of patterns**. Master the patterns, solve any problem.

---

## 📁 File Index

| # | File | Concept | Key Insight |
|---|------|---------|-------------|
| 01 | `01_sliding_window.py` | **Sliding Window** | Expand right, shrink left when invalid |
| 02 | `02_two_pointers.py` | **Two Pointers** | Squeeze inward from both ends; fast/slow from start |
| 03 | `03_monotonic_stack_queue.py` | **Monotonic Stack/Queue** | Push/pop to maintain increasing or decreasing order |
| 04 | `04_fast_slow_pointers.py` | **Fast & Slow Pointers** | Floyd's cycle detection; middle of list |
| 05 | `05_binary_search.py` | **Binary Search** | Eliminate half; search on answer space |
| 06 | `06_prefix_sum.py` | **Prefix Sum** | O(1) range queries; HashMap trick for count subarrays |
| 07 | `07_backtracking.py` | **Backtracking** | Choose → Explore → Unchoose |
| 08 | `08_dynamic_programming_1d.py` | **DP 1D** | Define dp[i], build bottom-up |
| 09 | `09_dynamic_programming_2d.py` | **DP 2D** | Two sequences, grid paths, knapsack |
| 10 | `10_graph_traversal.py` | **Graph BFS/DFS** | BFS = shortest path; DFS = explore/detect |
| 11 | `11_heap_priority_queue.py` | **Heap / Priority Queue** | Top-K, running median, Dijkstra |
| 12 | `12_union_find.py` | **Union-Find** | Connect components, cycle detection in O(α) |
| 13 | `13_greedy.py` | **Greedy** | Local optimal → global optimal; sort by end for intervals |
| 14 | `14_trie.py` | **Trie** | Prefix tree; wildcard DFS; XOR bit-trie |
| 15 | `15_bit_manipulation.py` | **Bit Manipulation** | XOR tricks, bitmask subsets, power-of-2 checks |
| 16 | `16_tree_patterns.py` | **Tree Patterns** | Traversals, height/diameter, path sums, BST, LCA |
| 17 | `17_intervals.py` | **Intervals** | Sort by end; sweep line; insert/merge/intersect |

---

## 🧠 Pattern Recognition Cheat Sheet

When you see these keywords in a problem, think of these patterns:

| Problem Says... | Think Pattern |
|-----------------|---------------|
| "maximum subarray", "longest substring with..." | **Sliding Window** |
| "pair sum", "palindrome", "sorted array" | **Two Pointers** |
| "next greater element", "histogram", "water" | **Monotonic Stack** |
| "cycle in linked list", "middle node", "fast/slow" | **Fast & Slow Pointers** |
| "sorted array + O(log n)", "minimum X to achieve Y" | **Binary Search** |
| "range sum query", "count subarrays with sum k" | **Prefix Sum** |
| "all combinations", "all permutations", "all subsets" | **Backtracking** |
| "how many ways", "min cost", "is it possible" | **DP** |
| "shortest path", "connected components", "islands" | **Graph BFS/DFS** |
| "top K", "kth largest", "running median" | **Heap** |
| "connected?", "merge groups", "cycle undirected" | **Union-Find** |
| "interval scheduling", "max non-overlapping" | **Greedy** |
| "prefix search", "autocomplete", "word dictionary" | **Trie** |
| "unique element", "XOR", "missing number" | **Bit Manipulation** |
| "any path sum", "LCA", "validate BST" | **Tree Patterns** |
| "merge intervals", "meeting rooms", "free time" | **Intervals** |

---

## 🔗 Pattern Combinations (Hard Problems)

Most "hard" problems are just **two patterns combined**:

| Problem | Patterns |
|---------|----------|
| Sliding Window Max (LC #239) | Sliding Window + Monotonic Queue |
| Word Search II (LC #212) | Trie + Backtracking |
| LRU Cache (LC #146) | HashMap + Doubly Linked List |
| Serialize/Deserialize Tree (LC #297) | Tree Traversal + String Parsing |
| Trapping Rainwater (LC #42) | Two Pointers OR Monotonic Stack OR Prefix Sum |
| Alien Dictionary (LC #269) | Topological Sort + Graph BFS |
| Median from Stream (LC #295) | Two Heaps |
| Max Sliding Window (LC #239) | Monotonic Deque |
| Regular Expression Match (LC #10) | DP 2D |
| Number of Islands II (LC #305) | Union-Find + Grid |

---

## 🏃 How to Use This Folder

1. **Open a concept file** — read the header box to understand WHEN and WHY.
2. **Study the PATTERN comments** — they explain the core idea with ASCII diagrams.
3. **Trace through the examples** — run with `python concepts/01_sliding_window.py`.
4. **Try to write from memory** — close the file, implement the template yourself.
5. **Recognize in new problems** — when you see a problem, ask "which pattern does this use?"

---

## ▶️ Run All Tests

```bash
# Run a single concept
python concepts/01_sliding_window.py

# Run all concepts
for f in concepts/*.py; do echo "=== $f ==="; python "$f"; done
```

---

## 📊 Complexity Reference

| Pattern | Time | Space |
|---------|------|-------|
| Sliding Window | O(n) | O(1) or O(k) |
| Two Pointers | O(n) or O(n log n) with sort | O(1) |
| Monotonic Stack | O(n) amortized | O(n) |
| Binary Search | O(log n) | O(1) |
| Prefix Sum build | O(n) | O(n) |
| Prefix Sum query | O(1) | — |
| Backtracking | O(2^n) or O(n!) | O(n) stack |
| DP 1D | O(n) | O(n) or O(1) |
| DP 2D | O(m×n) | O(m×n) or O(n) |
| BFS/DFS | O(V+E) | O(V) |
| Heap operations | O(log n) | O(n) |
| Union-Find | O(α(n)) ≈ O(1) | O(n) |
| Trie insert/search | O(L) | O(L×alphabet) |
