def get_digit(target, guess, full_target):
 if guess[0] == target[0]:
  digit = "2"
 elif guess[0] in full_target:
  digit = "1"
 else:
  digit = "0"
 return digit

def check_letters(target, guess, full_target):
 if target == "":
  return ""

 digit = get_digit(target, guess, full_target)

 return digit + check_letters(target[1:], guess[1:], full_target)

def wordle(target, guess):
 return check_letters(target, guess, target)

