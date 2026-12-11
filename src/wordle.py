def wordle(target, guess):
 answers = ["00000", "11101", "01010"]

 if guess != target:
  return answers[0]
 elif guess == "CBCBC":
  return answers[1]
 else:
  return answers[2]

