"""
Bowling Game Implementation

A comprehensive 10-pin bowling game scoring system that handles strikes, spares,
open frames, and the special 10th frame rules according to standard bowling regulations.

This module provides the BowlingGame class for tracking rolls and calculating
accurate scores with proper validation and error handling.
"""

from typing import List


class BowlingGame:
    """
    A 10-pin bowling game that tracks rolls and calculates scores.
    
    This class implements standard bowling scoring rules:
    - 10 frames per game
    - Strike: 10 + bonus of next two rolls
    - Spare: 10 + bonus of next one roll
    - Open frame: sum of the two rolls
    - 10th frame can have up to 3 rolls if strike/spare occurs
    - Maximum score: 300 (perfect game)
    
    Attributes:
        rolls: List of pin counts for each roll in the game
        current_frame: Current frame number (0-9)
        current_roll_in_frame: Current roll within the frame (0-1, or 0-2 for 10th frame)
    """
    
    def __init__(self) -> None:
        """
        Initialize a new bowling game.
        
        Creates a fresh game with no rolls recorded.
        """
        self.rolls: List[int] = []
        self.current_frame: int = 0
        self.current_roll_in_frame: int = 0
    
    def roll(self, pins: int) -> None:
        """
        Record a roll in the game.
        
        Args:
            pins: Number of pins knocked down in this roll (0-10)
            
        Raises:
            ValueError: If pins is negative, greater than 10, or if the frame
                       sum would exceed 10 without being a strike
        """
        self._validate_roll(pins)
        self.rolls.append(pins)
        self._advance_frame_state(pins)
    
    def score(self) -> int:
        """
        Calculate the total score for the current game.
        
        Returns:
            The total score for all 10 frames
            
        Raises:
            ValueError: If the game is incomplete (not enough rolls for 10 frames)
        """
        if not self._is_game_complete():
            raise ValueError("Game is incomplete. Need more rolls to complete 10 frames.")
        
        total_score = 0
        roll_index = 0
        
        # Process first 9 frames
        for frame in range(9):
            if self._is_strike(roll_index):
                total_score += 10 + self._strike_bonus(roll_index)
                roll_index += 1
            elif self._is_spare(roll_index):
                total_score += 10 + self._spare_bonus(roll_index)
                roll_index += 2
            else:
                total_score += self.rolls[roll_index] + self.rolls[roll_index + 1]
                roll_index += 2
        
        # Process 10th frame
        total_score += self._score_tenth_frame(roll_index)
        
        return total_score
    
    def _validate_roll(self, pins: int) -> None:
        """
        Validate a roll input.
        
        Args:
            pins: Number of pins to validate
            
        Raises:
            ValueError: If pins is invalid
        """
        if pins < 0:
            raise ValueError(f"Pins cannot be negative. Got: {pins}")
        
        if pins > 10:
            raise ValueError(f"Pins cannot exceed 10. Got: {pins}")
        
        # Check frame sum validation (except for strikes)
        if self.current_frame < 9:  # First 9 frames
            if self.current_roll_in_frame == 1:  # Second roll of frame
                first_roll = self.rolls[-1] if self.rolls else 0
                if first_roll != 10 and first_roll + pins > 10:
                    raise ValueError(
                        f"Frame sum cannot exceed 10 without a strike. "
                        f"First roll: {first_roll}, Second roll: {pins}"
                    )
        else:  # 10th frame
            if self.current_roll_in_frame == 1:  # Second roll of 10th frame
                first_roll = self.rolls[-1] if self.rolls else 0
                if first_roll != 10 and first_roll + pins > 10:
                    raise ValueError(
                        f"Frame sum cannot exceed 10 without a strike. "
                        f"First roll: {first_roll}, Second roll: {pins}"
                    )
            elif self.current_roll_in_frame == 2:  # Third roll of 10th frame
                second_roll = self.rolls[-1] if self.rolls else 0
                if second_roll != 10 and second_roll + pins > 10:
                    raise ValueError(
                        f"Frame sum cannot exceed 10 without a strike. "
                        f"Second roll: {second_roll}, Third roll: {pins}"
                    )
    
    def _advance_frame_state(self, pins: int) -> None:
        """
        Advance the frame state after recording a roll.
        
        Args:
            pins: Number of pins knocked down in the current roll
        """
        if self.current_frame < 9:  # First 9 frames
            if pins == 10 or self.current_roll_in_frame == 1:
                # Strike or second roll - move to next frame
                self.current_frame += 1
                self.current_roll_in_frame = 0
            else:
                # First roll, not a strike
                self.current_roll_in_frame += 1
        else:  # 10th frame
            if self.current_roll_in_frame == 0 and pins == 10:
                # Strike on first roll of 10th frame
                self.current_roll_in_frame = 1
            elif self.current_roll_in_frame == 1:
                # Second roll of 10th frame
                if self.rolls[-2] == 10 or self.rolls[-2] + self.rolls[-1] == 10:
                    # Strike or spare - can have third roll
                    self.current_roll_in_frame = 2
                else:
                    # Game complete
                    self.current_frame = 10
            elif self.current_roll_in_frame == 2:
                # Third roll of 10th frame - game complete
                self.current_frame = 10
    
    def _is_game_complete(self) -> bool:
        """
        Check if the game is complete (has enough rolls for 10 frames).
        
        Returns:
            True if the game is complete, False otherwise
        """
        # For games with strikes, we might have fewer than 20 rolls
        # Perfect game has 12 rolls (10 strikes + 2 bonus)
        
        # If we have exactly 20 rolls, check if 10th frame needs a third roll
        if len(self.rolls) == 20:
            # Check if 10th frame needs a third roll (strike or spare)
            if self.rolls[18] == 10:  # Strike in 10th frame
                return False  # Need third roll
            elif self.rolls[18] + self.rolls[19] == 10:  # Spare in 10th frame
                return False  # Need third roll
            else:  # Open frame in 10th frame
                return True  # Game complete
        
        # If we have 21+ rolls, game is complete
        if len(self.rolls) >= 21:
            return True
        
        # For games with strikes, check if we have enough rolls
        # Count frames by looking at the rolls
        frames_completed = 0
        roll_index = 0
        
        while roll_index < len(self.rolls) and frames_completed < 10:
            if self.rolls[roll_index] == 10:  # Strike
                frames_completed += 1
                roll_index += 1
            elif roll_index + 1 < len(self.rolls):  # Two rolls
                frames_completed += 1
                roll_index += 2
            else:
                break  # Not enough rolls for this frame
        
        # Game is complete if we've completed 10 frames
        return frames_completed == 10
    
    def _is_strike(self, roll_index: int) -> bool:
        """
        Check if a roll is a strike.
        
        Args:
            roll_index: Index of the roll to check
            
        Returns:
            True if the roll is a strike, False otherwise
        """
        return roll_index < len(self.rolls) and self.rolls[roll_index] == 10
    
    def _is_spare(self, roll_index: int) -> bool:
        """
        Check if two consecutive rolls form a spare.
        
        Args:
            roll_index: Index of the first roll to check
            
        Returns:
            True if the rolls form a spare, False otherwise
        """
        if roll_index + 1 >= len(self.rolls):
            return False
        return self.rolls[roll_index] + self.rolls[roll_index + 1] == 10
    
    def _strike_bonus(self, roll_index: int) -> int:
        """
        Calculate the bonus for a strike.
        
        Args:
            roll_index: Index of the strike roll
            
        Returns:
            The sum of the next two rolls after the strike
        """
        bonus = 0
        if roll_index + 1 < len(self.rolls):
            bonus += self.rolls[roll_index + 1]
        if roll_index + 2 < len(self.rolls):
            bonus += self.rolls[roll_index + 2]
        return bonus
    
    def _spare_bonus(self, roll_index: int) -> int:
        """
        Calculate the bonus for a spare.
        
        Args:
            roll_index: Index of the first roll in the spare
            
        Returns:
            The value of the roll after the spare
        """
        if roll_index + 2 < len(self.rolls):
            return self.rolls[roll_index + 2]
        return 0
    
    def _score_tenth_frame(self, roll_index: int) -> int:
        """
        Calculate the score for the 10th frame.
        
        Args:
            roll_index: Index of the first roll in the 10th frame
            
        Returns:
            The score for the 10th frame
        """
        if roll_index >= len(self.rolls):
            return 0
        
        # 10th frame always has at least 2 rolls
        frame_score = self.rolls[roll_index] + self.rolls[roll_index + 1]
        
        # If strike or spare, add the third roll
        if (self.rolls[roll_index] == 10 or 
            self.rolls[roll_index] + self.rolls[roll_index + 1] == 10):
            if roll_index + 2 < len(self.rolls):
                frame_score += self.rolls[roll_index + 2]
        
        return frame_score
