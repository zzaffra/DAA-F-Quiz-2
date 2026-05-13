"""
Treasure Hunt Maze Solver - Main Entry Point
Implements DFS for maze generation and BFS for pathfinding
With difficulty levels and animated BFS visualization
"""
from game import MazeGame


def show_difficulty_menu():
    """Display difficulty selection menu"""
    print("\n" + "="*50)
    print("TREASURE HUNT MAZE SOLVER")
    print("="*50)
    print("\nSelect Difficulty Level:\n")
    print("1. Easy      (15x15 maze, larger cells)")
    print("2. Medium    (21x21 maze, medium cells)")
    print("3. Hard      (31x31 maze, smaller cells)")
    print("4. Expert    (41x41 maze, tiny cells)")
    print("\nDefault: Medium (2)")
    print("="*50)
    
    while True:
        try:
            choice = input("\nEnter your choice (1-4) or press Enter for Medium: ").strip()
            if choice == "":
                return 2
            choice = int(choice)
            if 1 <= choice <= 4:
                return choice
            else:
                print("Invalid choice. Please enter 1-4.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_difficulty_params(difficulty):
    """Get maze dimensions and cell size based on difficulty"""
    params = {
        1: {"width": 15, "height": 15, "cell_size": 40, "name": "Easy"},
        2: {"width": 21, "height": 21, "cell_size": 30, "name": "Medium"},
        3: {"width": 31, "height": 31, "cell_size": 25, "name": "Hard"},
        4: {"width": 41, "height": 41, "cell_size": 18, "name": "Expert"},
    }
    return params.get(difficulty, params[2])


def main():
    """Entry point for the game"""
    # Show menu and get difficulty
    difficulty = show_difficulty_menu()
    params = get_difficulty_params(difficulty)
    
    print(f"\nStarting game on {params['name']} difficulty...")
    print("Controls:")
    print("  - Arrow Keys or WASD: Move")
    print("  - SPACE: Solve with BFS")
    print("  - A: Toggle Animation")
    print("  - R: Restart")
    print("  - Q: Quit")
    print("\nGood luck!\n")
    
    # Start game
    game = MazeGame(
        maze_width=params["width"],
        maze_height=params["height"],
        cell_size=params["cell_size"]
    )
    game.run()


if __name__ == "__main__":
    main()
