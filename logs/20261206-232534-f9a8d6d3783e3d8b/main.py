def uses_only(word: str, available: str) -> bool:
  a=word.lower()
  b=letters.lower()
  if a not in b:
    return False
  else:
    return True

def uses_all(word: str, required: str) -> bool:
  y=0
  a=list(word.lower())
  b=list(letters.lower())
  for i in b:
    if i not in a:
      return True
    else:
      return False
  
word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))