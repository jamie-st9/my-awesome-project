"""Collision detection - SPEC-SNAKE-001 REQ-SNAKE-006, REQ-SNAKE-008, REQ-SNAKE-009."""

from typing import Tuple
from src.game.snake import Snake


class CollisionDetector:
    """Handles collision detection for the game."""

    def check_snake_food_collision(self, snake: Snake, food_position: Tuple[int, int]) -> bool:
        """Check if snake head collides with food."""
        return snake.body[0] == food_position

    def check_wall_collision(self, snake: Snake, board_width: int, board_height: int) -> bool:
        """Check if snake collides with wall."""
        return snake.check_wall_collision()

    def check_self_collision(self, snake: Snake) -> bool:
        """Check if snake collides with itself."""
        return snake.check_self_collision()


