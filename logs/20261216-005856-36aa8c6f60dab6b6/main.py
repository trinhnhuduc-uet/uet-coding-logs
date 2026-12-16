n,m=map(int,input().split())
k=list(map(int,input().split()))
a=[]
for i in range (0,len(k)-(m-1)):
  a.append((k[i:i+(m-1):1]))
for y in a:
  print(min(y),end=" ")
print(a)
  