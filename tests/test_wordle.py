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

# parameterise

# @pytest.mark.parametrize(
#     "wordle, guess, expected",
#     [
#         ("a", "a", "2"),
#         ("a", "b", "0"),
#         ("b", "c", "0"),
#         ("aa", "aa", "22"),
#         ("aa", "bb", "00"),
#     ],
#     ids=[
#         "one_letter_match_a",
#         "one_letter_fail",
#         "one_letter_match_c",
#         "two_letter_match",
#         "two_letter_fail",
#     ],
# )
# def test_wordle_check(wordle, guess, expected):
#     assert wordle_check(wordle, guess) == expected

def test_returns_0_for_no_matches():
    assert wordle("AAAAA", "BBBBB") == "00000"

def test_returns_1_for_single_match():
    assert wordle("AAABA", "AAABA") == "11101"

def test_returns_1_for_two_matches():
    assert wordle("ABABA", "CBCBC") == "01010"
