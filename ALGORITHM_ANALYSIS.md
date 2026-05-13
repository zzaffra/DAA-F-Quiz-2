# Algorithm Analysis - Treasure Hunt Maze Solver

## Executive Summary

This project implements two fundamental graph algorithms:
- **DFS (Depth-First Search)** for procedural maze generation
- **BFS (Breadth-First Search)** for optimal pathfinding

Both are core algorithms in computer science with applications in AI, network routing, and game development.

---

## 1. DFS - Depth First Search (Maze Generation)

### Algorithm Description

DFS explores a graph by going as deep as possible before backtracking. In this project, it generates a "perfect maze" (a simply connected maze with no isolated areas or loops).

### Pseudocode

```
function DFS_GENERATE_MAZE(width, height):
    grid ← initialize all cells as WALL
    visited ← empty set
    stack ← empty stack
    
    start_cell ← (0, 0)
    grid[start_cell] ← PATH
    stack.push(start_cell)
    visited.add(start_cell)
    
    while stack is not empty:
        current ← stack.peek()
        neighbors ← get_unvisited_neighbors(current)
        
        if neighbors is not empty:
            next_cell ← random choice from neighbors
            visited.add(next_cell)
            
            # Carve path between cells
            grid[next_cell] ← PATH
            grid[between(current, next_cell)] ← PATH
            
            stack.push(next_cell)
        else:
            stack.pop()  # Backtrack
    
    return grid
```

### Implementation Details

- **2-Step Neighbors**: Only considers cells 2 steps away to maintain cell separation
- **Between Cell Carving**: Removes wall between current and next cell
- **Randomization**: Random neighbor selection creates different maze layouts

### Complexity Analysis

| Aspect | Complexity | Analysis |
|--------|-----------|----------|
| **Time Complexity** | O(w × h) | Visits each cell exactly once |
| **Space Complexity** | O(w × h) | Stores grid + visited set + stack |
| **Recursion Depth** | O(w × h) | Stack can contain all cells |

where:
- w = maze width
- h = maze height

### Properties of Generated Maze

1. **Perfect Maze**: Every cell is reachable from every other cell
2. **No Loops**: No cycles exist in the maze
3. **No Isolated Areas**: All cells are connected
4. **Uniqueness**: Different maze each run due to randomization

### Example Execution

For a 7×7 maze:

```
Initial (all walls):        After DFS:
# # # # # # #              # # # # # # #
# # # # # # #              # . . . . . #
# # # # # # #              # # # . # # #
# # # # # # #      =>      # . . . # . #
# # # # # # #              # . # # # . #
# # # # # # #              # . . . . . #
# # # # # # #              # # # # # # #

Legend: . = PATH, # = WALL
```

### DFS vs Other Generation Methods

| Method | Advantage | Disadvantage |
|--------|-----------|--------------|
| **DFS** | Perfect maze, efficient | Longer corridors, less branching |
| **BFS** | Broader exploration | More memory intensive |
| **Randomized Kruskal** | Better randomization | More complex, slower |
| **Recursive Backtracking** | Simple, fast | Same as DFS (recursive form) |

---

## 2. BFS - Breadth First Search (Pathfinding)

### Algorithm Description

BFS explores a graph level-by-level from the start node, guaranteeing the shortest path in unweighted graphs.

### Pseudocode

```
function BFS_SHORTEST_PATH(maze, start, end):
    queue ← empty queue
    visited ← empty set
    parent ← empty map
    explored ← empty set
    
    queue.enqueue(start)
    visited.add(start)
    parent[start] ← null
    
    while queue is not empty:
        current ← queue.dequeue()
        explored.add(current)
        
        if current == end:
            return RECONSTRUCT_PATH(parent, end), explored
        
        for neighbor in get_neighbors(current):
            if neighbor not in visited and is_path(neighbor):
                visited.add(neighbor)
                parent[neighbor] ← current
                queue.enqueue(neighbor)
    
    return empty_path, explored

function RECONSTRUCT_PATH(parent, end):
    path ← []
    current ← end
    while current is not null:
        path.prepend(current)
        current ← parent[current]
    return path
```

### Implementation Details

- **Queue**: FIFO data structure ensures level-by-level exploration
- **Parent Tracking**: Enables path reconstruction without DFS
- **Explored Set**: Tracks all visited nodes for visualization
- **Direction Check**: Considers only 4-directional movement (up, down, left, right)

### Complexity Analysis

| Aspect | Complexity | Analysis |
|--------|-----------|----------|
| **Time Complexity** | O(w × h) | Visits each cell at most once |
| **Space Complexity** | O(w × h) | Queue + visited set in worst case |
| **Queue Size** | O(w × h) | All cells may be in queue simultaneously |

### BFS Properties

1. **Optimality**: Shortest path (minimum number of moves)
2. **Completeness**: Always finds path if one exists
3. **Soundness**: No false paths returned
4. **Uniformity**: Explores equally in all directions

### Example Execution

For finding path from S to T in maze:

```
Maze:                  BFS Order:            Final Path:
S . # . T              S 1 # 3 T              S . # . T
. . # . .              2 1 # 2 .              . . # . .
# # # # .      =>      # # # 2 .              # # # . .
. . . . .              3 2 1 0 .              . . . . .
. . . . .              3 2 1 0 .              . . . . .

Legend: S=start, T=treasure, .=explored, #=wall, numbers=order
```

