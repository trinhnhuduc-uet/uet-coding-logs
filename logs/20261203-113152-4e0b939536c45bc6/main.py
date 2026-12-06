def fib(n: int) -> int:
  fib=[0]*(n+1)
  fib[0]=0
  fib[1]=1
  if n==0:
    return 0
  elif n==1:
    return 1
  else:
    for i in range (0,n+1):
      fib[i]=fib[i-1]+fib[i-2]
    return fib[n]

n = int(input())
print(fib(n))