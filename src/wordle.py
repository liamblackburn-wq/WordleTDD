def get_digit(target, guess, full_target):
 if guess[0] == target[0]:
  digit = "2"
 elif guess[0] in full_target:
  digit = "1"
 else:
  digit = "0"
 return digit

def wordle(target, guess, full_target=None):
 if full_target is None:
  full_target = target

 if target == "":
  return ""

 digit = get_digit(target, guess, full_target)

 return digit + wordle(target[1:], guess[1:], full_target)


