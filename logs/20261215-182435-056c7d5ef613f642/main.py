n=eval(input())
m=eval(input())
s={}
for a,b in n.items():
  if a not in m:
    m[a]=b
  else:
    m[a]+=b
k=sorted(m)
for i in range(0,len(k)):
  for a,b in m.items():
    if k[i]==a:
      s[a]=b
print(s)
      
    
    
  
    