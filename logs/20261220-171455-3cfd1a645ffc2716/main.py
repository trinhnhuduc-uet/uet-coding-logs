n=int(input())
a=[]
i=0
while 10**i<=n:
  a.append(n-(n//10)*10)
  n=n//10
  i=i+1
print(a)
  