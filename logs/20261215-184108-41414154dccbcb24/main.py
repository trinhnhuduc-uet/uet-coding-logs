n=list(map(int,input().split()))
m=int(input().strip())
k=[]
for i in range(0,len(n)-1):
  for y in range (i+1,len(n)):
    if n[i]+n[y]==m and [(n[i],n[y])] not in k:
      
      k.append((n[i],n[y]))
print(sorted(k))
      
    
      