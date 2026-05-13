# Treasure Hunt Maze Solver

A 2D maze game that implements **Depth-First Search (DFS)** for maze generation and **Breadth-First Search (BFS)** for pathfinding.

## 🎮 Game Overview

Players navigate through a procedurally generated maze to find a treasure. The game demonstrates two fundamental graph algorithms:

1. **DFS (Depth-First Search)**: Generates a perfect maze with no loops or isolated areas
2. **BFS (Breadth-First Search)**: Finds the shortest path from player to treasure

## 📋 Project Structure

```
treasure_hunt_maze_solver/
├── main.py                 # Entry point
├── game.py                 # Game logic and Pygame visualization
├── maze.py                 # Maze generation (DFS) and solving (BFS)
├── player.py               # Player class
├── requirements.txt        # Project dependencies
└── README.md              # This file
```

## 🚀 How to Run

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. Navigate to the project directory:
```bash
cd "c:\Users\lenovo\OneDrive\Documents\DAA\Quiz 2\shortest_path_finder"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the game:
```bash
python main.py
```

## 🎮 Game Controls

| Key | Action |
|-----|--------|
| **Arrow Keys** | Move player around the maze |
| **SPACE** | Solve maze (shows BFS pathfinding) |
| **R** | Reset and generate new maze |
| **Close Window** | Exit game |

## 🔧 Game Features

### Visual Elements
- **Dark Gray Walls**: Impassable barriers
- **Light Gray Paths**: Walkable corridors
- **Blue Square**: Player character
- **Gold Circle**: Treasure/Exit point
- **Orange Circles**: Nodes explored by BFS
- **Red Squares**: Shortest path calculated by BFS

### Gameplay
- Navigate using arrow keys
- Reach the treasure to win the game
- Step counter displays your progress
- Press SPACE to see the optimal solution
- Different maze generated each game (R key)

## 🧠 Algorithm Implementation

### DFS - Maze Generation

The Depth-First Search algorithm is used to generate a perfect maze:

```
Algorithm: DFS Maze Generation
1. Start at top-left cell (0, 0)
2. Mark current cell as path
3. While stack is not empty:
   a. Get all unvisited neighbors (2 cells away)
   b. If unvisited neighbors exist:
      - Choose random unvisited neighbor
      - Carve path between current and next cell
      - Push next cell onto stack
   c. Otherwise:
      - Backtrack (pop from stack)
4. Result: Perfect maze with no loops or isolated areas
```

**Properties:**
- Every cell is reachable from every other cell
- No loops (can't revisit same path)
- No isolated areas
- Time Complexity: O(width × height)
- Space Complexity: O(width × height) for maze storage

### BFS - Shortest Path Finding

Breadth-First Search finds the shortest path from player to treasure:

```
Algorithm: BFS Shortest Path
1. Initialize queue with player's current position
2. Mark player position as visited
3. While queue is not empty:
   a. Dequeue current position
   b. If current position is treasure:
      - Reconstruct path using parent pointers
      - Return path and explored nodes
   c. For each neighbor (up, down, left, right):
      - If neighbor is valid path and not visited:
        - Mark as visited
        - Add to queue
        - Store parent for path reconstruction
4. Result: Shortest path from player to treasure
```

**Properties:**
- Guarantees shortest path in unweighted graph
- Explores level by level from start point
- Time Complexity: O(width × height)
- Space Complexity: O(width × height) for queue and visited set

## 📊 Visualization Details

### Maze Generation Process
- Uses 2-step movements to create separate cells
- Carves walls between adjacent cells
- Prevents isolated paths through DFS backtracking

### BFS Visualization
- **Orange circles**: Show all nodes explored during search
- **Red squares**: Show the final shortest path
- Animated exploration demonstrates BFS's level-by-level traversal

## 🎓 Educational Value

This project demonstrates:

1. **Graph Representation**: Maze as a grid graph with nodes and edges
2. **DFS Applications**: Perfect maze generation without cycles
3. **BFS Applications**: Finding shortest paths in unweighted graphs
4. **Algorithm Visualization**: Visual feedback of algorithm execution
5. **Game Development**: Basic game loop, input handling, and graphics

## 🔍 Code Quality

- **Modular Design**: Separate classes for maze, player, and game logic
- **Type Hints**: Clear function signatures with type annotations
- **Documentation**: Docstrings for all classes and methods
- **Comments**: Algorithm explanations in code

## 💡 How the Algorithms Work Together

1. **Maze Creation**: DFS generates connected pathways without loops
2. **Game Setup**: Player placed at start, treasure at random valid location
3. **Player Interaction**: Manual movement through maze
4. **Solution Finding**: BFS triggered by SPACE key
5. **Visualization**: Explored nodes and shortest path displayed

## 🎯 Complexity Analysis

| Operation | Time | Space |
|-----------|------|-------|
| Maze Generation (DFS) | O(w×h) | O(w×h) |
| BFS Search | O(w×h) | O(w×h) |
| Move Validation | O(1) | O(1) |

where w = width, h = height

## 📝 Example Game Flow

```
1. Game starts with randomly generated 31×31 maze
2. Player (blue square) at top-left
3. Treasure (gold circle) at random location
4. Player presses arrow keys to navigate
5. When stuck, press SPACE to see solution
6. BFS highlights explored area (orange) and path (red)
7. Follow red path or find own way to treasure
8. Reach treasure to win
9. Press R for new maze
```

## 🚀 Potential Enhancements

- Add timer for speed challenges
- Multiple difficulty levels (different maze sizes)
- Animated BFS visualization
- Sound effects and music
- Hint system
- Maze save/load functionality
- A* algorithm variant
- Multiple treasures
- Enemy AI using graph traversal

## 📚 Learning Resources

- **DFS**: Used for connected component analysis and cycle detection
- **BFS**: Used for shortest path in unweighted graphs and level-order traversal
- **Graph Algorithms**: Foundation for game AI, navigation systems, and network analysis

## ✅ Requirements Checklist

- ✅ DFS for maze generation
- ✅ BFS for shortest path finding
- ✅ Interactive GUI with Pygame
- ✅ Player movement controls
- ✅ Treasure/exit system
- ✅ Visual path highlighting
- ✅ Algorithm demonstrations
- ✅ Complete documentation

## 👨‍💻 Developer Notes

### Key Classes

**Maze Class** (`maze.py`)
- Manages grid representation
- `generate_dfs()`: Creates maze using DFS
- `bfs_shortest_path()`: Finds path using BFS
- `get_valid_moves()`: Returns legal moves

**Player Class** (`player.py`)
- Tracks player position and movement
- Validates moves against maze structure

**MazeGame Class** (`game.py`)
- Main game loop and state management
- Pygame rendering and input handling
- UI and visualization

---

**Created for: Design and Analysis of Algorithms Quiz 2 Project**  
**Project Type: Educational Game with Graph Algorithm Implementation**
