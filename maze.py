"""
Maze Generation and Solving Module
Uses DFS for maze generation and BFS for shortest path finding
"""
from collections import deque
import random
from typing import List, Tuple, Set


class Maze:
    """Represents a maze as a graph structure"""
    
    WALL = 1
    PATH = 0
    
    def __init__(self, width: int, height: int):
        """
        Initialize maze with given dimensions
        
        Args:
            width: Width of maze (in cells)
            height: Height of maze (in cells)
        """
        self.width = width
        self.height = height
        # Initialize maze with all walls
        self.grid = [[self.WALL for _ in range(width)] for _ in range(height)]
        self.visited = set()
    
    def is_valid(self, x: int, y: int) -> bool:
        """Check if coordinates are within maze bounds"""
        return 0 <= x < self.width and 0 <= y < self.height
    
    def get_neighbors(self, x: int, y: int) -> List[Tuple[int, int]]:
        """Get valid neighboring cells (up, down, left, right)"""
        neighbors = []
        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]  # 2 steps for maze generation
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if self.is_valid(nx, ny):
                neighbors.append((nx, ny))
        
        return neighbors
    
    def generate_dfs(self):
        """
        Generate maze using Depth First Search (DFS)
        Creates a perfect maze with no loops and no unreachable areas
        """
        start_x, start_y = 0, 0
        self.grid[start_y][start_x] = self.PATH
        
        stack = [(start_x, start_y)]
        self.visited.add((start_x, start_y))
        
        while stack:
            current_x, current_y = stack[-1]
            neighbors = self.get_neighbors(current_x, current_y)
            
            # Filter unvisited neighbors
            unvisited = [
                (nx, ny) for nx, ny in neighbors 
                if (nx, ny) not in self.visited
            ]
            
            if unvisited:
                # Choose random unvisited neighbor
                next_x, next_y = random.choice(unvisited)
                
                # Mark as visited
                self.visited.add((next_x, next_y))
                
                # Carve path between current and next cell
                self.grid[next_y][next_x] = self.PATH
                # Carve wall between cells (one step)
                between_x = (current_x + next_x) // 2
                between_y = (current_y + next_y) // 2
                self.grid[between_y][between_x] = self.PATH
                
                # Add to stack
                stack.append((next_x, next_y))
            else:
                # Backtrack
                stack.pop()
    
    def bfs_shortest_path(self, start: Tuple[int, int], 
                         end: Tuple[int, int]) -> Tuple[List[Tuple[int, int]], Set[Tuple[int, int]]]:
        """
        Find shortest path from start to end using BFS
        
        Args:
            start: Starting position (x, y)
            end: Ending position (x, y)
        
        Returns:
            Tuple of (shortest_path, explored_nodes)
        """
        if not self.is_valid(start[0], start[1]) or not self.is_valid(end[0], end[1]):
            return [], set()
        
        if self.grid[start[1]][start[0]] == self.WALL or self.grid[end[1]][end[0]] == self.WALL:
            return [], set()
        
        queue = deque([start])
        visited = {start}
        parent = {start: None}
        explored = set()
        
        # BFS traversal
        while queue:
            current = queue.popleft()
            explored.add(current)
            
            if current == end:
                # Reconstruct path
                path = []
                node = end
                while node is not None:
                    path.append(node)
                    node = parent[node]
                return path[::-1], explored
            
            # Check all 4 directions
            x, y = current
            directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
            
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                
                if (self.is_valid(nx, ny) and 
                    (nx, ny) not in visited and 
                    self.grid[ny][nx] == self.PATH):
                    
                    visited.add((nx, ny))
                    parent[(nx, ny)] = current
                    queue.append((nx, ny))
        
        return [], explored
    
    def bfs_shortest_path_animated(self, start: Tuple[int, int], 
                                   end: Tuple[int, int]) -> List[Tuple[List[Tuple[int, int]], List[Tuple[int, int]]]]:
        """
        Find shortest path using BFS and return exploration steps for animation
        
        Returns:
            List of (explored_so_far, current_frontier) tuples showing BFS progression
        """
        if not self.is_valid(start[0], start[1]) or not self.is_valid(end[0], end[1]):
            return []
        
        if self.grid[start[1]][start[0]] == self.WALL or self.grid[end[1]][end[0]] == self.WALL:
            return []
        
        queue = deque([start])
        visited = {start}
        parent = {start: None}
        explored = set()
        steps = []
        
        # BFS with step tracking
        while queue:
            # Record current frontier
            frontier = list(queue)
            explored_list = list(explored)
            steps.append((explored_list, frontier))
            
            current = queue.popleft()
            explored.add(current)
            
            if current == end:
                # Reconstruct path
                path = []
                node = end
                while node is not None:
                    path.append(node)
                    node = parent[node]
                return steps, path[::-1], explored
            
            # Check all 4 directions
            x, y = current
            directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
            
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                
                if (self.is_valid(nx, ny) and 
                    (nx, ny) not in visited and 
                    self.grid[ny][nx] == self.PATH):
                    
                    visited.add((nx, ny))
                    parent[(nx, ny)] = current
                    queue.append((nx, ny))
        
        return steps, [], explored
    
    def get_valid_moves(self, x: int, y: int) -> List[Tuple[int, int]]:
        """Get valid adjacent cells from current position"""
        valid_moves = []
        directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if self.is_valid(nx, ny) and self.grid[ny][nx] == self.PATH:
                valid_moves.append((nx, ny))
        
        return valid_moves
