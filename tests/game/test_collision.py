"""Tests for collision detection - SPEC-SNAKE-001 REQ-SNAKE-006, REQ-SNAKE-008, REQ-SNAKE-009."""

import pytest
from src.game.collision import CollisionDetector
from src.game.snake import Snake, Direction


class TestCollisionDetector:
    """Test collision detection system."""

    def test_snake_food_collision(self):
        """REQ-SNAKE-006: 뱀-음식 충돌 감지."""
        snake = Snake(initial_pos=(10, 10), board_width=40, board_height=30)
        food_position = (11, 10)  # Next position of snake head
        snake.move()
        detector = CollisionDetector()
        assert detector.check_snake_food_collision(snake, food_position) is True

    def test_snake_wall_collision(self):
        """REQ-SNAKE-008: 뱀-벽 충돌 감지."""
        snake = Snake(initial_pos=(0, 10), board_width=40, board_height=30)
        snake.direction = Direction.LEFT
        snake.move()  # Move to (-1, 10) which is out of bounds
        detector = CollisionDetector()
        assert detector.check_wall_collision(snake, board_width=40, board_height=30) is True

    def test_snake_self_collision(self):
        """REQ-SNAKE-009: 뱀-자기 몸 충돌 감지."""
        snake = Snake(initial_pos=(5, 5), board_width=40, board_height=30)
        # Create a snake that will collide with itself after moving UP
        # Body: head at (5, 5), then (5, 4), (5, 3), (4, 3), (4, 4), (5, 4)
        # After moving UP: head becomes (5, 4), which is already in body[1:]
        snake.body = [(5, 5), (5, 4), (5, 3), (4, 3), (4, 4), (5, 4)]
        snake.direction = Direction.UP
        snake.move()  # Move to (5, 4) which is already in body[1:] after move
        detector = CollisionDetector()
        assert detector.check_self_collision(snake) is True

