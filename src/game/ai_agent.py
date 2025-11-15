"""AI Agent for autonomous snake gameplay - SPEC-SNAKE-001."""

from collections import deque
from typing import List, Tuple, Optional
from src.game.snake import Direction


class AIAgent:
    """Autonomous AI agent that plays the snake game using BFS pathfinding."""

    def __init__(self, board_width: int, board_height: int):
        """Initialize AI agent."""
        self.board_width = board_width
        self.board_height = board_height
        self.path = deque()  # Queue of directions to follow
        self.last_food_pos = None

    def get_next_move(
        self, snake_head: Tuple[int, int], food_pos: Tuple[int, int], snake_body: List[Tuple[int, int]]
    ) -> Optional[Direction]:
        """
        Get the next move direction using BFS pathfinding.

        Args:
            snake_head: Current position of snake head (x, y)
            food_pos: Position of food (x, y)
            snake_body: List of all snake body segments

        Returns:
            Direction enum or None if no path found
        """
        # If food position changed, recalculate path
        if food_pos != self.last_food_pos:
            self.path.clear()
            self.last_food_pos = food_pos
            # Find path to food using BFS
            path = self._find_path_to_food(snake_head, food_pos, snake_body)
            if path:
                self.path = deque(path)

        # Return next direction from path
        if self.path:
            return self.path.popleft()

        # Fallback: move in a safe direction
        return self._get_safe_direction(snake_head, snake_body)

    def _find_path_to_food(
        self, start: Tuple[int, int], goal: Tuple[int, int], snake_body: List[Tuple[int, int]]
    ) -> Optional[List[Direction]]:
        """
        Find path from start to goal using BFS (Breadth-First Search).

        Args:
            start: Starting position
            goal: Goal position (food)
            snake_body: Snake body segments to avoid

        Returns:
            List of Direction enums, or None if no path found
        """
        # BFS to find shortest path
        queue = deque([(start, [])])  # (position, path)
        visited = {start}

        while queue:
            (x, y), path = queue.popleft()

            # Check if we reached the food
            if (x, y) == goal:
                return path

            # Try all 4 directions
            for direction in Direction:
                dx, dy = direction.value
                next_x, next_y = x + dx, y + dy

                # Check boundaries
                if next_x < 0 or next_x >= self.board_width or next_y < 0 or next_y >= self.board_height:
                    continue

                # Check if position is not in snake body (except tail, which will move)
                next_pos = (next_x, next_y)
                if next_pos in snake_body[:-1]:  # Exclude tail
                    continue

                # Check if already visited
                if next_pos in visited:
                    continue

                visited.add(next_pos)
                new_path = path + [direction]
                queue.append((next_pos, new_path))

        # No path found
        return None

    def _get_safe_direction(
        self, snake_head: Tuple[int, int], snake_body: List[Tuple[int, int]]
    ) -> Optional[Direction]:
        """
        Get a safe direction that doesn't lead to collision.

        Args:
            snake_head: Current snake head position
            snake_body: Snake body segments

        Returns:
            Safe Direction or None
        """
        x, y = snake_head

        # Try all directions and pick the first safe one
        for direction in Direction:
            dx, dy = direction.value
            next_x, next_y = x + dx, y + dy

            # Check boundaries
            if next_x < 0 or next_x >= self.board_width or next_y < 0 or next_y >= self.board_height:
                continue

            # Check collision with self
            next_pos = (next_x, next_y)
            if next_pos in snake_body[:-1]:  # Exclude tail
                continue

            return direction

        return None

    def reset(self) -> None:
        """Reset AI state for new game."""
        self.path.clear()
        self.last_food_pos = None
