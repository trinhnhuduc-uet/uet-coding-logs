n=eval(input())
m=eval(input())
for a,b in n.items():
  if a not in m:
    m[a]=b
  else:
    m[a]+=b
for a,b in m.items():
  print(b)
    