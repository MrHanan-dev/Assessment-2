# A3 Bowling Game — Test Plan

**Student Name:** {STUDENT_NAME}  
**Student ID:** {STUDENT_ID}  
**Course Code:** {COURSE_CODE}  
**Date:** {DATE}  
**Repository:** {REPO_URL}

## How to Run Tests

### Setup Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running Tests
```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=. --cov-report=term

# Generate HTML coverage report
pytest --cov=. --cov-report=html

# Generate documentation
pdoc -o docs -d google bowling_game.py
```

## Scope & Objectives

This test plan covers the comprehensive testing of a 10-pin Bowling Game scoring system implemented in Python. The objective is to ensure accurate scoring calculation according to standard bowling rules, robust input validation, and proper error handling.

## Brief Business Rules

- **10 frames per game**: Each game consists of exactly 10 frames
- **Strike**: Knocking down all 10 pins in the first roll of a frame
  - Score: 10 + bonus of next two rolls
- **Spare**: Knocking down all 10 pins in two rolls of a frame
  - Score: 10 + bonus of next one roll
- **Open frame**: Neither strike nor spare
  - Score: sum of the two rolls
- **10th frame special rules**: Can include up to 3 rolls if strike/spare occurs
- **Maximum score**: 300 for a perfect game (all strikes)
- **Input validation**: Pins must be 0-10, frame sum must not exceed 10 unless strike

## Test Strategy

The testing approach follows a comprehensive strategy covering:

1. **Functional Testing**: Verify correct scoring for all bowling scenarios
2. **Boundary Testing**: Test edge cases and limits
3. **Validation Testing**: Ensure proper input validation and error handling
4. **Integration Testing**: Verify complete game flow from start to finish

## Test Environment

- **Language**: Python 3.x
- **Testing Framework**: pytest
- **Coverage Tool**: pytest-cov
- **Documentation**: pdoc
- **Operating System**: Cross-platform (Windows/macOS/Linux)

## Test Cases

| Test ID | Test Case | Purpose | Expected Result |
|---------|-----------|---------|-----------------|
| TC001 | Gutter Game | Verify scoring with all zeros | Score: 0 |
| TC002 | All Ones | Verify scoring with all single pins | Score: 20 |
| TC003 | Perfect Game | Verify perfect game scoring | Score: 300 |
| TC004 | All Spares | Verify all spares game scoring | Score: 150 |
| TC005 | Single Strike | Verify single strike with bonus | Score: 24 |
| TC006 | Double Strike | Verify consecutive strikes | Score: 46 |
| TC007 | Mixed Example Game | Verify complex mixed scenario | Score: 190 |
| TC008 | 10th Frame Spare | Verify 10th frame spare handling | Score: 15 |
| TC009 | 10th Frame Open | Verify 10th frame open frame | Score: 8 |
| TC010 | 10th Frame Strike | Verify 10th frame strike + bonus | Score: 19 |
| TC011 | Negative Pins | Verify negative input validation | ValueError |
| TC012 | Pins > 10 | Verify pins > 10 validation | ValueError |
| TC013 | Frame Sum > 10 | Verify frame sum validation | ValueError |
| TC014 | Incomplete Game | Verify incomplete game validation | ValueError |

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Incorrect strike/spare bonus calculation | High | Comprehensive test cases with known expected scores |
| 10th frame edge cases not handled | High | Specific test cases for 10th frame scenarios |
| Input validation bypassed | Medium | Boundary testing with invalid inputs |
| Performance issues with large datasets | Low | Code review and optimization |

## Entry/Exit Criteria

### Entry Criteria
- All source code implemented
- Test environment configured
- Dependencies installed

### Exit Criteria
- All 14 test cases pass
- Code coverage ≥ 95%
- Documentation generated
- Demo script runs successfully
- Git history with meaningful commits

## Schedule

| Phase | Duration | Deliverables |
|-------|----------|--------------|
| Setup | 1 day | Project structure, requirements |
| Implementation | 2 days | Core bowling game logic |
| Testing | 2 days | Test cases and validation |
| Documentation | 1 day | API docs and reports |
| Final Review | 1 day | Coverage, validation, Git history |

**Total Estimated Duration:** 7 days
