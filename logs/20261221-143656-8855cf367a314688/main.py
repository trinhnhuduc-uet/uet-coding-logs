n=list(map(int,input().split()))
for i in range(0,len(n)-1):
  for a in i:
    b=sum(a)
    print(a)
  for y in range(i,len(n)-1):
    if sum(n[i])>sum(n[y]):
      n[i],n[y]=n[y],n[i]
print(n)