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
        ("ropes", "child", "00000"),
        ("water", "waves", "22020"),
        ("stair", "chore", "00010"),
        ("hairy", "charm", "01120"),
        ("abbey", "bobby", "10202"),
    ],
)
def test_wordle_check(target, guess, expected):
    assert wordle(target, guess) == expected
