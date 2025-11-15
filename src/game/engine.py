"""Game engine - SPEC-SNAKE-001 REQ-SNAKE-001, REQ-SNAKE-011."""

import pygame
from src.game.state import GameState
from src.game.snake import Snake, Direction
from src.game.food import Food
from src.game.collision import CollisionDetector


class GameEngine:
    """Main game engine for Snake game."""

    # Game settings
    WINDOW_WIDTH = 800
    WINDOW_HEIGHT = 600
    CELL_SIZE = 20
    BOARD_WIDTH = WINDOW_WIDTH // CELL_SIZE  # 40 cells
    BOARD_HEIGHT = WINDOW_HEIGHT // CELL_SIZE  # 30 cells
    INITIAL_SNAKE_POS = (BOARD_WIDTH // 2, BOARD_HEIGHT // 2)

    # Colors
    BLACK = (0, 0, 0)
    GREEN = (0, 255, 0)
    RED = (255, 0, 0)
    WHITE = (255, 255, 255)

    def __init__(self, fps: int = 10) -> None:
        """Initialize game engine with configurable FPS."""
        pygame.init()
        self.fps = fps  # Game speed (adjustable by difficulty)
        self.screen = pygame.display.set_mode((self.WINDOW_WIDTH, self.WINDOW_HEIGHT))
        pygame.display.set_caption(f"Snake Game - SPEC-SNAKE-001 (Speed: {fps} FPS)")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.state = GameState()
        self.snake = Snake(self.INITIAL_SNAKE_POS, self.BOARD_WIDTH, self.BOARD_HEIGHT)
        self.food = self._generate_food()
        self.collision_detector = CollisionDetector()
        self.running = True
        self.last_direction = Direction.RIGHT  # Track last direction

    def _generate_food(self) -> Food:
        """Generate food at random position avoiding snake body."""
        return Food.generate_random(
            avoid_positions=self.snake.body,
            board_width=self.BOARD_WIDTH,
            board_height=self.BOARD_HEIGHT,
        )

    def handle_input(self) -> None:
        """Handle keyboard input with immediate direction change."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            if event.type == pygame.KEYDOWN:
                # Handle game control keys first (always active)
                if event.key == pygame.K_r and self.state.game_over:
                    self.reset_game()
                    continue
                elif event.key == pygame.K_SPACE:
                    if not self.state.game_over:
                        self.state.paused = not self.state.paused
                    continue
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
                    return

                # Handle direction keys only during active gameplay
                if self.state.game_over or self.state.paused:
                    continue

                # Map key to direction
                new_direction = None
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    new_direction = Direction.UP
                if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    new_direction = Direction.DOWN
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    new_direction = Direction.LEFT
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    new_direction = Direction.RIGHT

                # Apply direction change
                if new_direction:
                    self.snake.change_direction(new_direction)
                    self.last_direction = new_direction

    def update(self) -> None:
        """Update game state."""
        if self.state.game_over or self.state.paused:
            return

        # Move snake
        self.snake.move()

        # Check collisions (order matters: food first, then wall/self)
        # Check food collision
        if self.collision_detector.check_snake_food_collision(self.snake, self.food.position):
            self._handle_food_collision()
            # Don't check other collisions after eating food
            return

        # Check wall collision
        if self.collision_detector.check_wall_collision(
            self.snake, self.BOARD_WIDTH, self.BOARD_HEIGHT
        ):
            self.state.set_game_over()

        # Check self collision
        if self.collision_detector.check_self_collision(self.snake):
            self.state.set_game_over()

    def _handle_food_collision(self) -> None:
        """Handle food collision: grow snake, increase score, generate new food."""
        self.snake.grow()
        self.state.increment_score(self.food.value)
        # Generate new food, ensuring it doesn't collide with snake
        self.food = self._generate_food()
        # Make sure the new food position is not on the snake
        while self.food.position in self.snake.body:
            self.food = self._generate_food()

    def render(self) -> None:
        """Render game screen."""
        self.screen.fill(self.BLACK)

        if not self.state.game_over:
            # Draw snake
            for segment in self.snake.body:
                x = segment[0] * self.CELL_SIZE
                y = segment[1] * self.CELL_SIZE
                pygame.draw.rect(
                    self.screen, self.GREEN, (x, y, self.CELL_SIZE, self.CELL_SIZE)
                )

            # Draw food
            food_x = self.food.position[0] * self.CELL_SIZE
            food_y = self.food.position[1] * self.CELL_SIZE
            pygame.draw.rect(
                self.screen, self.RED, (food_x, food_y, self.CELL_SIZE, self.CELL_SIZE)
            )

        # Draw score
        score_text = self.font.render(f"Score: {self.state.score}", True, self.WHITE)
        self.screen.blit(score_text, (10, 10))

        # Draw high score
        high_score_text = self.font.render(
            f"High Score: {self.state.high_score}", True, self.WHITE
        )
        self.screen.blit(high_score_text, (10, 50))

        # Draw game over message
        if self.state.game_over:
            game_over_text = self.font.render("GAME OVER", True, self.WHITE)
            restart_text = self.font.render("Press R to restart", True, self.WHITE)
            text_rect = game_over_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2))
            restart_rect = restart_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2 + 40))
            self.screen.blit(game_over_text, text_rect)
            self.screen.blit(restart_text, restart_rect)

        # Draw pause message
        if self.state.paused and not self.state.game_over:
            pause_text = self.font.render("PAUSED", True, self.WHITE)
            text_rect = pause_text.get_rect(center=(self.WINDOW_WIDTH // 2, self.WINDOW_HEIGHT // 2))
            self.screen.blit(pause_text, text_rect)

        pygame.display.flip()

    def reset_game(self) -> None:
        """Reset game to initial state."""
        self.state.reset()
        self.snake = Snake(self.INITIAL_SNAKE_POS, self.BOARD_WIDTH, self.BOARD_HEIGHT)
        self.food = self._generate_food()
        self.last_direction = Direction.RIGHT

    def run(self) -> None:
        """Main game loop."""
        pygame.event.set_allowed([pygame.QUIT, pygame.KEYDOWN, pygame.KEYUP])
        
        while self.running:
            # Handle input first to ensure immediate response
            self.handle_input()
            if not self.running:
                break
            
            # Update game state
            self.update()
            
            # Render game
            self.render()
            
            # Control frame rate
            self.clock.tick(self.fps)
        
        pygame.quit()

