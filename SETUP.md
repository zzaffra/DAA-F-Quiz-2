# Setup and Installation Guide

## Prerequisites

- **Python**: Version 3.7 or higher
- **pip**: Python package manager (comes with Python)
- **OS**: Windows, macOS, or Linux

## Installation Steps

### Step 1: Verify Python Installation

Open a terminal/command prompt and verify Python is installed:

```bash
python --version
```

You should see output like: `Python 3.9.0` or higher

### Step 2: Navigate to Project Directory

```bash
cd "c:\Users\lenovo\OneDrive\Documents\DAA\Quiz 2\shortest_path_finder"
```

### Step 3: Install Dependencies

Install required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

This will install:
- **pygame** (graphics library)
- **numpy** (numerical computing, optional enhancement)

### Step 4: Run the Game

```bash
python main.py
```

The game window should open with a playable maze!

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'pygame'`

**Solution**:
```bash
pip install pygame --upgrade
```

### Issue: Game runs slowly

**Solution**:
- Reduce maze size in `game.py`:
  ```python
  game = MazeGame(maze_width=21, maze_height=21, cell_size=30)
  ```
- Try changing the cell_size parameter

### Issue: Window won't open on macOS

**Solution**:
```bash
python -m pygame.examples.aliens  # Test pygame first
```

### Issue: "pygame.error: No suitable video mode found"

**Solution**:
- Update pygame:
  ```bash
  pip install pygame --upgrade
  ```
- Ensure your monitor resolution is sufficient

## File Structure

```
shortest_path_finder/
├── main.py                      # Entry point
├── game.py                      # Main game logic (650+ lines)
├── maze.py                      # Maze algorithms (150+ lines)
├── player.py                    # Player class (60+ lines)
├── requirements.txt             # Dependencies
├── README.md                    # Game documentation
├── ALGORITHM_ANALYSIS.md        # Detailed algorithm analysis
└── SETUP.md                     # This file
```

## Running from IDE

### VS Code

1. Install Python extension
2. Open project folder
3. Right-click `main.py` → "Run Python File in Terminal"

### PyCharm

1. Open project folder
2. Right-click `main.py` → "Run"

### Jupyter Notebook

1. Install jupyter:
   ```bash
   pip install jupyter
   ```
2. In terminal:
   ```bash
   jupyter notebook
   ```
3. Create new notebook and run:
   ```python
   import sys
   sys.path.insert(0, r'c:\Users\lenovo\OneDrive\Documents\DAA\Quiz 2\shortest_path_finder')
   from game import main
   main()
   ```

## Customization

### Change Maze Size

Edit `game.py` in the `main()` function:

```python
# Default: 31×31 cells
game = MazeGame(
    maze_width=25,      # Change width
    maze_height=25,     # Change height
    cell_size=30        # Change cell size in pixels
)
```

### Adjust Colors

Edit color constants in `game.py` MazeGame class:

```python
COLOR_WALL = (50, 50, 50)           # Maze walls
COLOR_PATH = (200, 200, 200)        # Walkable paths
COLOR_PLAYER = (0, 0, 255)          # Blue player
COLOR_TREASURE = (255, 215, 0)      # Gold treasure
COLOR_SHORTEST_PATH = (255, 100, 100)  # Red path
```

### Change Game Speed

Edit FPS (frames per second) in `game.py`:

```python
fps = 60  # Increase for faster game, decrease for slower
```

## Performance Tips

1. **Smaller maze for slower computers**: 21×21 instead of 31×31
2. **Increase cell size for better visibility**: 40-50 pixels
3. **Lower FPS if lagging**: Change `fps = 30` to `fps = 30`

## Verification Checklist

After setup, verify:

- [ ] Python 3.7+ installed
- [ ] pygame installed (`pip list` shows pygame)
- [ ] Can run `python main.py` without errors
- [ ] Game window opens
- [ ] Can move with arrow keys
- [ ] SPACE key shows solution path
- [ ] R key generates new maze
- [ ] Can reach treasure to win

## Running Tests (Optional)

You can create a simple test to verify maze generation:

```python
# test_maze.py
from maze import Maze

maze = Maze(11, 11)
maze.generate_dfs()

# Check maze is valid
print(f"Maze size: {maze.width}x{maze.height}")
print(f"Cells visited: {len(maze.visited)}")
print("Maze generated successfully!")
```

Run with:
```bash
python test_maze.py
```

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **RAM** | 256 MB | 512 MB |
| **Disk** | 50 MB | 100 MB |
| **Display** | 800×600 | 1920×1080 |
| **Python** | 3.7 | 3.9+ |

## Uninstallation

To remove the project:

```bash
# Uninstall pygame (optional)
pip uninstall pygame

# Delete project folder
rmdir /s "c:\Users\lenovo\OneDrive\Documents\DAA\Quiz 2\shortest_path_finder"
```

## Additional Resources

- **Pygame Documentation**: https://www.pygame.org/docs/
- **Python Graph Algorithms**: https://docs.python.org/3/
- **Algorithm Visualization**: https://visualgo.net/en

## Support

If you encounter issues:

1. Check Python version: `python --version`
2. Reinstall pygame: `pip install pygame --upgrade`
3. Check available screen space: `pygame.display.Info()`
4. Review error messages carefully

## Next Steps

After setup:
1. Play the game to understand mechanics
2. Read `README.md` for game documentation
3. Study `ALGORITHM_ANALYSIS.md` for algorithm details
4. Review source code comments for implementation details
