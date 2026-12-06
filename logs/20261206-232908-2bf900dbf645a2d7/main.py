def uses_only(word: str, available: str) -> bool:
  a=word.lower()
  b=letters.lower()
  for i in a:
    if i not in b:
      return False
      break
  else:
    return True


def uses_all(word: str, required: str) -> bool:
  a= word.lower()
  b=letters.lower()
  for i in b:
    if i not in a:
      return False
  else:
    return True
  
word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))