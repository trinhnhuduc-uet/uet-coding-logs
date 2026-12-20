n=int(input())
a=[]
while n>=0:
  a.append(n-(n//10)*10)
  n=n//10
print(a)
  