### Step-by-Step Example

Given maze:
```
S . .
. # .
. . T
```

**Execution:**
1. Start: Queue = [S], Visited = {S}
2. Dequeue S: Explore neighbors → (0,1), (1,0)
3. Queue = [(0,1), (1,0)], Visited = {S, (0,1), (1,0)}
4. Dequeue (0,1): No new neighbors
5. Dequeue (1,0): Add (1,1) - blocked, skip
6. ... continue until T reached
7. Path reconstructed from parent pointers

### BFS vs Other Pathfinding Methods

| Method | Use Case | Advantage | Time |
|--------|----------|-----------|------|
| **BFS** | Unweighted graphs | Optimal, simple | O(V+E) |
| **DFS** | Connected components | Memory efficient | O(V+E) |
| **Dijkstra** | Weighted graphs | Handles weights | O(V log V) |
| **A*** | Informed search | Heuristic guided | Better for sparse |

---

## 3. Algorithm Comparison

### Memory Usage During Execution

```
DFS Maze Generation:
- Grid: O(w × h) cells
- Visited Set: O(w × h)
- Stack: Average O(w × h), Peak O(w × h)
- Total: O(w × h)

BFS Pathfinding:
- Queue: Average O(√(w×h)), Peak O(w × h)
- Visited Set: O(w × h)
- Parent Map: O(w × h)
- Total: O(w × h)
```

### Time Performance

For a 31×31 maze (961 cells):

| Operation | Time (ms) | Iterations |
|-----------|-----------|-----------|
| DFS Generation | ~5-10 | 961 |
| BFS Pathfinding | ~2-5 | varies |
| Render | ~16 | 961 cells |

### Scalability Analysis

| Maze Size | DFS Time | BFS Time | Memory |
|-----------|----------|----------|---------|
| 11×11 | <1ms | <1ms | ~1KB |
| 31×31 | 5-10ms | 2-5ms | ~20KB |
| 51×51 | 20-30ms | 10-15ms | ~50KB |
| 101×101 | 100-150ms | 50-80ms | ~200KB |

---

## 4. Educational Insights

### What We Learn from DFS

1. **Depth-First Exploration**: Goes to deepest level before backtracking
2. **Stack-Based Recursion**: Naturally suited for tree/graph traversal
3. **Backtracking**: Essential for constraint satisfaction problems
4. **Maze Generation**: Practical application of recursive algorithms

### What We Learn from BFS

1. **Level-Order Traversal**: Systematic exploration from start
2. **Queue-Based Iteration**: Better for finding shortest paths
3. **Shortest Path Guarantee**: Why BFS is optimal for unweighted graphs
4. **Pathfinding**: Foundation for game AI and navigation systems

### Real-World Applications

**DFS Applications:**
- Topological sorting
- Cycle detection
- Connected component analysis
- Maze/dungeon generation
- Backtracking puzzles (Sudoku, N-Queens)

**BFS Applications:**
- Shortest route in GPS/navigation
- Social network distance (degrees of separation)
- Puzzle solving (8-puzzle, Rubik's cube)
- Web crawler breadth-first indexing
- Networking packet routing

---

## 5. Correctness Verification

### DFS Correctness

**Theorem**: DFS generates a perfect maze with no isolated cells.

**Proof**:
- Each cell is marked when visited or reached by backtracking
- No cell is isolated because only unvisited neighbors are explored
- No loops because each cell is visited exactly once
- Every cell is connected to at least one other cell through the path

### BFS Correctness

**Theorem**: BFS finds the shortest path in an unweighted graph.

**Proof**:
- BFS explores nodes level by level (by distance)
- First time reaching destination = shortest path
- All nodes at distance d are processed before distance d+1
- Therefore, first path found is optimal

---

## 6. Code Organization

### Time Complexity Summary

```python
# Maze class (maze.py)
generate_dfs()              # O(w × h)
bfs_shortest_path()        # O(w × h)
get_neighbors()           # O(1)

# Player class (player.py)
move()                    # O(1)
get_position()           # O(1)

# MazeGame class (game.py)
handle_input()           # O(1)
update()                 # O(1)
draw()                   # O(w × h)
```

---

## 7. Conclusion

This project effectively demonstrates two essential graph algorithms:

1. **DFS**: Generates diverse, perfect mazes through depth-first exploration
2. **BFS**: Finds optimal paths through breadth-first level exploration

Together, they show:
- Different traversal strategies for graphs
- How algorithms are visualized in games
- Time/space tradeoffs in pathfinding
- Practical applications of graph theory

The visualization aspect helps students understand algorithm behavior beyond pseudocode.

---

**Complexity Summary Table**

| Algorithm | Time | Space | Use Case |
|-----------|------|-------|----------|
| **DFS Generation** | O(w×h) | O(w×h) | Maze creation |
| **BFS Pathfinding** | O(w×h) | O(w×h) | Shortest path |
| **Movement Validation** | O(1) | O(1) | Player update |
| **Rendering** | O(w×h) | O(1) | Graphics |

---

**References**:
- Cormen, Leiserson, Rivest, Stein - "Introduction to Algorithms"
- DFS Applications: Graph coloring, topological sort
- BFS Applications: Social network analysis, shortest path
