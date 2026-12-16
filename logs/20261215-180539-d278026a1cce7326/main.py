n=eval(input())
m=eval(input())
for a,b in n.items():
  if a not in m:
    m[a]=b
  else:
    m[a]+=b
for a,b in m.items():
  if b[1]>b[2]:
    b[1],b[2]=b[2],b[1]
print(m)