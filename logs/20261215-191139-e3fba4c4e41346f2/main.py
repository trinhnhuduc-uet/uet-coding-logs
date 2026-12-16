n=list(map(int,input().split()))
b={}
c=[]
d={}
for i in n:
  if i not in b:
    b[i]=1
  else:
    b[i]+=1
for a,b in b.items():
  c.append(b)
for a,b in b.items():
  if int(b)==max(c):
    d[a]=b
h=dict(sorted(d.items()))
if len(h)==1:
  for i in d:
    print(i)
else:
  for i in d:
    print(i)
    break
  
  