"""Tests for Snake class - SPEC-SNAKE-001 REQ-SNAKE-002, REQ-SNAKE-005, REQ-SNAKE-011, REQ-SNAKE-017."""

import pytest
from src.game.snake import Snake, Direction


class TestSnake:
    """Test Snake class."""

    def test_snake_initial_position(self):
        """REQ-SNAKE-002: 뱀의 초기 위치는 보드 범위 내에 있어야 함."""
        snake = Snake(initial_pos=(10, 10), board_width=40, board_height=30)
        assert len(snake.body) > 0
        for segment in snake.body:
            assert 0 <= segment[0] < 40
            assert 0 <= segment[1] < 30

    def test_snake_initial_direction(self):
        """뱀의 초기 방향은 RIGHT여야 함."""
        snake = Snake(initial_pos=(10, 10), board_width=40, board_height=30)
        assert snake.direction == Direction.RIGHT

    def test_snake_change_direction(self):
        """REQ-SNAKE-005: 방향키 입력 시 뱀의 방향이 변경되어야 함."""
        snake = Snake(initial_pos=(10, 10), board_width=40, board_height=30)
        snake.change_direction(Direction.UP)
        assert snake.direction == Direction.UP

    def test_snake_cannot_reverse_direction(self):
        """REQ-SNAKE-017: 반대 방향으로 즉시 이동하려고 하면 입력을 무시해야 함."""
        snake = Snake(initial_pos=(10, 10), board_width=40, board_height=30)
        snake.direction = Direction.RIGHT
        snake.change_direction(Direction.LEFT)  # Should be ignored
        assert snake.direction == Direction.RIGHT

    def test_snake_move_forward(self):
        """REQ-SNAKE-011: 게임 실행 중 뱀은 지속적으로 현재 방향으로 이동해야 함."""
        snake = Snake(initial_pos=(10, 10), board_width=40, board_height=30)
        initial_head = snake.body[0]
        snake.move()
        new_head = snake.body[0]
        # Should move right by default
        assert new_head[0] == initial_head[0] + 1
        assert new_head[1] == initial_head[1]

    def test_snake_grows_when_eating(self):
        """REQ-SNAKE-006: 음식 섭취 시 뱀의 길이가 증가해야 함."""
        snake = Snake(initial_pos=(10, 10), board_width=40, board_height=30)
        initial_length = len(snake.body)
        snake.grow()
        assert len(snake.body) == initial_length + 1

    def test_snake_detects_wall_collision(self):
        """REQ-SNAKE-008: 벽 충돌 감지."""
        snake = Snake(initial_pos=(0, 10), board_width=40, board_height=30)
        snake.direction = Direction.LEFT
        snake.move()
        # Snake at x=0 moving left should detect collision
        assert snake.check_wall_collision() is True

    def test_snake_detects_self_collision(self):
        """REQ-SNAKE-009: 자기 몸 충돌 감지."""
        snake = Snake(initial_pos=(5, 5), board_width=40, board_height=30)
        # Create a snake that will collide with itself after moving UP
        # Body: head at (5, 5), then (5, 4), (5, 3), (4, 3), (4, 4), (5, 4)
        # After moving UP: head becomes (5, 4), which is already in body[1:]
        snake.body = [(5, 5), (5, 4), (5, 3), (4, 3), (4, 4), (5, 4)]
        snake.direction = Direction.UP
        snake.move()  # Move to (5, 4) which is already in body[1:] after move
        assert snake.check_self_collision() is True

