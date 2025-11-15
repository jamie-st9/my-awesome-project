"""Game state management - SPEC-SNAKE-001 REQ-SNAKE-003, REQ-SNAKE-010, REQ-SNAKE-013."""


class GameState:
    """Manages game state including score and game over status."""

    def __init__(self):
        """Initialize game state."""
        self.score = 0
        self.game_over = False
        self.paused = False
        self.high_score = 0

    def increment_score(self, points: int) -> None:
        """Increment score by given points."""
        self.score += points

    def decrement_score(self, points: int) -> None:
        """Decrement score, but not below 0."""
        self.score = max(0, self.score - points)

    def set_game_over(self) -> None:
        """Set game over state."""
        self.game_over = True
        if self.score > self.high_score:
            self.high_score = self.score

    def reset(self) -> None:
        """Reset game state to initial values."""
        self.score = 0
        self.game_over = False
        self.paused = False


