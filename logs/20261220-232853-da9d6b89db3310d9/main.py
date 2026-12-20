n=list(map(int,input().split()))
d={}
for i in range(0,len(n)-1,2):
  s=0
  if n[i]==n[i+1]:
    if i not in d:
      d[i]=1
    else:
      d[i]+=1
    s+=1
print(d)
    
    
    
  