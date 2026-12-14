def wordle(target, guess):

 result = ["0"] * len(guess)

 target_leftover_letters = [target[i] for i in range(len(guess)) if guess[i] != target[i]]

 for i in range(len(guess)):
  if guess[i] == target[i]:
   result[i] = "2"
  elif guess[i] in target_leftover_letters:
    result[i] = "1"
    target_leftover_letters.remove(guess[i])
 return "".join(result)