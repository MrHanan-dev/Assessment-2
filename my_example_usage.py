#!/usr/bin/env python3
"""
Demo script for the Bowling Game scoring system.

This script demonstrates various bowling scenarios and validates that the
implementation correctly calculates scores according to standard bowling rules.

Usage:
    python my_example_usage.py

The script will run all test scenarios and report PASS/FAIL for each one.
It exits with code 0 if all tests pass, or 1 if any test fails.
"""

import sys
from typing import List, Tuple
from bowling_game import BowlingGame


def roll_many(game: BowlingGame, rolls: List[int]) -> None:
    """
    Helper function to roll multiple pins in sequence.
    
    Args:
        game: The bowling game instance
        rolls: List of pin counts to roll
    """
    for pins in rolls:
        game.roll(pins)


def run_scenario(name: str, rolls: List[int], expected_score: int) -> Tuple[bool, str]:
    """
    Run a single bowling scenario and check the result.
    
    Args:
        name: Name of the scenario
        rolls: List of pin counts to roll
        expected_score: Expected final score
        
    Returns:
        Tuple of (success: bool, message: str)
    """
    try:
        game = BowlingGame()
        roll_many(game, rolls)
        actual_score = game.score()
        
        if actual_score == expected_score:
            return True, f"PASS: {name} - Expected: {expected_score}, Got: {actual_score}"
        else:
            return False, f"FAIL: {name} - Expected: {expected_score}, Got: {actual_score}"
    
    except Exception as e:
        return False, f"ERROR: {name} - Exception: {str(e)}"


def run_validation_scenario(name: str, rolls: List[int], should_raise: bool, error_type: str = "ValueError") -> Tuple[bool, str]:
    """
    Run a validation scenario that should raise an exception.
    
    Args:
        name: Name of the scenario
        rolls: List of pin counts to roll
        should_raise: Whether an exception should be raised
        error_type: Expected exception type
        
    Returns:
        Tuple of (success: bool, message: str)
    """
    try:
        game = BowlingGame()
        roll_many(game, rolls)
        game.score()  # This should raise an exception for incomplete games
        
        if should_raise:
            return False, f"FAIL: {name} - Expected {error_type} but no exception was raised"
        else:
            return True, f"PASS: {name} - No exception raised as expected"
    
    except Exception as e:
        if should_raise and isinstance(e, eval(error_type)):
            return True, f"PASS: {name} - Correctly raised {error_type}: {str(e)}"
        else:
            return False, f"FAIL: {name} - Unexpected exception: {type(e).__name__}: {str(e)}"


def main() -> int:
    """
    Run all bowling game scenarios and report results.
    
    Returns:
        Exit code: 0 if all tests pass, 1 if any test fails
    """
    print("BOWLING GAME DEMO")
    print("================")
    print("Running comprehensive test scenarios...")
    print()
    
    # Define all test scenarios
    scenarios = [
        # Scoring scenarios
        ("Gutter Game", [0] * 20, 0),
        ("All Ones", [1] * 20, 20),
        ("Perfect Game", [10] * 12, 300),
        ("All Spares", [5] * 21, 150),
        ("Single Strike + 3,4", [10, 3, 4] + [0] * 16, 24),
        ("Double Strike + 4,2", [10, 10, 4, 2] + [0] * 14, 46),
        ("Mixed Example Game", [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8], 190),
        ("10th Frame Spare", [0] * 18 + [7, 3, 5], 15),
        ("10th Frame Open", [0] * 18 + [2, 6], 8),
        ("10th Frame Strike + 7,2", [0] * 18 + [10, 7, 2], 19),
    ]
    
    # Validation scenarios
    validation_scenarios = [
        ("Negative Pins", [-1], True, "ValueError"),
        ("Pins > 10", [11], True, "ValueError"),
        ("Frame Sum > 10", [5, 6], True, "ValueError"),
        ("Incomplete Game", [1] * 10, True, "ValueError"),
    ]
    
    all_passed = True
    passed_count = 0
    total_count = len(scenarios) + len(validation_scenarios)
    
    # Run scoring scenarios
    print("SCORING SCENARIOS:")
    print("-" * 50)
    for name, rolls, expected_score in scenarios:
        success, message = run_scenario(name, rolls, expected_score)
        print(message)
        if success:
            passed_count += 1
        else:
            all_passed = False
    
    print()
    print("VALIDATION SCENARIOS:")
    print("-" * 50)
    for name, rolls, should_raise, error_type in validation_scenarios:
        success, message = run_validation_scenario(name, rolls, should_raise, error_type)
        print(message)
        if success:
            passed_count += 1
        else:
            all_passed = False
    
    # Print summary
    print()
    print("SUMMARY:")
    print("-" * 50)
    print(f"Tests passed: {passed_count}/{total_count}")
    print(f"Success rate: {(passed_count/total_count)*100:.1f}%")
    
    if all_passed:
        print("🎉 ALL TESTS PASSED! 🎉")
        print("The bowling game implementation is working correctly.")
        return 0
    else:
        print("❌ SOME TESTS FAILED!")
        print("Please check the implementation and fix any issues.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
