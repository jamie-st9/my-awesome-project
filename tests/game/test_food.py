"""Tests for Food class - SPEC-SNAKE-001 REQ-SNAKE-004, REQ-SNAKE-007, REQ-SNAKE-019."""

import pytest
from src.game.food import Food


class TestFood:
    """Test Food class."""

    def test_food_has_position(self):
        """REQ-SNAKE-004: 음식은 위치를 가져야 함."""
        food = Food(position=(15, 15))
        assert food.position == (15, 15)

    def test_food_can_be_regenerated(self):
        """REQ-SNAKE-007: 음식 섭취 후 새로운 음식 생성."""
        food = Food(position=(15, 15))
        new_position = (20, 20)
        food.regenerate(new_position)
        assert food.position == new_position

    def test_food_not_on_snake(self):
        """REQ-SNAKE-019: 음식이 뱀의 몸 위에 생성되지 않아야 함."""
        snake_body = [(10, 10), (11, 10), (12, 10)]
        food = Food.generate_random(avoid_positions=snake_body, board_width=40, board_height=30)
        assert food.position not in snake_body


