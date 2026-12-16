n=eval(input())
m=eval(input())
s={}
for a,b in n.items():
  if a not in m:
    m[a]=b
  else:
    m[a]+=b
k=sorted(m)
for i in k:
  print(k)
  for a,b in n.items():
    if a==k:
      s[a]=b
print(s)
      
    
    
  
    