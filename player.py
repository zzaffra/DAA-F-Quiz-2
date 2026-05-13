"""
Player Class for Maze Navigation
"""
from typing import Tuple


class Player:
    """Represents the player in the maze"""
    
    def __init__(self, x: int, y: int):
        """
        Initialize player at given position
        
        Args:
            x: X coordinate
            y: Y coordinate
        """
        self.x = x
        self.y = y
        self.start_x = x
        self.start_y = y
    
    def move(self, dx: int, dy: int, valid_positions: list) -> bool:
        """
        Attempt to move player
        
        Args:
            dx: Change in x
            dy: Change in y
            valid_positions: List of valid positions in maze
        
        Returns:
            True if move was valid, False otherwise
        """
        new_x, new_y = self.x + dx, self.y + dy
        
        if (new_x, new_y) in valid_positions:
            self.x = new_x
            self.y = new_y
            return True
        
        return False
    
    def get_position(self) -> Tuple[int, int]:
        """Get current player position"""
        return (self.x, self.y)
    
    def reset(self):
        """Reset player to starting position"""
        self.x = self.start_x
        self.y = self.start_y
