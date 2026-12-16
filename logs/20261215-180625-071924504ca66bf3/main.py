n=eval(input())
m=eval(input())
for a,b in n.items():
  if a not in m:
    m[a]=b
  else:
    m[a]+=b
for a,b in m.items():
  if int(b[1])>int(b[2]):
    a[1],a[2]=a[2],a[1]
print(m)