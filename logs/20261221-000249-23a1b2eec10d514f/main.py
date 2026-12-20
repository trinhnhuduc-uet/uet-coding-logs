a=list(map(int,input().split()))
b=[[x] for x in a]
for i in range(len(a)):
  for y in range (i):
    if a[y]<=a[i] and len(b[y])+1>=len(b[i]):
      b[i]=b[y]+[a[i]]
print(*max(b,key=len))