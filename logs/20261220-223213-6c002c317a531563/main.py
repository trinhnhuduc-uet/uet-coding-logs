d={}
s=1
for i in range(4):
  d[input()]=s
  s+=1
b=sorted(d)
for a,b in b.items():
  print(b,end=" ")
  