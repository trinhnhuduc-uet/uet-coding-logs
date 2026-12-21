def is_isomorphic(a: str, b: str) -> bool:
  if len(a)!=len(b):
    return False
  else:
    for i in range(0 ,len(a)):
      for y in range(i,len(b)):
        if a[i]==a[y] and b[i]!=b[y]:
          return False
        elif a[i]!=a[y] and b[i]==b[y]:
          return False
    return True
            

a, b = input().split()
print(is_isomorphic(a, b))