n=list(map(int,input().split()))
b={}
c=[]
for i in n:
  if i not in b:
    b[i]=1
  else:
    b[i]+=1
for a,b in b.items():
  c.append(b)
print(max(c))
  
  