n=list(map(int,input().split()))
b={}
c=[]
d={}
for i in n:
  if i not in b:
    b[i]=1
  else:
    b[i]+=1
for z,x in b.items():
  c.append(x)
for x,z in b.items():
  if int(z)==max(c):
    d[x]=z
h=dict(sorted(d.items()))
if len(h)==1:
  for i in h:
    print(i)
else:
  for i in h:
    print(i)
    break
  
  