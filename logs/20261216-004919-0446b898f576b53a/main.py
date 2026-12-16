n,m=map(int,input().split())
k=list(map(int,input().split()))
a=[]
for i in range (0,len(k),m):
  a.append((k[1],k[i+1],k[i+2]))
for y in a:
  print(min(y),end="")
  