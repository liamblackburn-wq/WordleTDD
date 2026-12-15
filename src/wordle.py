def wordle(target, guess):

 result = ["0"] * len(guess)

 target_leftover_letters = [target_letter for target_letter, guess_letter in zip(target, guess) if guess_letter != target_letter]

 for i, (target_letter, guess_letter) in enumerate(zip(target, guess)):
  if guess_letter == target_letter:
    result[i] = "2"
  elif guess_letter in target_leftover_letters:
    result[i] = "1"
    target_leftover_letters.remove(guess_letter)
 return "".join(result)