n=list(map(int,input().split()))
m=int(input().strip())
k=[]
for i in range(0,len(n)-1):
  for y in range (i,len(n)):
    if n[i]+n[y]==m and n[i]!=n[y]:
      k.append((n[i],n[y]))
print(sorted(k))
      
    
      