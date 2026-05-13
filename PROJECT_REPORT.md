# Treasure Hunt Maze Solver
## QUIZ 2 Project Report

---

# Student Information

| Name | Contribution |
|------|------|
| NADYA ZAFIRA | 100.00% |

### Contribution Details
• NADYA ZAFIRA—100.00%: Designed the user interface, implemented DFS maze generation, implemented BFS shortest path visualization, developed gameplay mechanics, integrated difficulty levels and animated visualization features, performed testing and evaluation, and wrote the final report.

---

# 1. Introduction

## Project Overview
Treasure Hunt Maze Solver is a 2D maze-based game developed using Python and Pygame. The game challenges players to navigate through a randomly generated maze to reach the finish line while utilizing graph traversal algorithms such as Depth First Search (DFS) and Breadth First Search (BFS).

The project was developed as an implementation of graph algorithms learned during the course. DFS is used to generate connected mazes, while BFS is used to visualize and calculate the shortest path from the player's current position to the destination.

The game also includes several interactive features such as:
- Animated BFS visualization
- Four difficulty levels (Easy, Medium, Hard, Expert)
- Finish line system
- Restart system
- Professional cover/start screen
- Congratulations popup

---

# 2. Design 

## 2.1 System Design

The application is designed as a maze-solving game where:
- each maze cell represents a node,
- connections between cells represent graph edges.

The game flow consists of:

```text
Cover Screen → Difficulty Selection (CLI) → Gameplay → BFS Visualization → Finish Screen
```

### Screenshots

- **Cover Screen** 
  ![Cover Screen](image.png)

- **Difficulty Selection (CLI)** 
  ![CLI](image-1.png)

- **Gameplay Visualization (All Levels)**
  - Easy Level
    ![Easy Level](image-2.png)
  - Medium Level
    ![Medium Level](image-3.png)
  - Hard Level
    ![Hard Level](image-4.png)
  - Expert Level
    ![Expert Level](image-5.png)

- **Finish Screen (Win Popup)**
  ![Won Screen](image-6.png)

---

## 2.2 User Interface Design

The interface was designed to be simple, interactive, and visually clear.

