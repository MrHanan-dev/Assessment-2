"""
Comprehensive test suite for the Bowling Game scoring system.

This module contains 14+ test cases covering all bowling scenarios including
strikes, spares, open frames, 10th frame special cases, and input validation.
"""

import pytest
from bowling_game import BowlingGame


def roll_many(game: BowlingGame, rolls: list[int]) -> None:
    """
    Helper function to roll multiple pins in sequence.
    
    Args:
        game: The bowling game instance
        rolls: List of pin counts to roll
    """
    for pins in rolls:
        game.roll(pins)


class TestScoringScenarios:
    """Test cases for various bowling scoring scenarios."""
    
    def test_gutter_game(self):
        """Test gutter game - all zeros should score 0."""
        game = BowlingGame()
        roll_many(game, [0] * 20)
        assert game.score() == 0
    
    def test_all_ones(self):
        """Test all ones - should score 20."""
        game = BowlingGame()
        roll_many(game, [1] * 20)
        assert game.score() == 20
    
    def test_perfect_game(self):
        """Test perfect game - 12 strikes should score 300."""
        game = BowlingGame()
        roll_many(game, [10] * 12)
        assert game.score() == 300
    
    def test_all_spares(self):
        """Test all spares - 21 rolls of 5 should score 150."""
        game = BowlingGame()
        roll_many(game, [5] * 21)
        assert game.score() == 150
    
    def test_single_strike_then_3_4(self):
        """Test single strike followed by 3,4 and zeros - should score 24."""
        game = BowlingGame()
        rolls = [10, 3, 4] + [0] * 16
        roll_many(game, rolls)
        assert game.score() == 24
    
    def test_double_strike_then_4_2(self):
        """Test double strike followed by 4,2 and zeros - should score 46."""
        game = BowlingGame()
        rolls = [10, 10, 4, 2] + [0] * 14
        roll_many(game, rolls)
        assert game.score() == 46
    
    def test_mixed_example_game(self):
        """Test mixed example game - should score 190."""
        game = BowlingGame()
        rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
        roll_many(game, rolls)
        assert game.score() == 190
    
    def test_tenth_frame_spare(self):
        """Test 10th frame spare - should score 15."""
        game = BowlingGame()
        rolls = [0] * 18 + [7, 3, 5]
        roll_many(game, rolls)
        assert game.score() == 15
    
    def test_tenth_frame_open(self):
        """Test 10th frame open - should score 8."""
        game = BowlingGame()
        rolls = [0] * 18 + [2, 6]
        roll_many(game, rolls)
        assert game.score() == 8
    
    def test_tenth_frame_strike_plus_7_2(self):
        """Test 10th frame strike plus 7,2 - should score 19."""
        game = BowlingGame()
        rolls = [0] * 18 + [10, 7, 2]
        roll_many(game, rolls)
        assert game.score() == 19


class TestValidationAndRobustness:
    """Test cases for input validation and error handling."""
    
    def test_negative_pins_raises_error(self):
        """Test that negative pins raise ValueError."""
        game = BowlingGame()
        with pytest.raises(ValueError, match="Pins cannot be negative"):
            game.roll(-1)
    
    def test_pins_greater_than_10_raises_error(self):
        """Test that pins > 10 raise ValueError."""
        game = BowlingGame()
        with pytest.raises(ValueError, match="Pins cannot exceed 10"):
            game.roll(11)
    
    def test_frame_sum_exceeds_10_without_strike_raises_error(self):
        """Test that frame sum > 10 without strike raises ValueError."""
        game = BowlingGame()
        game.roll(5)
        with pytest.raises(ValueError, match="Frame sum cannot exceed 10 without a strike"):
            game.roll(6)
    
    def test_incomplete_game_raises_error(self):
        """Test that incomplete game raises ValueError."""
        game = BowlingGame()
        roll_many(game, [1] * 10)  # Only 10 rolls, need 20 for complete game
        with pytest.raises(ValueError, match="Game is incomplete"):
            game.score()


class TestEdgeCases:
    """Test cases for edge cases and boundary conditions."""
    
    def test_strike_followed_by_zeros(self):
        """Test strike followed by zeros - should score 10."""
        game = BowlingGame()
        rolls = [10] + [0] * 18
        roll_many(game, rolls)
        assert game.score() == 10
    
    def test_spare_followed_by_zeros(self):
        """Test spare followed by zeros - should score 10."""
        game = BowlingGame()
        rolls = [5, 5] + [0] * 18
        roll_many(game, rolls)
        assert game.score() == 10
    
    def test_tenth_frame_strike_strike_strike(self):
        """Test 10th frame with three strikes - should score 30."""
        game = BowlingGame()
        rolls = [0] * 18 + [10, 10, 10]
        roll_many(game, rolls)
        assert game.score() == 30
    
    def test_tenth_frame_spare_strike(self):
        """Test 10th frame spare followed by strike - should score 20."""
        game = BowlingGame()
        rolls = [0] * 18 + [5, 5, 10]
        roll_many(game, rolls)
        assert game.score() == 20
    
    def test_alternating_strikes_and_spares(self):
        """Test alternating strikes and spares - should score 200."""
        game = BowlingGame()
        rolls = []
        for i in range(5):
            rolls.extend([10, 5, 5])  # Strike, spare
        rolls.append(10)  # Final strike
        roll_many(game, rolls)
        assert game.score() == 200


class TestGameState:
    """Test cases for game state management."""
    
    def test_new_game_has_no_rolls(self):
        """Test that new game starts with no rolls."""
        game = BowlingGame()
        assert len(game.rolls) == 0
        assert game.current_frame == 0
        assert game.current_roll_in_frame == 0
    
    def test_game_completion_detection(self):
        """Test that game completion is detected correctly."""
        game = BowlingGame()
        assert not game._is_game_complete()
        
        roll_many(game, [0] * 20)
        assert game._is_game_complete()
    
    def test_strike_detection(self):
        """Test strike detection logic."""
        game = BowlingGame()
        game.roll(10)
        assert game._is_strike(0)
        assert not game._is_strike(1)
    
    def test_spare_detection(self):
        """Test spare detection logic."""
        game = BowlingGame()
        game.roll(5)
        game.roll(5)
        assert game._is_spare(0)
        assert not game._is_spare(1)
