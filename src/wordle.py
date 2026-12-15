def wordle(target, guess):
    result = []
    leftovers = [target_letter for target_letter, guess_letter in zip(target, guess) if guess_letter != target_letter]

    for target_letter, guess_letter in zip(target, guess):
        if guess_letter == target_letter:
            result.append("2")
        elif guess_letter in leftovers:
            result.append("1")
            leftovers.remove(guess_letter)
        else:
            result.append("0")

    return "".join(result)