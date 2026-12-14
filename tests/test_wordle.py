import pytest
from src.wordle import wordle


# ‘2’ = this letter is in this position
# ‘1’ = this letter is in the target word but not this position
# ‘0’ = this letter is either not in the target word, or is not in the target

# Target = “ropes”
# Guess  = “child”
# Result = “00000”

# Target = “stair”
# Guess  = “chore”
# Result = “00010”

@pytest.mark.parametrize(
    "target, guess, expected",
    [
        ("AAAAA", "BBBBB", "00000"),
        ("AAAAA", "AAABA", "22202"),
        ("ABABA", "CBCBC", "02020"),
        ("AB", "BA", "11"),
    ],
)
def test_wordle_check(target, guess, expected):
    assert wordle(target, guess) == expected
