n=list(map(int,input().split()))
m=int(input().strip())
k=[]
for i in range(0,len(n)-1):
  for y in range (y,len(n)):
    if i+y==m and (i,y) in not k:
      k.append((i,y))
print(sorted(k))
      
    
      