### Main Components
- Professional cover screen with game title and dark blue background (#1B4079)
- Maze board with walls and paths
- Player pawn (blue square)
- Finish line (green circle with gold star)
- BFS path visualization (green path with border)
- Explored nodes visualization (blue circles)
- Animation frontier visualization (blue rectangles during animation)
- Difficulty information display
- Popup notification on completion

### Color Design
The project uses a professional color scheme:
- **Cover Background**: Dark blue (#1B4079)
- **Maze**: Dark gray walls on light gray paths
- **Player**: Blue square
- **Explored Nodes**: Blue circles
- **Shortest Path**: Bright green rectangles with green border (highly visible)
- **Treasure/Finish**: Green circle with gold star pattern
- **Text**: White for titles, light gray for descriptions
- **Start Instruction**: Green text

---

## 2.3 Algorithm Design

### DFS Algorithm
DFS is used for:
- Random maze generation using recursive backtracking,
- Creating connected pathways between cells,
- Ensuring there are no isolated sections or unreachable areas,
- Guaranteeing a unique solution path to every maze.

### BFS Algorithm
BFS is used for:
- Shortest path finding in the unweighted maze graph,
- Node traversal visualization showing exploration layers,
- Educational demonstration of graph searching,
- Guaranteed optimal pathfinding due to breadth-first exploration.

Because BFS explores nodes level-by-level, it guarantees the shortest path in an unweighted graph like this maze.

---

# 3. Implementation 

## 3.1 Programming Language and Tools

### Technologies Used
- **Python 3.13.7**
- **Pygame-CE 2.5.7** (Community Edition with pre-built wheels)
- **NumPy 1.24.3**

### Development Environment
- Visual Studio Code
- Windows Operating System
- Python Virtual Environment

---

## 3.2 Maze Generation Implementation

The maze generation system was implemented using Recursive DFS (Depth-First Search).

### Process
1. Start from one maze cell
2. Visit neighboring cells recursively by marking as visited
3. Remove walls between connected cells
4. Continue recursive exploration until all cells are visited
5. Backtrack when reaching dead ends
6. Result is a perfect maze with exactly one path between any two cells

### Result
The generated maze:
- Always has valid pathways from start to finish,
- Is randomly generated with unique layouts each session,
- Contains no isolated sections or unreachable areas,
- Provides challenging yet solvable gameplay.

---

## 3.3 BFS Shortest Path Solver

The BFS algorithm was implemented using a queue data structure for level-order traversal.

### BFS Workflow
1. Start from player position
2. Initialize queue with starting node
3. Explore neighboring nodes level-by-level using queue
4. Store visited nodes in explored set
5. Track parent pointers for path reconstruction
6. Stop when reaching finish line
7. Reconstruct shortest path by following parent pointers

### Visualization
The BFS traversal is animated step-by-step:
- **Frontier nodes** appear as blue rectangles during animation (current exploration layer),
- **Explored nodes** appear as blue circles (previously visited cells),
- **Shortest path** becomes bright green rectangles with green border (final solution),
- Traversal behavior becomes easier to understand visually,
- Animation progresses every 5 frames at 60 FPS (approximately 12 FPS animation speed).

---

## 3.4 Difficulty Levels

Four difficulty levels were implemented:

| Level | Maze Size | Cell Size | Complexity |
|-------|-----------|-----------|-----------|
| **Easy** | 15×15 | 40px | Low |
| **Medium** | 21×21 | 30px | Medium |
| **Hard** | 31×31 | 25px | High |
| **Expert** | 41×41 | 18px | Very High |

As the difficulty increases:
- Maze size becomes exponentially larger (more nodes to explore),
- Cell size becomes smaller (requires more precision),
- BFS traversal explores significantly more nodes,
- Player movement becomes more challenging,
- Overall gameplay complexity increases substantially.

---

## 3.5 Gameplay Features

### Implemented Features
- **Player Movement**: Arrow keys and WASD support for 4-directional movement
- **Finish Line Detection**: Automatic win state when player reaches treasure
- **BFS Solver**: Press SPACE to solve maze with BFS visualization
- **Animation Toggle**: Press A to toggle BFS animation on/off
- **Restart System**: Press R to regenerate maze and restart game
- **Professional Cover Screen**: Dark blue background with game title and instructions
- **Congratulations Popup**: Modal notification on completion with step count and options
- **Animated BFS Solving**: Step-by-step visualization of BFS exploration
- **Difficulty Selection**: CLI-based difficulty menu at startup

---

## 3.6 Game States

The game uses three core states:

```
COVER   → Initial state showing professional welcome screen
         → Transitions to PLAYING on SPACE/ENTER key
         
PLAYING → Main gameplay state with player control
         → Player moves through maze using arrow keys/WASD
         → Press SPACE to activate BFS solver (animation shows exploration)
         → Transitions to COVER on R key (restart)
         → Win condition triggered when player reaches treasure
         
WON     → Implicit state; PLAYING state with won=True
         → Displays congratulations popup
         → Press R to return to COVER and restart
         → Press Q to quit game
```

This simplified state machine improves code clarity and maintainability:
- Difficulty selection happens in CLI before game initialization (not a game state)
- Animation happens within PLAYING state without separate state
- Win state is managed via boolean flag rather than separate state

---

# 4. Evaluation 

## 4.1 Functional Testing

The application was tested to ensure:
- ✓ DFS generates valid, connected mazes
- ✓ BFS finds shortest path correctly
- ✓ Player movement works in all valid directions
- ✓ Restart system properly regenerates maze
- ✓ UI elements display consistently across all difficulty levels
- ✓ Animation shows progressive BFS exploration
- ✓ Win detection triggers at correct position
- ✓ Cover screen transitions smoothly to gameplay

### Testing Result
All main features operated successfully. No blocking issues or critical bugs found.

---

## 4.2 Algorithm Evaluation

### DFS Evaluation
DFS successfully:
- Generates randomized mazes with unique layouts,
- Creates fully connected pathways accessible from any point,
- Ensures every maze has exactly one solution path,
- Completes generation in O(width × height) time.

### BFS Evaluation
BFS successfully:
- Explores nodes systematically in breadth-first order,
- Guarantees shortest path results in unweighted graphs,
- Visualizes traversal clearly with layer-by-layer exploration,
- Stores explored nodes and frontier for visual demonstration.

The animation significantly improves educational understanding of BFS traversal behavior by showing:
- Which nodes are in current frontier
- Which nodes have been explored
- How layers expand outward from starting position
- Final shortest path highlighted in green

---

## 4.3 Performance Evaluation

### Easy Mode (15×15)
- Very fast maze generation (< 0.1s)
- Instant BFS solution
- Smooth player movement
- Minimal computational load

### Medium Mode (21×21)
- Fast maze generation (< 0.2s)
- Quick BFS animation (visible but not lengthy)
- Balanced gameplay and performance
- Recommended for most users

### Hard Mode (31×31)
- Reasonable maze generation (< 0.5s)
- Noticeable BFS animation showing exploration
- Good visual demonstration of algorithm behavior
- Still maintains smooth performance

### Expert Mode (41×41)
- Longer maze generation (1-2s)
- Extended BFS animation showing extensive exploration
- Highest complexity visualization
- Performance remains stable with no lag or stuttering

Despite larger maze sizes, the game remains stable and playable across all difficulty levels.

---

## 4.4 User Experience Evaluation

The project provides:
- **Interactive Gameplay**: Engaging maze navigation and solving
- **Clear Controls**: Intuitive keyboard-based movement
- **Visual Algorithm Demonstration**: Animated BFS clearly shows how pathfinding works
- **Professional Presentation**: Dark blue cover screen with clean typography
- **Progressive Difficulty**: Four levels support both beginners and advanced users
- **Educational Value**: Perfect for learning graph algorithms in practice
- **Polish and Polish**: Finish line animations, popups, and smooth transitions enhance presentation quality

The cover screen and animated visualization significantly improve overall presentation quality and suitability for academic demonstration and presentations.

---

# 5. Technical Implementation Details

## 5.1 Architecture

The game uses a modular object-oriented architecture:

- **maze.py**: Contains `Maze` class with DFS generation and BFS solving
- **player.py**: Contains `Player` class for position tracking and movement
- **game.py**: Contains `MazeGame` class coordinating rendering and game logic
- **main.py**: Entry point with difficulty selection menu

This separation of concerns makes the code maintainable, testable, and extensible.

## 5.2 Key Optimizations

- **Good Start Position Finding**: Algorithm ensures player always has multiple movement options
- **Efficient Path Rendering**: Only draws visible path elements, not entire grid
- **Animation Frame Skipping**: Animation progresses every 5 frames for smooth 12 FPS visualization
- **Valid Position Caching**: Pre-computed set of valid positions for O(1) movement validation

---

# 6. Conclusion 

Treasure Hunt Maze Solver successfully implements graph traversal algorithms in an interactive, visually engaging game environment.

**Key Achievements:**
- DFS effectively generates random yet fully connected mazes
- BFS successfully calculates and visualizes the shortest path
- Four difficulty levels accommodate various skill levels
- Professional cover screen and animated visualization enhance presentation
- Comprehensive game features (restart, animation toggle, popup notifications)
- Clean, modular code architecture supporting future extensions

The project demonstrates practical implementation of graph algorithms while maintaining an engaging and visually understandable gameplay system suitable for educational purposes and academic presentation.

---

# References

1. Python Documentation — https://www.python.org/
2. Pygame Documentation — https://www.pygame.org/docs/
3. Course Materials on Graph Traversal Algorithms
4. Breadth First Search (BFS) and Depth First Search (DFS) Concepts
5. Pygame-CE Community Edition — https://github.com/pygame-community/pygame-ce

