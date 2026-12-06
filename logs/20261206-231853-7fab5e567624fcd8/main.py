def uses_only(word: str, available: str) -> bool:
  list1=list(word)
  list2=list(letters)
  a=[]
  for i in list2:
    for y in list1:
      if i==y:
        a.append(y)
  if len(a)==len(list1):
    return True
  else:
    return False

def uses_all(word: str, required: str) -> bool:
  y=0
  a=list(word.lower())
  b=list(letters.lower())
  for i in b:
    if i in a:
      return True
    else:
      return False
  
word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))