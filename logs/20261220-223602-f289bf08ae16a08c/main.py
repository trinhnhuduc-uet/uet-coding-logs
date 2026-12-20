d={}
s=1
for i in range(4):
  d[input()]=s
  s+=1
b=sorted(d)
for i in b:
  for a,b in d.items():
    if a==i:
      if b==1:
        print("A",end=" ")
      elif b==2:
        print("B",end=" ")
      elif b==3:
        print("C",end=" ")
      elif b==4:
        print("D",end=" ")
  