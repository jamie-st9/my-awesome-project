"""Food class - SPEC-SNAKE-001 REQ-SNAKE-004, REQ-SNAKE-007, REQ-SNAKE-019."""

import random
from typing import List, Tuple, Optional


class Food:
    """Represents food in the game."""

    def __init__(self, position: Tuple[int, int]):
        """Initialize food with position."""
        self.position = position
        self.value = 10  # Points awarded

    def regenerate(self, new_position: Tuple[int, int]) -> None:
        """Regenerate food at new position."""
        self.position = new_position

    @staticmethod
    def generate_random(
        avoid_positions: List[Tuple[int, int]],
        board_width: int,
        board_height: int,
    ) -> "Food":
        """Generate food at random position, avoiding snake body."""
        max_attempts = 100
        for _ in range(max_attempts):
            x = random.randint(0, board_width - 1)
            y = random.randint(0, board_height - 1)
            position = (x, y)
            if position not in avoid_positions:
                return Food(position)
        # Fallback: return food at first available position
        for y in range(board_height):
            for x in range(board_width):
                position = (x, y)
                if position not in avoid_positions:
                    return Food(position)
        # Last resort: return at (0, 0)
        return Food((0, 0))


