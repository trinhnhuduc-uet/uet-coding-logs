def is_isomorphic(a: str, b: str) -> bool:
  if len(a)!=len(b):
    return False
  for i in range (len(a)):
    for y in range(i):
      if a[i]==a[y]:
        if b[i]!=b[y]:
          return False
      else:
        if b[i]==b[y]:
          return False
  return True
        
      
  
    

a, b = input().split()
print(is_isomorphic(a, b))