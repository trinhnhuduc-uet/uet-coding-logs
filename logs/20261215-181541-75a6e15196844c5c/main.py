n=eval(input())
m=eval(input())
k={}
for a,b in n.items():
  if a not in m:
    m[a]=b
  else:
    m[a]+=b
print(sorted(m))
  
    