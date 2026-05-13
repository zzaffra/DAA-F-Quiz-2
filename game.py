"""
Main Game Logic and Pygame Visualization
Treasure Hunt Maze Solver with DFS generation and BFS solving
"""
import pygame
import random
from maze import Maze
from player import Player


class MazeGame:
    """Main game class handling visualization and game logic"""
    
    # Color definitions (RGB)
    COLOR_WALL = (50, 50, 50)
    COLOR_PATH = (200, 200, 200)
    COLOR_PLAYER = (0, 0, 255)  # Blue
    COLOR_TREASURE = (255, 215, 0)  # Gold
    COLOR_FINISH = (0, 200, 0)  # Green for finish line
    COLOR_SHORTEST_PATH = (0, 255, 0)  # Green
    COLOR_EXPLORED = (100, 150, 255)  # Blue
    COLOR_TEXT = (255, 255, 255)
    COLOR_BACKGROUND = (30, 30, 30)
    COLOR_POPUP_BG = (20, 20, 20)  # Dark background for popup
    COLOR_POPUP_BORDER = (0, 200, 0)  # Green border for popup
    
    # Cover screen background
    COLOR_COVER_BG = (27, 64, 121)  # #1B4079 - Dark blue
    
    def __init__(self, maze_width: int = 21, maze_height: int = 21, cell_size: int = 30):
        """
        Initialize the maze game
        
        Args:
            maze_width: Width of maze in cells (should be odd)
            maze_height: Height of maze in cells (should be odd)
            cell_size: Size of each cell in pixels
        """
        self.maze_width = maze_width if maze_width % 2 == 1 else maze_width + 1
        self.maze_height = maze_height if maze_height % 2 == 1 else maze_height + 1
        self.cell_size = cell_size
        
        # Screen dimensions
        self.screen_width = self.maze_width * cell_size
        self.screen_height = self.maze_height * cell_size + 80
        
        # Initialize pygame
        pygame.init()
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Treasure Hunt Maze Solver")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 24)
        self.font_large = pygame.font.Font(None, 32)
        
        # Game state
        self.maze = Maze(self.maze_width, self.maze_height)
        self.maze.generate_dfs()
        
        # Place player at a good starting position (not corner)
        start_pos = self._find_good_start_position()
        self.player = Player(start_pos[0], start_pos[1])
        
        # Place treasure at random path location
        self.treasure_x, self.treasure_y = self._find_random_path()
        
        # BFS solving - with animation support
        self.show_solution = False
        self.shortest_path = []
        self.explored_nodes = set()
        self.animation_enabled = True
        self.animation_steps = []
        self.animation_index = 0
        self.animation_frontier = set()
        
        # Game status
        self.won = False
        self.game_active = True
        self.game_state = "COVER"  # COVER, PLAYING, or WON
        self.timer = 0
        
        # Create set of valid positions for quick lookup
        self.valid_positions = self._get_valid_positions()
    
    def _find_good_start_position(self):
        """Find a good starting position with multiple adjacent paths"""
        # Try positions and find one with multiple neighbors
        candidates = []
        for y in range(2, self.maze_height - 2):
            for x in range(2, self.maze_width - 2):
                if self.maze.grid[y][x] == Maze.PATH:
                    # Count adjacent paths
                    neighbors = 0
                    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                        nx, ny = x + dx, y + dy
                        if self.maze.is_valid(nx, ny) and self.maze.grid[ny][nx] == Maze.PATH:
                            neighbors += 1
                    # Prefer positions with multiple neighbors
                    if neighbors >= 2:
                        candidates.append((x, y, neighbors))
        
        # Sort by number of neighbors and pick a random one from best
        if candidates:
            candidates.sort(key=lambda c: c[2], reverse=True)
            # Take from top 10% of best positions
            top_count = max(1, len(candidates) // 10)
            choice = random.choice(candidates[:top_count])
            return (choice[0], choice[1])
        
        # Fallback to (0, 0) if no good position found
        return (0, 0)
    
    def _find_random_path(self):
        """Find a random path cell that's not too close to start"""
        while True:
            x = random.randint(0, self.maze_width - 1)
            y = random.randint(0, self.maze_height - 1)
            
            if (self.maze.grid[y][x] == Maze.PATH and 
                (x, y) != (0, 0) and
                abs(x - 0) + abs(y - 0) > 10):
                return x, y
    
    def _get_valid_positions(self):
        """Get all valid path positions in maze"""
        valid = set()
        for y in range(self.maze_height):
            for x in range(self.maze_width):
                if self.maze.grid[y][x] == Maze.PATH:
                    valid.add((x, y))
        return valid
    
    def handle_input(self):
        """Handle user input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game_active = False
            
            elif event.type == pygame.KEYDOWN:
                # Cover screen: Start game with SPACE or ENTER
                if self.game_state == "COVER":
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                        self.game_state = "PLAYING"
                    elif event.key == pygame.K_q:
                        self.game_active = False
                
                # Playing state: Normal game controls
                elif self.game_state == "PLAYING":
                    if event.key == pygame.K_UP:
                        self.player.move(0, -1, self.valid_positions)
                    elif event.key == pygame.K_DOWN:
                        self.player.move(0, 1, self.valid_positions)
                    elif event.key == pygame.K_LEFT:
                        self.player.move(-1, 0, self.valid_positions)
                    elif event.key == pygame.K_RIGHT:
                        self.player.move(1, 0, self.valid_positions)
                    
                    # W, A, S, D alternative controls
                    elif event.key == pygame.K_w:
                        self.player.move(0, -1, self.valid_positions)
                    elif event.key == pygame.K_s:
                        self.player.move(0, 1, self.valid_positions)
                    elif event.key == pygame.K_a:
                        self.player.move(-1, 0, self.valid_positions)
                    elif event.key == pygame.K_d:
                        self.player.move(1, 0, self.valid_positions)
                    
                    # Spacebar to solve maze with BFS
                    elif event.key == pygame.K_SPACE:
                        self.solve_maze()
                    
                    # A to toggle animation
                    elif event.key == pygame.K_a:
                        self.animation_enabled = not self.animation_enabled
                    
                    # R to reset (or restart after winning)
                    elif event.key == pygame.K_r:
                        self.reset_game()
                    
                    # Q to quit
                    elif event.key == pygame.K_q:
                        self.game_active = False
    
    def solve_maze(self):
        """Solve maze using BFS algorithm with animation"""
        player_pos = self.player.get_position()
        treasure_pos = (self.treasure_x, self.treasure_y)
        
        if self.animation_enabled:
            # Get animated BFS steps
            steps, path, explored = self.maze.bfs_shortest_path_animated(player_pos, treasure_pos)
            self.animation_steps = steps
            self.animation_index = 0
            self.shortest_path = path
        else:
            # Instant solution
            self.shortest_path, self.explored_nodes = self.maze.bfs_shortest_path(
                player_pos, treasure_pos
            )
        
        self.show_solution = True
    
    def update(self):
        """Update game state"""
        if not self.won:
            # Check if player reached treasure
            if self.player.get_position() == (self.treasure_x, self.treasure_y):
                self.won = True
            
            self.timer += 1
        
        # Update animation if active
        if self.show_solution and self.animation_enabled and self.animation_steps:
            if self.animation_index < len(self.animation_steps) - 1:
                # Advance animation every 5 frames
                if self.timer % 5 == 0:
                    explored, frontier = self.animation_steps[self.animation_index]
                    self.explored_nodes = set(explored)
                    self.animation_frontier = set(frontier)
                    self.animation_index += 1
    
    def draw(self):
        """Render game graphics"""
        if self.game_state == "COVER":
            self._draw_cover_screen()
        elif self.game_state == "PLAYING":
            self._draw_gameplay()
    
    def _draw_cover_screen(self):
        """Draw the professional cover/loading screen"""
        # Draw solid background
        self.screen.fill(self.COLOR_COVER_BG)
        
        # Draw title
        title_font = pygame.font.Font(None, 72)
        title_text = title_font.render("Treasure Hunt", True, self.COLOR_TEXT)
        title_rect = title_text.get_rect(center=(self.screen_width // 2, self.screen_height // 3))
        self.screen.blit(title_text, title_rect)
        
        subtitle_font = pygame.font.Font(None, 54)
        subtitle_text = subtitle_font.render("Maze Solver", True, (200, 200, 200))
        subtitle_rect = subtitle_text.get_rect(center=(self.screen_width // 2, self.screen_height // 3 + 80))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Draw description
        desc_font = pygame.font.Font(None, 28)
        desc_text = desc_font.render("Find the treasure and escape the maze!", True, (220, 220, 220))
        desc_rect = desc_text.get_rect(center=(self.screen_width // 2, self.screen_height // 2 + 20))
        self.screen.blit(desc_text, desc_rect)
        
        # Draw algorithm info
        algo_font = pygame.font.Font(None, 22)
        algo_line1 = algo_font.render("Powered by DFS Maze Generation & BFS Pathfinding", True, (180, 180, 180))
        algo_rect1 = algo_line1.get_rect(center=(self.screen_width // 2, self.screen_height // 2 + 80))
        self.screen.blit(algo_line1, algo_rect1)
        
        # Draw start instruction
        inst_font = pygame.font.Font(None, 32)
        inst_text = inst_font.render("Press SPACE to Start", True, self.COLOR_FINISH)
        inst_rect = inst_text.get_rect(center=(self.screen_width // 2, self.screen_height - 150))
        self.screen.blit(inst_text, inst_rect)
        
        # Draw controls hint
        hint_font = pygame.font.Font(None, 20)
        hint_text = hint_font.render("or ENTER | Press Q to Quit", True, (200, 200, 200))
        hint_rect = hint_text.get_rect(center=(self.screen_width // 2, self.screen_height - 100))
        self.screen.blit(hint_text, hint_rect)
    
    def _draw_gradient_background(self):
        """Draw a smooth vertical gradient background"""
        for y in range(self.screen_height):
            # Calculate gradient color at this y position
            ratio = y / self.screen_height
            r = int(self.COLOR_GRADIENT_TOP[0] + (self.COLOR_GRADIENT_BOTTOM[0] - self.COLOR_GRADIENT_TOP[0]) * ratio)
            g = int(self.COLOR_GRADIENT_TOP[1] + (self.COLOR_GRADIENT_BOTTOM[1] - self.COLOR_GRADIENT_TOP[1]) * ratio)
            b = int(self.COLOR_GRADIENT_TOP[2] + (self.COLOR_GRADIENT_BOTTOM[2] - self.COLOR_GRADIENT_TOP[2]) * ratio)
            
            pygame.draw.line(self.screen, (r, g, b), (0, y), (self.screen_width, y))
    
    def _draw_gameplay(self):
        """Draw the main game screen"""
        self.screen.fill(self.COLOR_BACKGROUND)
        
        # Draw maze
        self._draw_maze()
        
        # Draw explored nodes if showing solution
        if self.show_solution and self.explored_nodes:
            self._draw_explored_nodes()
        
        # Draw frontier nodes during animation
        if self.show_solution and self.animation_frontier:
            self._draw_frontier_nodes()
        
        # Draw shortest path LAST so it appears on top (both during and after animation)
        if self.show_solution and self.shortest_path:
            self._draw_shortest_path()
        
        # Draw treasure/finish line with special design
        self._draw_finish_line()
        
        # Draw player
        player_rect = pygame.Rect(
            self.player.x * self.cell_size + 4,
            self.player.y * self.cell_size + 4,
            self.cell_size - 8,
            self.cell_size - 8
        )
        pygame.draw.rect(self.screen, self.COLOR_PLAYER, player_rect)
        
        # Draw UI
        self._draw_ui()
        
        # Draw winning popup if won
        if self.won:
            self._draw_popup()
    
    def _draw_maze(self):
        """Draw maze walls and paths"""
        for y in range(self.maze_height):
            for x in range(self.maze_width):
                rect = pygame.Rect(
                    x * self.cell_size,
                    y * self.cell_size,
                    self.cell_size,
                    self.cell_size
                )
                
                if self.maze.grid[y][x] == Maze.WALL:
                    pygame.draw.rect(self.screen, self.COLOR_WALL, rect)
                else:
                    pygame.draw.rect(self.screen, self.COLOR_PATH, rect)
                    pygame.draw.rect(self.screen, (100, 100, 100), rect, 1)
    
    def _draw_explored_nodes(self):
        """Draw nodes explored during BFS"""
        for x, y in self.explored_nodes:
            if (x, y) != self.player.get_position() and (x, y) != (self.treasure_x, self.treasure_y):
                rect = pygame.Rect(
                    x * self.cell_size + 6,
                    y * self.cell_size + 6,
                    self.cell_size - 12,
                    self.cell_size - 12
                )
                pygame.draw.ellipse(self.screen, self.COLOR_EXPLORED, rect)
    
    def _draw_frontier_nodes(self):
        """Draw frontier nodes (current BFS frontier during animation)"""
        for x, y in self.animation_frontier:
            if (x, y) != self.player.get_position() and (x, y) != (self.treasure_x, self.treasure_y):
                rect = pygame.Rect(
                    x * self.cell_size + 5,
                    y * self.cell_size + 5,
                    self.cell_size - 10,
                    self.cell_size - 10
                )
                # Draw frontier in blue
                pygame.draw.rect(self.screen, (100, 150, 255), rect)
    
    def _draw_shortest_path(self):
        """Draw shortest path found by BFS - GREEN and PROMINENT"""
        for i, (x, y) in enumerate(self.shortest_path):
            if (x, y) != self.player.get_position() and (x, y) != (self.treasure_x, self.treasure_y):
                # Draw larger filled rectangle with bright green
                rect = pygame.Rect(
                    x * self.cell_size + 4,
                    y * self.cell_size + 4,
                    self.cell_size - 8,
                    self.cell_size - 8
                )
                # Fill with green
                pygame.draw.rect(self.screen, self.COLOR_SHORTEST_PATH, rect)
                # Add bright green border for extra visibility
                pygame.draw.rect(self.screen, (0, 200, 0), rect, 2)
    
    def _draw_finish_line(self):
        """Draw the finish line/treasure with special design"""
        x, y = self.treasure_x, self.treasure_y
        base_rect = pygame.Rect(
            x * self.cell_size + 2,
            y * self.cell_size + 2,
            self.cell_size - 4,
            self.cell_size - 4
        )
        
        # Draw green circle as base
        pygame.draw.ellipse(self.screen, self.COLOR_FINISH, base_rect)
        
        # Draw gold border/star effect
        pygame.draw.ellipse(self.screen, self.COLOR_TREASURE, base_rect, 3)
        
        # Draw a star pattern inside for treasure chest effect
        center_x = x * self.cell_size + self.cell_size // 2
        center_y = y * self.cell_size + self.cell_size // 2
        star_size = self.cell_size // 4
        
        # Draw star points
        points = []
        for i in range(10):
            angle = i * 36 * 3.14159 / 180
            if i % 2 == 0:
                r = star_size
            else:
                r = star_size * 0.4
            px = center_x + r * __import__('math').cos(angle - 1.57)
            py = center_y + r * __import__('math').sin(angle - 1.57)
            points.append((px, py))
        
        if len(points) > 2:
            pygame.draw.polygon(self.screen, self.COLOR_TREASURE, points)
    
    def _draw_popup(self):
        """Draw congratulations popup"""
        # Semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        # Popup box dimensions
        popup_width = 500
        popup_height = 280
        popup_x = (self.screen_width - popup_width) // 2
        popup_y = (self.screen_height - popup_height) // 2
        
        # Draw popup background
        popup_rect = pygame.Rect(popup_x, popup_y, popup_width, popup_height)
        pygame.draw.rect(self.screen, self.COLOR_POPUP_BG, popup_rect)
        pygame.draw.rect(self.screen, self.COLOR_POPUP_BORDER, popup_rect, 5)
        
        # Draw congratulations text
        congrats_font = pygame.font.Font(None, 48)
        title_text = congrats_font.render("Congratulations!", True, self.COLOR_FINISH)
        title_rect = title_text.get_rect(center=(self.screen_width // 2, popup_y + 40))
        self.screen.blit(title_text, title_rect)
        
        # Draw message
        message_font = pygame.font.Font(None, 32)
        message_text = message_font.render("You found the treasure!", True, self.COLOR_TEXT)
        message_rect = message_text.get_rect(center=(self.screen_width // 2, popup_y + 100))
        self.screen.blit(message_text, message_rect)
        
        # Draw stats
        stats_font = pygame.font.Font(None, 26)
        steps_text = stats_font.render(f"Total Steps: {self.timer // 10}", True, self.COLOR_TREASURE)
        steps_rect = steps_text.get_rect(center=(self.screen_width // 2, popup_y + 150))
        self.screen.blit(steps_text, steps_rect)
        
        # Draw instructions
        inst_font = pygame.font.Font(None, 22)
        inst1_text = inst_font.render("Press R to Restart", True, (100, 255, 100))
        inst1_rect = inst1_text.get_rect(center=(self.screen_width // 2, popup_y + 200))
        self.screen.blit(inst1_text, inst1_rect)
        
        inst2_text = inst_font.render("Press Q to Quit", True, (255, 100, 100))
        inst2_rect = inst2_text.get_rect(center=(self.screen_width // 2, popup_y + 230))
        self.screen.blit(inst2_text, inst2_rect)
    
    def _draw_ui(self):
        """Draw UI elements"""
        # Draw info at bottom
        ui_y = self.maze_height * self.cell_size + 10
        
        if not self.won:
            # Game info
            timer_text = self.font.render(f"Steps: {self.timer // 10}", True, self.COLOR_TEXT)
            self.screen.blit(timer_text, (10, ui_y))
            
            pos_text = self.font.render(
                f"Pos: ({self.player.x}, {self.player.y})",
                True, self.COLOR_TEXT
            )
            self.screen.blit(pos_text, (180, ui_y))
            
            # Animation status
            anim_text = self.font.render(
                f"Animation: {'ON' if self.animation_enabled else 'OFF'}",
                True, (100, 200, 100) if self.animation_enabled else (150, 100, 100)
            )
            self.screen.blit(anim_text, (self.screen_width - 180, ui_y))
            
            # Instructions
            inst1 = self.font.render("Move: Arrow/WASD | SPACE: Solve | A: Toggle Animation", True, (150, 150, 150))
            self.screen.blit(inst1, (10, ui_y + 30))
    
    def reset_game(self):
        """Reset game state"""
        self.maze = Maze(self.maze_width, self.maze_height)
        self.maze.generate_dfs()
        
        # Find a good starting position with adjacent paths
        start_pos = self._find_good_start_position()
        self.player = Player(start_pos[0], start_pos[1])
        
        self.treasure_x, self.treasure_y = self._find_random_path()
        self.valid_positions = self._get_valid_positions()
        self.show_solution = False
        self.shortest_path = []
        self.explored_nodes = set()
        self.animation_steps = []
        self.animation_index = 0
        self.animation_frontier = set()
        self.won = False
        self.timer = 0
    
    def run(self):
        """Main game loop"""
        running = True
        fps = 60
        
        while running and self.game_active:
            self.handle_input()
            self.update()
            self.draw()
            
            pygame.display.flip()
            self.clock.tick(fps)
        
        pygame.quit()


def main():
    """Entry point for the game"""
    game = MazeGame(maze_width=31, maze_height=31, cell_size=25)
    game.run()


if __name__ == "__main__":
    main()
