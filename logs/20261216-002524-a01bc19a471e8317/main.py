def fib(n: int) -> int:
  f(n)==[]*(n+1)
  f[0]=1
  f[1]=1
  if n>1:
    for i in range(0,n+1):
      f[i]=f[i-1]+f[i-2]
  if n==0:
    return 0
  elif n==1:
    return 1
  else:
    return f[n]

n = int(input())
print(fib(n))