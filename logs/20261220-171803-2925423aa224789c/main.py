n=int(input())
a=[]
i=n
while i>=0:
  a.append(n-(n//10)*10)
  n=n//10
  i=i/10
  
print(a)
  