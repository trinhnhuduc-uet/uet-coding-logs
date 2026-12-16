n=list(map(int,input().split()))
m=int(input().strip())
k=[]
for i in range(0,len(n)-1):
  for y in range (y,len(n)):
    if n[i]+n[y]==m and (n[i],n[y]) in not k:
      k.append((n[i],n[y]))
print(sorted(k))
      
    
      