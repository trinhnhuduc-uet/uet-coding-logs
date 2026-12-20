n=list(map(int,input().split()))
d={}
for i in range(1,max(n)+1):
  s=0
  print(i)
  while i==n[s+i-1]:
    if i not in d:
      d[i]=1
    else:
      d[i]+=1
    s+=1
print(d)
    
    
    
  