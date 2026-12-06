def factorial(n: int) -> int:
  i=1
  s=1
  if n==0:
    return s
  else:
    while i<=n:
      s=s*i
      i=i+1
  return s
    

n = int(input())
print(factorial(n))