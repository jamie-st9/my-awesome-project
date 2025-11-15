"""Main entry point for Snake game - SPEC-SNAKE-001."""

from src.game.engine import GameEngine
from enum import Enum


class Difficulty(Enum):
    """Game difficulty levels."""

    EASY = 5  # Slower speed
    NORMAL = 10  # Medium speed
    HARD = 15  # Faster speed


def show_difficulty_menu() -> Difficulty:
    """Display difficulty selection menu and return selected difficulty."""
    print("\n" + "=" * 50)
    print("🐍 SNAKE GAME - DIFFICULTY SELECTION")
    print("=" * 50)
    print("\n1. EASY   (Speed: 5 FPS)   - Beginner friendly")
    print("2. NORMAL (Speed: 10 FPS)  - Balanced difficulty")
    print("3. HARD   (Speed: 15 FPS)  - Challenge mode")
    print("\n" + "=" * 50)

    while True:
        choice = input("Select difficulty (1-3): ").strip()
        if choice == "1":
            print("\n✓ EASY mode selected (5 FPS)\n")
            return Difficulty.EASY
        elif choice == "2":
            print("\n✓ NORMAL mode selected (10 FPS)\n")
            return Difficulty.NORMAL
        elif choice == "3":
            print("\n✓ HARD mode selected (15 FPS)\n")
            return Difficulty.HARD
        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")


def main():
    """Run the Snake game with difficulty selection."""
    # Show difficulty menu
    difficulty = show_difficulty_menu()

    # Create and run game with selected difficulty
    game = GameEngine(fps=difficulty.value)
    game.run()


if __name__ == "__main__":
    main()


