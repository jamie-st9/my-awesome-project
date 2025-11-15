"""Tests for GameState class - SPEC-SNAKE-001 REQ-SNAKE-003, REQ-SNAKE-013."""

import pytest
from src.game.state import GameState


class TestGameState:
    """Test GameState class."""

    def test_initial_score_is_zero(self):
        """REQ-SNAKE-003: 점수는 항상 0 이상의 정수 값이어야 함."""
        state = GameState()
        assert state.score == 0
        assert isinstance(state.score, int)

    def test_score_can_be_incremented(self):
        """REQ-SNAKE-006: 음식 섭취 시 점수 증가."""
        state = GameState()
        initial_score = state.score
        state.increment_score(10)
        assert state.score == initial_score + 10

    def test_score_cannot_be_negative(self):
        """REQ-SNAKE-020: 점수가 음수가 되지 않아야 함."""
        state = GameState()
        state.score = 5
        state.decrement_score(10)  # Should not go below 0
        assert state.score >= 0

    def test_initial_game_over_is_false(self):
        """REQ-SNAKE-013: 초기 상태는 게임 오버가 아님."""
        state = GameState()
        assert state.game_over is False

    def test_game_over_can_be_set(self):
        """REQ-SNAKE-008, REQ-SNAKE-009: 게임 오버 상태 설정 가능."""
        state = GameState()
        state.set_game_over()
        assert state.game_over is True

    def test_reset_game_state(self):
        """REQ-SNAKE-010: 게임 재시작 시 상태 초기화."""
        state = GameState()
        state.score = 100
        state.set_game_over()
        state.reset()
        assert state.score == 0
        assert state.game_over is False


