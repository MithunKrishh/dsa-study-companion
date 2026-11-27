# Trees, Graphs and Dynamic Programming

## 1. Trees

A tree is a hierarchical, non-linear data structure made of nodes connected by edges. In a rooted tree, one node is designated as the root.

Important terminology:
- Root: the topmost node.
- Parent: a node that has one or more child nodes.
- Child: a node directly below another node.
- Sibling: nodes with the same parent.
- Leaf: a node with no children.
- Ancestor: a node on the path from the root to another node.
- Descendant: a node below another node.
- Depth: number of edges from the root to a node.
- Height: number of edges on the longest downward path from a node to a leaf.

A tree with n nodes has n - 1 edges when it is connected and acyclic.

## 2. Binary Trees

A binary tree is a tree in which each node has at most two children, commonly called the left child and right child.

Common forms:
- Full binary tree: every node has either zero or two children.
- Complete binary tree: every level is full except possibly the last, and the last level is filled from left to right.
- Perfect binary tree: every internal node has two children and all leaves are at the same depth.
- Balanced binary tree: height is kept within a bound that supports efficient operations.

A binary search tree (BST) follows an ordering rule: values in the left subtree are smaller than the node's value, and values in the right subtree are larger, assuming distinct keys and that convention. Search, insertion, and deletion take O(h), where h is the tree height. In a balanced BST, h is O(log n); in a skewed BST, h can be O(n).

## 3. Tree Traversals

Traversal means visiting every node in a defined order.

- Preorder: Root, Left, Right.
- Inorder: Left, Root, Right.
- Postorder: Left, Right, Root.
- Level order: visit nodes level by level, commonly using a queue.

For a BST with the usual ordering rule, inorder traversal visits keys in sorted order.

Depth-first traversals (preorder, inorder, postorder) are naturally expressed recursively or with a stack. Level-order traversal uses a queue and is a form of breadth-first search.

Visiting all nodes takes O(n) time. The auxiliary space depends on the tree height or width and the implementation.

## 4. Heaps and Priority Queues

A binary heap is a complete binary tree that satisfies a heap-order property.

- Min-heap: each parent is less than or equal to its children.
- Max-heap: each parent is greater than or equal to its children.

A heap can be stored compactly in an array. In a zero-indexed array, the children of index i are commonly at `2i + 1` and `2i + 2`, and the parent is at `(i - 1) // 2` for i greater than zero.

A priority queue removes the element with the highest priority rather than necessarily the earliest inserted element. A binary heap supports peek in O(1), and insertion and removal in O(log n).

## 5. Graphs

A graph consists of vertices (nodes) and edges (connections). Graphs model networks, routes, dependencies, and relationships.

Types include:
- Undirected graph: edges have no direction.
- Directed graph: edges have a direction.
- Weighted graph: edges carry weights or costs.
- Unweighted graph: edges have no explicit weights.
- Cyclic graph: contains a cycle.
- Acyclic graph: contains no cycle.
- Connected undirected graph: every pair of vertices has a path between them.

Common graph representations:
- Adjacency list: each vertex stores its neighbors. It is usually space-efficient for sparse graphs.
- Adjacency matrix: a V by V matrix indicates whether edges exist. It offers O(1) edge lookup but uses O(V²) space.

For an adjacency-list representation, storage is O(V + E), where V is the number of vertices and E is the number of edges.

## 6. Breadth-First Search (BFS)

BFS explores a graph level by level from a starting vertex. It uses a queue.

Basic steps:
1. Mark the starting vertex visited and enqueue it.
2. While the queue is not empty, dequeue a vertex.
3. Visit each unvisited neighbor, mark it visited, and enqueue it.
4. Continue until the queue is empty or the target is found.

With an adjacency list, BFS takes O(V + E) time. In an unweighted graph, BFS finds a path with the minimum number of edges from the start vertex to reachable vertices.

BFS is useful for shortest paths in unweighted graphs, level-order traversal, and finding connected components.

## 7. Depth-First Search (DFS)

DFS explores as far as possible along one path before backtracking. It can be implemented recursively or with an explicit stack.

