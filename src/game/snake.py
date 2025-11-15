"""Snake class - SPEC-SNAKE-001 REQ-SNAKE-002, REQ-SNAKE-005, REQ-SNAKE-011, REQ-SNAKE-017."""

from enum import Enum
from typing import List, Tuple


class Direction(Enum):
    """Direction enum for snake movement."""

    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)


class Snake:
    """Represents the snake in the game."""

    def __init__(self, initial_pos: Tuple[int, int], board_width: int, board_height: int):
        """Initialize snake with initial position and board dimensions."""
        self.board_width = board_width
        self.board_height = board_height
        self.body: List[Tuple[int, int]] = [initial_pos]
        self.direction = Direction.RIGHT
        self.pending_direction = Direction.RIGHT  # Track pending direction for smoother controls

    def change_direction(self, new_direction: Direction) -> None:
        """Change snake direction, preventing immediate reverse."""
        # REQ-SNAKE-017: Prevent opposite direction
        opposite_directions = {
            Direction.UP: Direction.DOWN,
            Direction.DOWN: Direction.UP,
            Direction.LEFT: Direction.RIGHT,
            Direction.RIGHT: Direction.LEFT,
        }

        # Only block if trying to reverse into current direction
        if new_direction == opposite_directions.get(self.direction):
            return  # Don't allow reverse

        # Allow direction change
        self.direction = new_direction
        self.pending_direction = new_direction

    def move(self) -> None:
        """Move snake one step in current direction."""
        head_x, head_y = self.body[0]
        dx, dy = self.direction.value
        new_head = (head_x + dx, head_y + dy)
        self.body.insert(0, new_head)
        self.body.pop()

    def grow(self) -> None:
        """Grow snake by one segment."""
        tail = self.body[-1]
        self.body.append(tail)

    def check_wall_collision(self) -> bool:
        """Check if snake has collided with wall."""
        head_x, head_y = self.body[0]
        return (
            head_x < 0
            or head_x >= self.board_width
            or head_y < 0
            or head_y >= self.board_height
        )

    def check_self_collision(self) -> bool:
        """Check if snake has collided with itself."""
        head = self.body[0]
        return head in self.body[1:]


