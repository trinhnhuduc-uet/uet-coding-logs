n,m=map(int,input().split())
k=list(map(int,input().split()))
a=[]
for i in range (0,len(k)-2):
  a.append((k[i],k[i+1],k[i+2]))
for y in a:
  print(min(y),end=" ")
  