Basic steps:
1. Mark the starting vertex visited.
2. Visit an unvisited neighbor.
3. Continue deeper until no unvisited neighbor remains.
4. Backtrack and explore other neighbors.

With an adjacency list, DFS takes O(V + E) time. DFS is useful for connected-component discovery, cycle detection, topological sorting in directed acyclic graphs, and exploring paths.

BFS and DFS both visit vertices and edges in O(V + E) time with adjacency lists, but their exploration order and supporting data structures differ.

## 8. Shortest Paths

The shortest-path problem asks for a path with minimum total edge weight between vertices.

- BFS finds shortest paths by edge count in unweighted graphs.
- Dijkstra's algorithm finds shortest paths from a source when edge weights are non-negative.
- Bellman-Ford can handle negative edge weights and can detect a reachable negative-weight cycle.
- Floyd-Warshall computes all-pairs shortest paths and uses dynamic programming.

Do not use Dijkstra's algorithm when negative edge weights are present; its standard correctness assumptions require non-negative weights.

## 9. Topological Sorting

A topological ordering of a directed graph places each vertex before all vertices it points to. It exists only for a directed acyclic graph (DAG).

Kahn's algorithm repeatedly removes vertices with indegree zero. A DFS-based method uses finishing order. Topological sorting is useful for course prerequisites, build systems, and task dependencies.

## 10. Dynamic Programming (DP)

Dynamic programming solves problems by combining answers to overlapping subproblems. It is useful when a problem has:
- Overlapping subproblems: the same smaller problems appear repeatedly.
- Optimal substructure: an optimal solution can be built from optimal solutions to subproblems.

Two common approaches:
- Memoization: top-down recursion with a cache of previously computed results.
- Tabulation: bottom-up filling of a table from smaller states to larger states.

A practical DP design process:
1. Define the state: what does each subproblem represent?
2. Write the transition: how is a state computed from smaller states?
3. Identify base cases.
4. Choose an evaluation order.
5. Determine the final answer and analyse time and space.

## 11. Fibonacci as a DP Example

The Fibonacci sequence is defined by `F(0) = 0`, `F(1) = 1`, and `F(n) = F(n - 1) + F(n - 2)` for n at least 2.

A naive recursive implementation repeats work and takes exponential time. Memoization stores previously computed values, reducing the time to O(n) with O(n) storage. A bottom-up implementation also takes O(n) time and can use O(1) extra space if only the two previous values are retained.

## 12. 0/1 Knapsack

In the 0/1 knapsack problem, each item has a weight and value, and each item can be selected at most once. The goal is to maximize total value without exceeding a weight capacity.

A common DP state is `dp[i][w]`: the maximum value obtainable using the first i items with capacity w.

For an item with weight `weight[i]` and value `value[i]`:
- If the item is too heavy, carry forward the previous best value.
- Otherwise, choose the maximum of excluding the item or including it plus the best value for the remaining capacity.

The standard table solution takes O(nW) time and O(nW) space, where n is the number of items and W is the capacity. A one-dimensional optimization can reduce space to O(W); capacities must be iterated downward so that an item is not reused.

## 13. Common Graph and DP Distinctions

- BFS uses a queue; DFS uses recursion or a stack.
- BFS gives shortest paths by number of edges in unweighted graphs.
- Dijkstra handles non-negative weighted edges.
- A DAG has no directed cycles and can be topologically sorted.
- DP stores subproblem answers to avoid repeated computation.
- Greedy algorithms make locally preferred choices; DP considers a structured set of subproblems. A greedy strategy is not automatically correct for every optimization problem.

## 14. Choosing an Approach

Use a tree when data is naturally hierarchical. Use a graph when entities can have general relationships. Use BFS when exploring by distance in an unweighted graph. Use DFS when exploring paths, components, or cycle structure. Consider dynamic programming when subproblems overlap and optimal substructure is present.

Always state assumptions: graph directedness, edge weights, connectivity, whether keys are distinct, and whether a tree is balanced. These details can change which algorithm is correct.
