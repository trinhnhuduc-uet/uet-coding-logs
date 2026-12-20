n=list(map(int,input().split()))
d={}
for i in n:
  if i not in d:
    d[i]=1
  else:
    d[i]+=1
s=0
for a,b in d.items():
  if b>a:
    s=s+(b-a)
  elif b<a:
    s=s+(a-b)
print(s)
    
    
    
    
  